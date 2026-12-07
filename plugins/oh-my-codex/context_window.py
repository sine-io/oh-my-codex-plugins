"""Context window tools for the chat panel and chat."""

import asyncio
import json
import os
import shutil
import subprocess
from dataclasses import dataclass, replace
from hashlib import sha256
from pathlib import Path

from mcp.server.fastmcp import Context
from mcp.shared.exceptions import McpError

from window_config import SETTING, ConfigError, Snapshot, config_path, read_config, save_window

PRESETS = {"272K": 272_000, "500K": 500_000, "1M": 1_050_000}
UNDO_LABEL = "Undo last change"
AFTER_SAVE = "The setting applies to new local chats. Reload open chats to apply it there."
last_change: tuple[Snapshot, int | None] | None = None


@dataclass(frozen=True)
class Picker:
    path: Path
    before: Snapshot
    presets: dict[str, int | None]
    notes: list[str]
    project_notice: str | None

    def choices(self):
        undo = last_change
        if undo and undo[0] == self.before:
            return {**self.presets, UNDO_LABEL: undo[1]}
        return self.presets


def codex_binary():
    configured = os.environ.get("CODEX_APP_RUNTIME_CLI_PATH")
    if configured and Path(configured).is_file():
        return configured
    local_data = os.environ.get("LOCALAPPDATA")
    if os.name == "nt" and local_data:
        folder = Path(local_data) / "OpenAI" / "Codex" / "bin"
        binaries = list(folder.glob("*/codex.exe"))
        if binaries:
            return str(max(binaries, key=lambda binary: binary.stat().st_mtime))
    return shutil.which("codex.exe" if os.name == "nt" else "codex")


def _catalog_item(binary, slug, user_home):
    if not binary or not slug:
        return {}
    try:
        result = subprocess.run(
            [binary, "debug", "models", "--bundled"],
            env={**os.environ, "CODEX_HOME": str(user_home)},
            capture_output=True, encoding="utf-8", timeout=6, check=True,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        models = json.loads(result.stdout)["models"]
        return next((item for item in models if item.get("slug") == slug), {})
    except (OSError, UnicodeError, subprocess.SubprocessError, ValueError, KeyError):
        return {}


async def _effective_config(binary, cwd, user_home):
    if not binary:
        return {}
    params = {"includeLayers": False}
    if cwd and Path(cwd).is_absolute() and Path(cwd).is_dir():
        params["cwd"] = cwd

    async def read_result(process):
        for message in (
            {"id": 1, "method": "initialize", "params": {
                "clientInfo": {"name": "context_window", "version": "1.0.0"},
            }},
            {"method": "initialized"},
            {"id": 2, "method": "config/read", "params": params},
        ):
            process.stdin.write(json.dumps(message).encode() + b"\n")
        await process.stdin.drain()
        while line := await process.stdout.readline():
            response = json.loads(line)
            if response.get("id") == 2:
                return response.get("result", {})
        return {}

    process = None
    try:
        process = await asyncio.create_subprocess_exec(
            binary, "app-server", "--stdio",
            cwd=str(user_home),
            env={**os.environ, "CODEX_HOME": str(user_home)},
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            limit=1024 * 1024,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        return await asyncio.wait_for(read_result(process), timeout=5)
    except (ValueError, OSError, TimeoutError):
        return {}
    finally:
        if process and process.returncode is None:
            try:
                process.kill()
            except ProcessLookupError:
                pass
            await process.wait()


def _tokens(value):
    if value is None:
        return "model default"
    return f"{value / 1000:,.3f}".rstrip("0").rstrip(".") + "K"


def _available(window, model_info):
    if type(window) is not int:
        return None
    maximum = model_info.get("max_context_window")
    if type(maximum) is int:
        window = min(window, maximum)
    percent = model_info.get("effective_context_window_percent")
    return window * percent // 100 if type(percent) is int else None


def preset_choices(model_info):
    choices = {}
    unavailable = []
    maximum = model_info.get("max_context_window")
    previous = 0
    for label, value in PRESETS.items():
        capped = min(value, maximum) if type(maximum) is int else value
        if capped <= previous:
            unavailable.append(label)
            continue
        previous = capped
        effective = _available(value, model_info)
        display = f"{label} (about {_tokens(effective)} usable)" if effective else label
        choices[display] = value
    return choices, unavailable


def _project_notice(result):
    origin = result.get("origins", {}).get(SETTING, {}).get("name", {})
    if origin.get("type") != "project":
        return None
    file = Path(origin["dotCodexFolder"]) / "config.toml"
    value = result["config"].get(SETTING)
    return f"This project uses {_tokens(value)} from {file}, which takes precedence."


def _line(value):
    return f"{SETTING} = {value}" if value is not None else f"{SETTING} is unset"


async def _load_picker(cwd=None, model=None):
    path = config_path()
    before = read_config(path)
    binary = codex_binary()
    effective = await _effective_config(binary, cwd, path.parent)
    slug = model or effective.get("config", {}).get("model")
    model_info = await asyncio.to_thread(_catalog_item, binary, slug, path.parent)
    project_notice = _project_notice(effective)
    choices, unavailable = preset_choices(model_info)
    default = _available(model_info.get("context_window"), model_info)
    default_label = "Restore model default"
    if default:
        default_label += f" (about {_tokens(default)} usable)"
    choices[default_label] = None

    notes = []
    if model_info:
        name = model_info.get("display_name") or slug
        notes.append(f"Usable context for {name} is estimated from the local model catalog.")
    if unavailable:
        notes.append(f"The model limit of {_tokens(model_info['max_context_window'])} makes {', '.join(unavailable)} unavailable.")
    if project_notice:
        notes.append(project_notice)
    return Picker(path, before, choices, notes, project_notice)


def _save_selection(picker, label, value):
    global last_change
    after = save_window(picker.path, picker.before, value)
    last_change = None if label == UNDO_LABEL else (after, picker.before.value)
    return after


def _config_error(error):
    if isinstance(error, ConfigError):
        return str(error)
    if isinstance(error, PermissionError):
        return "Could not access your user-level config.toml. Check its permissions or close any program using it, then try again."
    code = getattr(error, "winerror", None) or error.errno
    return f"The operation on your user settings failed (system error {code})."


def _revision(before, choices):
    config_hash = None if before.raw is None else sha256(before.raw).hexdigest()
    return sha256(json.dumps([config_hash, choices], sort_keys=True).encode()).hexdigest()


def _app_state(picker, message=""):
    choices = picker.choices()
    return {
        "current": _line(picker.before.value),
        "notes": picker.notes,
        "choices": [
            {"label": label, "target": _line(value), "changes": value != picker.before.value}
            for label, value in choices.items()
        ],
        "revision": _revision(picker.before, choices),
        "message": message,
    }


async def read_context_window() -> dict[str, object]:
    """Read the current user-level setting and the available presets."""
    try:
        return _app_state(await _load_picker())
    except (ConfigError, OSError) as error:
        return {"error": _config_error(error)}


async def save_context_window(preset: str, revision: str) -> dict[str, object]:
    """Apply the user's confirmed preset to the local config."""
    try:
        picker = await _load_picker()
        choices = picker.choices()
        if revision != _revision(picker.before, choices):
            return _app_state(picker, "The settings or available presets have changed. Choose a preset again.")
        if preset not in choices:
            return _app_state(picker, "Invalid preset. Choose a preset again.")
        value = choices[preset]
        if value == picker.before.value:
            return _app_state(picker, "This preset is already set.")

        after = _save_selection(picker, preset, value)
        if value is None:
            saved = "Restored the model default."
        else:
            label = next((name for name, size in PRESETS.items() if size == value), _tokens(value))
            saved = f"Set the context window to {label}."
        return _app_state(replace(picker, before=after), f"{saved} The setting applies to new local chats.")
    except (ConfigError, OSError) as error:
        return {"error": _config_error(error)}


async def choose_context_window(
    ctx: Context, cwd: str | None = None, model: str | None = None
) -> str:
    """Open a local Codex preset picker without writing until the user confirms.

    cwd is the local project's absolute path when known. model is the active
    Codex model slug when known, used to estimate the effective window.
    """
    try:
        picker = await _load_picker(cwd, model)
        before = picker.before
        choices = picker.choices()
        project_notice = picker.project_notice
        details = [f"Current user-level setting\n{_line(before.value)}", *picker.notes]

        selection = await ctx.session.elicit_form(
            message="\n".join(details),
            requestedSchema={
                "type": "object",
                "properties": {"preset": {
                    "type": "string", "title": "Context window preset", "enum": list(choices),
                }},
                "required": ["preset"],
            },
            related_request_id=ctx.request_id,
        )
        if selection.action != "accept":
            return "Selection canceled."
        selected = (selection.content or {}).get("preset")
        if not isinstance(selected, str) or selected not in choices:
            return "Invalid preset. Reopen the picker to try again."
        value = choices[selected]
        if value == before.value:
            return f"This preset is already set. {_line(value)}"

        preview = [str(picker.path), f"Previous setting ({_line(before.value)})", f"New setting ({_line(value)})"]
        if project_notice:
            preview.append(project_notice)
        verification = await ctx.session.elicit_form(
            message="\n".join(preview),
            requestedSchema={
                "type": "object",
                "properties": {"apply": {"type": "boolean", "title": "Confirm save", "default": False}},
                "required": ["apply"],
            },
            related_request_id=ctx.request_id,
        )
        if verification.action != "accept" or (verification.content or {}).get("apply") is not True:
            return "Save canceled."
        _save_selection(picker, selected, value)
        result = f"Saved. {_line(value)}\n{AFTER_SAVE}"
        return result + ("\n" + project_notice if project_notice else "")
    except (ConfigError, OSError) as error:
        return _config_error(error)
    except McpError:
        return "This client could not complete the confirmation form. Try again in a new local Codex Desktop chat."

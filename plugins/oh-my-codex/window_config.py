"""Read and update the user-level Codex context window."""

import os
import stat
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

import tomlkit
from tomlkit.exceptions import TOMLKitError

SETTING = "model_context_window"
UTF8_BOM = b"\xef\xbb\xbf"


class ConfigError(Exception):
    """A configuration error that can be shown without exposing file contents."""


@dataclass(frozen=True)
class Snapshot:
    raw: bytes | None
    value: int | None


def config_path():
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    return (home / "config.toml").resolve()


def _read(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def _parse(raw):
    try:
        return tomlkit.parse((raw or b"").decode("utf-8-sig"))
    except (TOMLKitError, UnicodeDecodeError):
        raise ConfigError("Could not parse the user-level config.toml. Fix the TOML syntax and try again.") from None


def read_config(path):
    raw = _read(path)
    value = _parse(raw).unwrap().get(SETTING)
    if value is not None and (type(value) is not int or not 0 < value < 2**63):
        raise ConfigError("The user-level model_context_window must be a positive integer. Correct it and try again.")
    return Snapshot(raw, value)


@contextmanager
def _writer_lock(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    # The OS releases the lock if a plugin process exits during a write.
    with (path.parent / ".context-window.lock").open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise ConfigError("The context window is being changed elsewhere. Reopen the picker in a moment.") from None
        yield


def _replace_existing(src, dst):
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        # ReplaceFileW retains the existing file's Windows ACL.
        replace = ctypes.WinDLL("kernel32", use_last_error=True).ReplaceFileW
        replace.argtypes = (
            wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.LPCWSTR,
            wintypes.DWORD, wintypes.LPVOID, wintypes.LPVOID,
        )
        replace.restype = wintypes.BOOL
        if not replace(str(dst), str(src), None, 0, None, None):
            raise ctypes.WinError(ctypes.get_last_error())
    else:
        os.chmod(src, stat.S_IMODE(dst.stat().st_mode))
        os.replace(src, dst)


def save_window(path, before, value):
    with _writer_lock(path):
        if _read(path) != before.raw:
            raise ConfigError("Settings changed after the preview. Reopen the picker to try again.")
        if value == before.value:
            return before
        doc = _parse(before.raw)
        if value is None:
            del doc[SETTING]
        else:
            doc[SETTING] = value
        text = tomlkit.dumps(doc)
        raw = before.raw or b""
        if b"\r\n" in raw and b"\n" not in raw.replace(b"\r\n", b""):
            text = text.replace("\r\n", "\n").replace("\n", "\r\n")
        prefix = UTF8_BOM if raw.startswith(UTF8_BOM) else b""
        content = prefix + text.encode("utf-8")

        with tempfile.NamedTemporaryFile(
            dir=path.parent, prefix=".context-window-", suffix=".tmp", delete=False
        ) as temp:
            temp_path = Path(temp.name)
        try:
            with temp_path.open("wb") as temp:
                temp.write(content)
                temp.flush()
                os.fsync(temp.fileno())
            if _read(path) != before.raw:
                raise ConfigError("Settings changed before the save. Reopen the picker to try again.")
            if before.raw is None:
                os.link(temp_path, path)
            else:
                _replace_existing(temp_path, path)
            after = read_config(path)
            if after.raw != content or after.value != value:
                raise ConfigError("Settings changed after saving. Reopen the picker to verify them.")
            return after
        finally:
            temp_path.unlink(missing_ok=True)

# Oh My Codex

## Ask Sine

Type `$` in a Codex chat, select **Ask Sine**, and describe what you want to accomplish.

```text
$oh-my-codex:ask-sine I'm deciding between a full-time job and freelancing. I want to compare income stability and control over my schedule.
```

Ask Sine explains why **Decision Architect** fits this request and gives you `$oh-my-codex:decision-architect` to invoke in chat. If you need several skills, it recommends an order.

## Conversation Skills

Type `$` in a Codex chat, select an **Oh My Codex** skill, and add your question or context. For example, select **Thinking Partner** and type "I want to change jobs, but I'm not sure which direction to take."

| Skill | Command |
| --- | --- |
| Thinking Partner | `$oh-my-codex:thinking-partner` |
| Ruthless Critic | `$oh-my-codex:ruthless-critic` |
| Reverse Engineering | `$oh-my-codex:reverse-engineering` |
| Expert Simulator | `$oh-my-codex:expert-simulator` |
| Decision Architect | `$oh-my-codex:decision-architect` |
| Opportunity Hunter | `$oh-my-codex:opportunity-hunter` |
| Learning Accelerator | `$oh-my-codex:learning-accelerator` |
| System Builder | `$oh-my-codex:system-builder` |
| Knowledge Extractor | `$oh-my-codex:knowledge-extractor` |
| Strategic Advisor | `$oh-my-codex:strategic-advisor` |

## Context Window

After installation, open a local Codex chat and select **Oh My Codex** from the menu for adding tabs to the right-hand panel.

Choose a preset, review the value, and click **Save settings**. The panel confirms that the setting applies to new local chats. To open the picker from a local chat, select `@Oh My Codex` and type "Open the context window picker."

| Preset | User-level `model_context_window` |
| --- | ---: |
| 272K | `272000` |
| 500K | `500000` |
| 1M | `1050000` |

The plugin updates `model_context_window` in `$CODEX_HOME/config.toml`. It uses `~/.codex/config.toml` if `CODEX_HOME` is unset. Codex uses its configured compaction threshold.

**Restore model default** removes the user-level override. You can undo your last save while the same tool process is running. New chats pick up the updated setting. Reload any open chats to apply it there.

The right-hand panel estimates usable context from your local default model. If you open the picker via `@Oh My Codex`, it uses the active model and shows whether project settings take precedence. Check the actual context window in a new chat.

The plugin requires Codex Desktop on Windows and `uv` on your `PATH`. On first launch, `uv` prepares a Python 3.11 or later environment and installs the dependencies. If you previously installed **Context Window**, you can disable or uninstall it after installing **Oh My Codex**.

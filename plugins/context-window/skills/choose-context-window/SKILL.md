---
name: choose-context-window
description: Open the Codex context-window picker when the user asks to switch, restore or undo the local context-window preset. Supports 272K, 500K, and 1M.
---

Call the plugin's choose_context_window tool to open the native form. Pass the absolute directory of the current local project if available. Pass the active model slug only if the session identifies it. The tool obtains the user's selections and confirmation via Codex. Relay its result. To undo, reopen the same tool and let the user choose the undo option.

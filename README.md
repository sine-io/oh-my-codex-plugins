# Oh My Codex Plugins

Oh My Codex is a Codex desktop plugin with local context window settings, 11 conversation skills, and Ask Sine for skill recommendations.

| Feature | What it does |
| --- | --- |
| [Ask Sine](plugins/oh-my-codex/README.md#ask-sine) | Describe what you need and get a skill recommendation with a command to invoke it. |
| [Context Window](plugins/oh-my-codex/README.md#context-window) | Choose 272K, 500K, or 1M and save the preset to your local Codex settings. |
| [Product Innovation](plugins/oh-my-codex/README.md#product-innovation) | Start with a sector or product idea and work toward a small experiment, one question at a time. |
| [Conversation Skills](plugins/oh-my-codex/README.md#conversation-skills) | Use prompts in chat to clarify problems, critique ideas, compare options, and more. |

## Add the plugin marketplace

In Codex Desktop, open **Plugins**, select **Add**, and choose **Add marketplace**. Use the settings below.

| Field | Value |
| --- | --- |
| Source | `https://github.com/sine-io/oh-my-codex-plugins.git` |
| Git ref | `main` |
| Sparse paths | Leave blank |

Open the **Oh My Codex Plugins** marketplace and install **Oh My Codex**. Type `$` in a chat to select a skill. To set the context window, add the **Oh My Codex** tab to the right-hand panel of a local chat.

If you already have **Oh My Codex**, refresh the marketplace to get version 1.5.0. If Codex still shows an older version, uninstall and reinstall **Oh My Codex**.

To migrate from the legacy **Context Window** plugin, refresh the marketplace and install **Oh My Codex**, then disable or uninstall the legacy plugin. The new plugin shows the preset saved in your local Codex settings.

## Repository layout

- `.agents/plugins/marketplace.json` registers the Oh My Codex install path.
- `plugins/oh-my-codex/` contains the plugin manifest, local MCP server, interface, skills, and usage guide.
- `tests/context-window/` contains the tests for the context window settings.

Add skill folders under `plugins/oh-my-codex/skills/`. Tools with an interface use the same MCP server. The `open_toolbox` tool opens the chat's right-hand panel.

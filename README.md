# Oh My Codex Plugins

Oh My Codex 是一个 Codex 桌面端插件，提供本机上下文窗口设置、10 个对话技能和 Ask Sine 技能推荐。

| 功能 | 用途 |
| --- | --- |
| [Ask Sine](plugins/oh-my-codex/README.md#ask-sine) | 描述你的需求，获取适合的技能和调用命令。 |
| [上下文窗口](plugins/oh-my-codex/README.md#上下文窗口) | 选择 272K、500K 或 1M，确认后保存为本机 Codex 的上下文窗口设置。 |
| [对话技能](plugins/oh-my-codex/README.md#对话技能) | 在聊天中调用中文提示词，用于澄清问题、批评想法、比较选项等。 |

## 添加插件市场

在 Codex 桌面端打开「插件 → 添加 → 添加插件市场」，填写以下内容。

| 字段 | 值 |
| --- | --- |
| 来源 | `https://github.com/sine-io/oh-my-codex-plugins.git` |
| Git 引用 | `main` |
| 稀疏路径 | 留空 |

添加后打开 **Oh My Codex Plugins**，安装 **Oh My Codex**。在聊天中输入 `$` 可以选择对话技能。要设置上下文窗口，请在本机聊天的右侧面板添加 **Oh My Codex** 标签页。

已安装 **Oh My Codex** 的用户可以刷新插件市场获取 1.4.0 版。如果刷新后仍看不到 **Ask Sine**，卸载后重新安装 **Oh My Codex**。

从旧版迁移时，刷新插件市场后安装 **Oh My Codex**，再停用或卸载旧的「上下文窗口」插件。已保存的档位存放在本机 Codex 配置里，安装新版后可在设置页看到。

## 目录

- `.agents/plugins/marketplace.json` 登记 Oh My Codex 的安装路径。
- `plugins/oh-my-codex/` 存放插件清单、本地 MCP 服务、界面、技能和使用说明。
- `tests/context-window/` 存放上下文窗口配置逻辑的测试源码。

新增技能时，将技能目录放在 `plugins/oh-my-codex/skills/` 下。需要界面的工具通过同一个 MCP 服务注册，`open_toolbox` 是聊天右侧面板入口。

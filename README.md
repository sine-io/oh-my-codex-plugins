# Oh My Codex Plugins

Oh My Codex 是一个 Codex 桌面端插件。安装一次，就可以从一个侧栏入口打开插件内的工具。

| 插件 | 用途 |
| --- | --- |
| [上下文窗口](plugins/oh-my-codex/README.md) | 选择 272K、500K 或 1M，确认后保存为本机 Codex 的上下文窗口设置。 |

## 添加插件市场

在 Codex 桌面端打开「插件 → 添加 → 添加插件市场」，填写以下内容。

| 字段 | 值 |
| --- | --- |
| 来源 | `https://github.com/sine-io/oh-my-codex-plugins.git` |
| Git 引用 | `main` |
| 稀疏路径 | 留空 |

添加后打开 **Oh My Codex Plugins**，安装 **Oh My Codex**。在 Codex 左侧「⋯」中找到 **Oh My Codex**，悬停并点图钉固定到侧栏。点击固定后的图标即可打开上下文窗口设置。

从旧版迁移时，刷新插件市场后安装 **Oh My Codex**，再停用或卸载旧的「上下文窗口」插件。已保存的档位存放在本机 Codex 配置里，安装新版后可在设置页看到。

## 目录

- `.agents/plugins/marketplace.json` 登记 Oh My Codex 的安装路径。
- `plugins/oh-my-codex/` 存放插件清单、本地 MCP 服务、界面、技能和使用说明。
- `tests/context-window/` 存放上下文窗口配置逻辑的测试源码。

新增功能时，在 `plugins/oh-my-codex/` 下添加对应模块，通过同一个 MCP 服务注册。`open_toolbox` 是侧栏入口。

# Oh My Codex Plugins

Codex 桌面端插件合集。

| 插件 | 用途 |
| --- | --- |
| [上下文窗口](plugins/context-window/README.md) | 选择 272K、500K 或 1M，确认后保存为本机 Codex 的上下文窗口设置。 |

## 添加插件市场

在 Codex 桌面端打开「插件 → 添加 → 添加插件市场」，填写以下内容。

| 字段 | 值 |
| --- | --- |
| 来源 | `https://github.com/sine-io/oh-my-codex-plugins.git` |
| Git 引用 | `main` |
| 稀疏路径 | 留空 |

添加后打开 **Oh My Codex Plugins**，安装「上下文窗口」。

## 目录

- `.agents/plugins/marketplace.json` 登记合集中的插件及其安装路径。
- `plugins/<name>/` 存放各插件的清单、运行代码、技能和使用说明。
- `tests/<name>/` 存放各插件的测试源码。

新增插件时，在 `plugins/` 下建立独立目录，并在市场清单的 `plugins` 数组中追加一项。

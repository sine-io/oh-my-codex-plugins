# Oh My Codex

## Ask Sine

在 Codex 聊天输入 `$` 选择 **Ask Sine**，然后用自己的话描述你想解决的问题。

```text
$oh-my-codex:ask-sine 我在全职工作和自由职业之间犹豫，想比较收入稳定性和时间自主性。
```

Ask Sine 会说明为什么选「决策架构师」，并给出 `$oh-my-codex:decision-architect`，供你在聊天中调用。需要多个技能时，它会给出调用顺序。

## 对话技能

在 Codex 聊天输入 `$`，选择 **Oh My Codex** 的技能，再写下你的问题或背景。例如，选中「思考伙伴」后输入「我想换工作，但还没想好方向」。

| 技能 | 调用名称 |
| --- | --- |
| 思考伙伴 | `$oh-my-codex:thinking-partner` |
| 毫不留情的批评者 | `$oh-my-codex:ruthless-critic` |
| 逆向工程 | `$oh-my-codex:reverse-engineering` |
| 专家模拟器 | `$oh-my-codex:expert-simulator` |
| 决策架构师 | `$oh-my-codex:decision-architect` |
| 机会猎手 | `$oh-my-codex:opportunity-hunter` |
| 学习加速器 | `$oh-my-codex:learning-accelerator` |
| 系统构建者 | `$oh-my-codex:system-builder` |
| 知识提取器 | `$oh-my-codex:knowledge-extractor` |
| 战略顾问 | `$oh-my-codex:strategic-advisor` |

## 上下文窗口

安装后，打开一个本机 Codex 聊天，在右侧面板的添加标签页菜单中选择 **Oh My Codex**。

选择档位，查看将要写入的值，再点「保存配置」。保存后，面板会提示新建本机聊天时生效。也可以在本机聊天中选择 `@Oh My Codex` 并输入「打开上下文窗口档位选择」。

| 档位 | 用户级 `model_context_window` |
| --- | ---: |
| 272K | `272000` |
| 500K | `500000` |
| 1M | `1050000` |

插件更新 `$CODEX_HOME/config.toml` 中的 `model_context_window`。未设置 `CODEX_HOME` 时使用 `~/.codex/config.toml`。压缩阈值继续使用 Codex 当前配置。

「恢复模型默认」移除用户级覆盖。同一个工具进程内可以撤销上一次保存。新聊天会读取新配置，已打开的聊天需要重新载入。

右侧面板根据本机默认模型估算可用窗口。在聊天中通过 `@Oh My Codex` 打开选择表单时，表单会参考当前模型，并提示项目配置是否优先。实际可用窗口以新聊天的读数为准。

运行需要 Windows 上的 Codex 桌面端，以及本机 `PATH` 中的 `uv`。插件首次启动时由 `uv` 准备 Python 3.11 或以上的运行环境和依赖。此前安装过「上下文窗口」的用户，可在安装 **Oh My Codex** 后停用或卸载旧插件。

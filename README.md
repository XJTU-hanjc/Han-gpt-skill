# Han-gpt-skill
## 在用技能

仓库保留 8 个在用技能。[归档区](archive/) 单独保存 4 个已停用技能。换电脑时，按需复制下表链接指向的完整目录到 `~/.codex/skills/`，保留其中的脚本、模板与参考资料。同步个人技能时跳过 `archive/`、`docs/` 和 `mcp/`。

| 技能 | 用途 | 上游项目 |
|---|---|---|
| [pvca-size-calculate](pvca-size-calculate/) | PVCA 驱动器裁切尺寸，见下方 `pvccalculate` 示例。 | 个人规则 |
| [pvc-gel-memory](pvc-gel-memory/) | 查阅 PVC gel 驱动器研究背景和已有笔记。 | 个人规则 |
| [lab-plot-style](lab-plot-style/) | 科研曲线、论文组图、机理示意图及控制框图。 | 个人规则 |
| [experiment-file-management](experiment-file-management/) | 管理实验批次、原始数据、脚本和结果版本。 | 个人规则 |
| [literature-search](literature-search/) | 检索论文、核实 DOI 与期刊分区。 | 个人规则 |
| [agent-reach](agent-reach/) | 只读检索跨平台内容。另需安装 Agent Reach 工具并在各设备上配置登录。 | [Agent Reach](https://github.com/Panniantong/Agent-Reach) |
| [grilling](grilling/) | 分轮追问，梳理计划中的关键决策和依赖关系。 | [Matt Pocock Skills](https://github.com/mattpocock/skills) |
| [ponytail](matlab-python-coding-debugging/ponytail/) | 面向 MATLAB 和 Python 科研代码的精简实现与调试。复制链接指向的 `ponytail/` 子目录即可。 | [Ponytail](https://github.com/DietrichGebert/ponytail) |

## PVCA 裁切尺寸计算

在 Codex 中使用 `$pvca-size-calculate` 指定技能。日常提问可以写「pvccalculate，膜尺寸 172 × 48 mm」。

按[默认规则](pvca-size-calculate/SKILL.md)，这组尺寸对应下表，单位均为 mm。

| 部件 | 长 × 宽 | 中心孔直径 |
|---|---:|---:|
| PVC gel 膜 | 172 × 48 | Φ1.5 |
| 阳极 | 170 × 46 | Φ1.8 |
| 阴极 | 168 × 44 | Φ2.8 |

## 实验项目文件管理

[`experiment-file-management`](experiment-file-management/) 按批次归档原始采集，分开放置处理数据、脚本和图件，并记录用户补充、修改要求及结果版本。项目根目录的 `AGENTS.md` 和 `README.md` 随项目迁移，便于在新位置继续处理。

将整个 `experiment-file-management/` 目录复制到个人 skills 目录。安装后可以说「用 `$experiment-file-management` 整理这次实验数据」。

## 科研绘图：lab-plot-style

[`lab-plot-style`](lab-plot-style/) 支持实验曲线、论文组图、机理示意图和控制框图。新版包含 Python 和 MATLAB 绘图脚本，按成品尺寸设置文字与线宽。

![科研绘图四面板示例：时域波形、频率响应、实验与模型、带误差棒的多组对比](docs/images/lab-plot-style-preview.svg)

*四面板均使用合成示例数据，展示旧版曲线样式。新版配色与字号见[数据图指南](lab-plot-style/references/data-plot.md)。*

在另一台电脑上，将整个 `lab-plot-style/` 目录复制到个人 skills 目录（默认 `~/.codex/skills/`）。安装后，可以这样调用：

> 用 `$lab-plot-style` 把三组实验数据画在同一张图里，用三种颜色区分，保留原始数据点和单位。

采样率、标定关系和数据处理方法由各实验单独指定。[技能说明](lab-plot-style/SKILL.md) · [旧版 Matplotlib 样式文件](lab-plot-style/assets/lab.mplstyle)

## 文献库 MCP

[Zotero + 坚果云文献库 MCP](mcp/zotero-library/README.md) 为 Codex 提供文献检索、摘要读取、PDF 下载与按页阅读、增量同步及知识目录查询。

- [安装与诊断](mcp/zotero-library/INSTALL.md)
- 支持 Windows，凭据保存于各设备的 Windows 凭据管理器。
- 源码和分类目录可以跨设备复用；凭据、文献缓存、PDF 和私人阅读记录不随仓库上传。
- `mcp/` 是独立服务目录，不作为 skill 安装。

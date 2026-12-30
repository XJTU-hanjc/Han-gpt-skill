# 已停用技能

下列技能已于 2026-12-29 移入归档。常规安装与跨设备同步时跳过整个 `archive/` 目录。

| 归档目录 | 原用途 | 原始说明 |
|---|---|---|
| [research-image-vision](research-image-vision/) | 科研图像分析、OCR 和局部裁切 | [查看](research-image-vision/SKILL.archived.md) |
| [token-economy](token-economy/) | 控制上下文长度和输出篇幅 | [查看](token-economy/SKILL.archived.md) |
| [hatch-pet](hatch-pet/) | 制作和验证桌面宠物 | [查看](hatch-pet/SKILL.archived.md) |
| [visio-experimental-schematic-design](visio-experimental-schematic-design/) | 绘制 Visio 科研示意图 | [查看](visio-experimental-schematic-design/SKILL.archived.md) |

每个技能的入口已从 `SKILL.md` 改名为 `SKILL.archived.md`，避免扫描目录时自动加载。文件内容和配套资源保持原样。

## 恢复单个技能

1. 将所需目录完整复制到 `~/.codex/skills/` 下，保留原目录名。若本机已有同名目录，先核对差异。
2. 在复制出的目录中将 `SKILL.archived.md` 改回 `SKILL.md`。
3. 在 Codex 的技能列表中确认技能已出现。需要跨设备重新启用时，再将该目录移回仓库根目录并更新[在用清单](../README.md)。

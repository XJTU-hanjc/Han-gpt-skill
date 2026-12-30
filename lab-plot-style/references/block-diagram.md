# 可编辑框图

先从用户资料整理每一条“来源、去向、信号/动作、是否有方向”。不要因为有传感器就凭空闭合反馈回路。区分供能与测量路径，逻辑分支注明条件。只有确认是双向关系才用双向箭头。

- 先排主链，再安排采集支路和反馈通道。等层同尺寸、端口对齐、正交走线，避免穿过无关节点、箭头压字和真假交点。短标签就近标注，避免用颜色单独编码。复杂系统按层或子系统拆图。
- 原生 .drawio 用独立 mxCell 节点、唯一稳定 id、真实 source/target 连线和可编辑文字。修改已有文件时保留标识、图层、页面与原有对象。明确指定 Visio 等软件时用对应格式，不改扩展名冒充。
- 小型矩形图可用 [blocks.py](../scripts/python/blocks.py)，只需 Python 标准库。路径按技能目录解析。每个节点为 (文字, x, y, 宽, 高)，坐标从左上开始。每条边为 (源 id, 源端口, 目标 id, 目标端口, 转折点列表)。端口 L/R/T/B 在边的中点，路由手动指定。下例为演示拓扑。

```python
from blocks import write_blocks
nodes = {"in": ("输入",20,20,100,40), "out": ("输出",180,20,100,40)}
write_blocks("signal", (300,80), nodes, [("in","R","out","L",[])])
```

脚本同时生成原生 .drawio 和同源 .svg 预览。它检查矩形重叠、端点、正交路径与穿框，不自动排版；复杂图可直接写 XML。手动检查文字空间、重叠线和箭头朝向。若安装了 draw.io 桌面版，优先使用实际 CLI 导出并检查，例如 Windows 用 draw.io.exe --export --format svg --output preview.svg diagram.drawio。没有客户端时标明 SVG 是同源预览，不能声称已在客户端验证。

工作流参考 [Draw.io Diagrams](https://github.com/Agents365-ai/drawio-skill/tree/main/skills/drawio-skill)，本地不依赖其 CLI 工具包。

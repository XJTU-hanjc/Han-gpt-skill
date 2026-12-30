# 装置、结构、机理和图形摘要

先区分图的任务。装置图交代相对位置与测量方向，结构图展示层次与接触关系，机理图比较状态及变化，摘要图用一条主线串联问题、方法和有证据的发现。若核心是功能模块间的信号，转到 [框图](block-diagram.md)。

- 根据照片、草图或描述列出部件与连接。完整图与局部放大用同一观察方向，标明放大区域。机理对比保持参照面、缩放、层序与视角相同，必要时标明“示意，非等比例”。只有已知标定才加比例尺。
- 如画凝胶器件，以本次结构为准。逐项核对电极、凝胶、支承、约束和测量位置。区分位移、力、场方向与信号，不猜极性、方向、厚度或变形倍数。实测轮廓与推测机理分开标记。
- 先排主图，再放文字。引线落到对象，转折少，避免跨字。共用一套语义配色，用纹理和标签区分相邻材料。图形摘要缩到目标尺寸后仍能顺着箭头读懂。
- 默认使用原生 SVG 几何元素。设置毫米宽高与 viewBox 一致。按部件分组并设易懂 id，轮廓、引线、标注与背景分层，箭头用 marker 或明确的路径。保留 text，避免外链资源、脚本及把整张位图包进 SVG。可用 Python 标准库 xml.etree.ElementTree 生成，按需使用用户指定的软件。
- 输出前检查文字实际宽度、上下标、线端与目标、裁切和灰度。若投稿需要文字转曲，另存副本，保留可编辑源。照片保留原始文件与处理说明。关键结构不靠生成式图像填补。

可选 [位移定义 SVG 示例](../assets/displacement.svg) 展示两状态对照、参考虚线与尺寸箭头。复制到当前工作区后按真实对象替换，勿将该示例的结构或弯曲方向当作用户装置的依据。

设计参考 [Scientific Illustration Guide](https://github.com/wentorai/research-plugins/tree/main/skills/tools/diagram/scientific-illustration-guide) 和 [Nature Figure 矢量规则](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/references/vector-schematic-style-rules.md)。

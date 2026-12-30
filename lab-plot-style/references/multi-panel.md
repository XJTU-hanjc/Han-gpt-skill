# 多面板与组合图

- 先标出每块的作用，按阅读顺序标 a、b、c。标号放统一基线，跨列主图可占多个网格。若内容未定，先读 [组图规划](figure-planner.md)。
- 同类面板按坐标轴的实际绘图区对齐。用 Matplotlib GridSpec / constrained layout 或 MATLAB tiledlayout 统一列宽、行高、沟槽和外边距。为共享图例、色条、标注单独留位。故意跨格或等比例图像独立判断，不强拉宽。
- 比较同量纲绝对量时共享量程和刻度，不同量程明确标示。相同组使用一致配色、标记和顺序。图像保持真实比例，装置图的箭头不跨进数据轴。禁止把曲线截图再描成测量值。
- 在最终布局完成后检查坐标轴边界。对相同行列分别比较绘图区起点与宽高，差异超过约 0.5 mm 时复核。Python 可用 labplot.grid_issues([[ax1, ax2], [ax3, ax4]]) 检查规则矩阵，跨格布局按可比行列分开检查。
- 优先从原始脚本按成品比例重绘。混排矢量图时保留可编辑文字、线条和图层，合并时避免 SVG id 冲突。组图后再核对实际字号、单位、图号、面板字母和图注。

设计参考 [Nature Figure 多面板组织](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/references/multipanel-evidence-architecture.md)。

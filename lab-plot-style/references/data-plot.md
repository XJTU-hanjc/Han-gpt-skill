# 论文数据图

图例线段取原默认长度的一半。MATLAB 在创建图例后调用 labplotFrame，固定 ItemTokenSize 第一项为 15 pt，保留原高度。Matplotlib 使用 legend.handlelength = 1.0。重复排版不再减半，数据曲线的长度和线宽保持不变。

英文、数字和单位用 Arial，中文用宋体（SimSun）。轴标签 9 pt，刻度和图例 8 pt。MATLAB 中纯中文文字显式指定 FontName 为宋体。中英混排的轴名、图例、刻度或注释按文字切换字体，例如 xlabel(ax,'\fontname{宋体}时间\fontname{Arial} (s)','Interpreter','tex')。保留用户提供的数学表达式，检查导出后的中文与单位。

个人默认样式适用于普通二维坐标图，包括组图中的独立子图。颜色依次为 `#175E87`、`#BE5022`、`#147866`、`#79569D`、`#925821`。四边黑色实线约 0.85 pt，左下刻度向内，上边与右边只保留框线。图例需要时用白色不透明底、黑色直角框，优先放右上角。导出后逐边核实，避免镜像刻度。双轴图如需右侧读数则按实际需求处理。

1. 识别列、单位、工况、原始值与统计量。保留缺失段、真实时间、点位和异常值。仅改样式时不滤波、归零、拟合、重采样、截取区间或改变单位。绘频谱前核实采样时间、幅值定义、窗函数与归一化，标定依据来自本次实验。
2. 连续记录画线，离散条件用点，拟合线与观测点分开标识。分布优先显示原始样本。误差棒或带状区在图注交代 n、独立重复单元及 SD/SEM/CI 的实际定义。未知时不代填。热图比较同一物理量时共用色标范围，发散色仅用于有明确参考值的数据。
3. 轴名写物理量及单位，数值避免无意义精度。柱长表示绝对量时保留零点。局部放大标范围。信号极密时调整布局或线宽，不为美观丢掉峰值。比较组同时区分线型或标记，图例放在无遮挡处，必要时移出绘图区。

## 运行

Python 需要 Matplotlib 3.6+。将技能的 scripts/python 绝对路径临时加入脚本搜索路径，或交付时将 labplot.py 与绘图脚本同放。下面的 t、y、xlabel、ylabel、stem 都来自当前任务。

```python
import matplotlib.pyplot as plt
from labplot import paper, export
with paper():
    fig, ax = plt.subplots(figsize=(89/25.4, 62/25.4), layout="constrained")
    ax.plot(t, y)
    ax.set(xlabel=xlabel, ylabel=ylabel)
    issues = export(fig, stem)
    print(issues)
```

MATLAB 用 [labplotFigure.m](../scripts/matlab/labplotFigure.m) 新建图。绘图、设置标签与图例后，每个常规二维轴调用 [labplotFrame.m](../scripts/matlab/labplotFrame.m) 补齐上、右边线，避免 box on 产生镜像刻度。将这两个函数与交付的脚本放在一起。可用 tiledlayout 替代 axes。已有工程保留原数据和图对象，按成品尺寸调整。

```matlab
f = labplotFigure(89,62);
ax = axes('Parent',f);
plot(ax,t,y);
xlabel(ax,xLabel); ylabel(ax,yLabel);
% 多组数据可先调用 legend(ax,groupNames)。
labplotFrame(ax);
drawnow;
print(f, [stem '.pdf'], '-dpdf', '-painters');
print(f, [stem '.png'], '-dpng', '-r600');
```

MATLAB 的 print -painters 有时替换字体或把中文转为轮廓。检查导出的 PDF 字体和最终渲染，尤其注意中文、负号、上下标。要求可编辑文字或嵌入指定字体时，可试用 exportgraphics(f,[stem '.pdf'],'ContentType','vector') 并重新量页面尺寸和检查字体。保留 .m 或 .fig 源文件。

图层含透明度或密集散点时检查矢量输出。需要时仅栅格化高密度图层，保留文本与轴线。单独导出可编辑代码及相对数据路径。

参考 [Nature Figure](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-figure) 的按物理尺寸作图和后端选择思路。这里的默认值是本地建议。

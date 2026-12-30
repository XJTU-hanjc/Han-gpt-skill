function labplotFrame(ax)
%LABPLOTFRAME Four sides, with ticks only at bottom and left, for 2-D plots.
if numel(ax.YAxis) ~= 1 || ~isequal(ax.View,[0 90])
    error('labplotFrame:Axes','Use a single-y, 2-D Cartesian axes.');
end
set(ax,'Box','off','TickDir','in','XAxisLocation','bottom','YAxisLocation','left', ...
    'XColor','k','YColor','k','LineWidth',0.85,'Layer','top');
% Pin final point sizes so MATLAB does not shrink them on a small canvas.
ax.FontUnits = 'points';
ax.FontSize = 8;
ax.XLabel.FontSize = 9;
ax.YLabel.FontSize = 9;
if ~isempty(ax.Legend)
    ax.Legend.FontSize = 8;
    ax.Legend.ItemTokenSize(1) = 15;
    set(ax.Legend,'Box','on','Color','w','TextColor','k','EdgeColor','k','LineWidth',0.65);
end
% Hidden from the legend and excluded from automatic limit calculations.
delete(findall(ax,'Type','line','Tag','LabPlotTopRight'));
edge = line(ax,NaN,NaN,'Tag','LabPlotTopRight','Color','k','LineStyle','-', ...
    'LineWidth',ax.LineWidth,'Clipping','off','HitTest','off','PickableParts','none', ...
    'HandleVisibility','off','XLimInclude','off','YLimInclude','off');
refreshEdge(ax,edge);
% The listeners live only as long as this edge, including when the axes are restyled.
props = {'XLim','YLim','XDir','YDir','LineWidth'};
for i=1:numel(props)
    watch(i) = listener(ax,props{i},'PostSet',@(~,~)refreshEdge(ax,edge)); %#ok<AGROW>
end
setappdata(edge,'LabPlotListeners',watch);
end

function refreshEdge(ax,edge)
if ~isgraphics(edge) || ~isgraphics(ax), return; end
x = ax.XLim;
y = ax.YLim;
if strcmp(ax.XDir,'reverse'), x = flip(x); end
if strcmp(ax.YDir,'reverse'), y = flip(y); end
set(edge,'XData',x([1 2 2]),'YData',y([2 2 1]),'LineWidth',ax.LineWidth);
end

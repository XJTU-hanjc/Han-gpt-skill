"""Small orthogonal diagrams with editable draw.io cells and a companion SVG."""
from pathlib import Path
import xml.etree.ElementTree as ET
from itertools import combinations

INK = "#20394A"
EDGE = "#246481"
FILL = "#EDF5F8"


def _anchor(node, side):
    _, x, y, w, h = node
    u, v = {"L": (0,.5), "R": (1,.5), "T": (.5,0), "B": (.5,1)}[side]
    return (x+w*u, y+h*v), (u,v)


def _check_path(points, nodes, width, height):
    for x, y in points:
        if not (0 <= x <= width and 0 <= y <= height):
            raise ValueError("Path outside page")
    for (x,y),(u,v) in zip(points,points[1:]):
        if (x == u) == (y == v):
            raise ValueError("Use nonzero horizontal or vertical segments")
        for label,a,b,w,h in nodes.values():
            if (min(x,u)<a+w and max(x,u)>a and min(y,v)<b+h and max(y,v)>b):
                raise ValueError(f"Path crosses {label}")


def write_blocks(stem, size, nodes, edges, font=14):
    width, height = size
    sub = ET.SubElement
    doc = ET.Element("mxfile")
    page = sub(doc, "diagram", id="sheet", name="Diagram")
    model = sub(page,"mxGraphModel", page="1", pageWidth=str(width), pageHeight=str(height))
    root = sub(model,"root")
    sub(root,"mxCell",id="0")
    sub(root,"mxCell",id="1",parent="0")
    svg = ET.Element("svg",xmlns="http://www.w3.org/2000/svg",
                     viewBox=f"0 0 {width} {height}",width=str(width),height=str(height))
    sub(svg,"rect",width="100%",height="100%",fill="white")
    arrow = sub(sub(svg,"defs"),"marker",id="tip",orient="auto",markerUnits="userSpaceOnUse",
                markerWidth="9",markerHeight="8",refX="9",refY="4")
    sub(arrow,"path",d="M0 0 L9 4 L0 8 Z",fill=EDGE)
    for p,q in combinations(nodes.values(),2):
        _,x,y,w,h = p
        _,a,b,c,d = q
        if x<a+c and a<x+w and y<b+d and b<y+h:
            raise ValueError("Overlapping nodes")
    for key,(label,x,y,w,h) in nodes.items():
        if not (0<=x<x+w<=width and 0<=y<y+h<=height):
            raise ValueError(f"Node outside page: {key}")
        lines = label.splitlines()
        if not lines or len(lines)*font*1.3>h:
            raise ValueError(f"Check label height: {key}")
        style = (f"rounded=0;html=0;align=center;verticalAlign=middle;fillColor={FILL};"
                 f"strokeColor={EDGE};strokeWidth=1.4;fontSize={font};fontColor={INK};fontFamily=Arial;")
        cell = sub(root,"mxCell",id="n-"+key,parent="1",vertex="1",value=label,style=style)
        sub(cell,"mxGeometry",x=str(x),y=str(y),width=str(w),height=str(h),**{"as":"geometry"})
        group = sub(svg,"g",id="n-"+key)
        sub(group,"rect",x=str(x),y=str(y),width=str(w),height=str(h),fill=FILL,stroke=EDGE,
            **{"stroke-width":"1.4"})
        for i,line in enumerate(lines):
            cy = y+h/2+(i-(len(lines)-1)/2)*font*1.25
            sub(group,"text",x=str(x+w/2),y=str(cy+font*.34),fill=INK,
                **{"font-family":"Arial, Microsoft YaHei, sans-serif","font-size":str(font),
                   "text-anchor":"middle"}).text = line
    for i,(src,side,dst,entry,bends) in enumerate(edges):
        start,(sx,sy) = _anchor(nodes[src],side)
        end,(tx,ty) = _anchor(nodes[dst],entry)
        points = [start,*bends,end]
        _check_path(points,nodes,width,height)
        style = (f"edgeStyle=none;noEdgeStyle=1;rounded=0;strokeColor={EDGE};strokeWidth=1.4;"
                 f"endArrow=block;endFill=1;exitX={sx};exitY={sy};entryX={tx};entryY={ty};"
                 "exitPerimeter=0;entryPerimeter=0;")
        edge = sub(root,"mxCell",id=f"e-{i}",edge="1",parent="1",style=style,
                   source="n-"+src,target="n-"+dst)
        geo = sub(edge,"mxGeometry",relative="1",**{"as":"geometry"})
        if bends:
            arr = sub(geo,"Array",**{"as":"points"})
            for x,y in bends:
                sub(arr,"mxPoint",x=str(x),y=str(y))
        sub(svg,"polyline",points=" ".join(f"{x},{y}" for x,y in points),
            fill="none",stroke=EDGE,**{"stroke-width":"1.4","marker-end":"url(#tip)"})
    base = Path(stem)
    base.parent.mkdir(parents=True,exist_ok=True)
    for tree,ext in ((doc,".drawio"),(svg,".svg")):
        ET.ElementTree(tree).write(str(base)+ext,encoding="utf-8",xml_declaration=True)

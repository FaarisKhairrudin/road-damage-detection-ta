"""Draw the local nano YOLO-RD YAML in a paper-style block diagram.

No model execution is needed. Names, connections, feature sizes, channels and
depth-scaled repeats come from the local YAML/parser contract. The manually
laid-out orthogonal routes must cover exactly the YAML graph, and are checked
for intersections with unrelated module boxes before any file is written.

Run from the repository root with Python 3.12. Requires PyYAML, reportlab and
pdftoppm (Poppler). Existing paper figures and manuscript sources are untouched.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess

import yaml
from reportlab.graphics import renderPDF, renderSVG
from reportlab.graphics.shapes import Circle, Drawing, Path as DrawPath, Polygon, Rect, String
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


ROOT = Path(__file__).resolve().parents[2]
YAML_PATH = ROOT / "code/models/yolo-rd.yaml"
OUTPUT = ROOT / "latex/buku-ta-template/gambar/arsitektur_yolo_rd_yaml"
GRAPH_PATH = ROOT / "docs/figures/architectures/yolo_rd_graph.json"
PAGE_W, PAGE_H = 1200, 1390
BOX_W, BOX_H = 124, 46
FONT_DIR = Path("/usr/share/fonts/liberation-serif-fonts")
INK = "#252525"
COLORS = {
    "Conv": "#99ce4b",
    "C2f": "#94ccd9",
    "SOM": "#47add0",
    "ARM": "#08ae64",
    "SPPF": "#b1a0bf",
    "nn.Upsample": "#f5ec20",
    "Concat": "#f5a15b",
    "WTHead": "#ffc400",
}


def graph_from_yaml() -> dict:
    data = yaml.safe_load(YAML_PATH.read_text())
    depth, width, cap = data["scales"]["n"]
    nodes, edges = [], []
    for i, (source, count, module, args) in enumerate(data["backbone"] + data["head"]):
        refs = source if isinstance(source, list) else [source]
        sources = [i + ref if ref < 0 else ref for ref in refs]
        if any(ref >= i or ref < -1 for ref in sources):
            raise ValueError(f"Invalid source at layer {i}: {sources}")
        edges.extend((ref, i) for ref in sources if ref >= 0)
        inputs = [nodes[ref]["shape"] if ref >= 0 else [640, 640, 3] for ref in sources]
        h, w, channels = inputs[0]
        repeats = max(round(count * depth), 1) if count > 1 else count
        if module in {"Conv", "C2f", "SOM", "ARM", "SPPF"}:
            channels = math.ceil(min(args[0], cap) * width / 8) * 8
            if module == "Conv":
                stride = args[2] if len(args) > 2 else 1
                h, w = h // stride, w // stride
        elif module == "nn.Upsample":
            h, w = h * args[1], w * args[1]
        elif module == "Concat":
            if len({tuple(shape[:2]) for shape in inputs}) != 1:
                raise ValueError(f"Mismatched Concat spatial dimensions at {i}")
            channels = sum(shape[2] for shape in inputs)
        elif module != "WTHead":
            raise ValueError(f"Unsupported diagram module: {module}")
        nodes.append({
            "id": i, "module": module, "yaml_from": source,
            "sources": sources, "yaml_repeats": count,
            "nano_repeats": repeats, "yaml_args": args,
            "shape": None if module == "WTHead" else [h, w, channels],
            "input_shapes": inputs,
        })
    return {
        "source": str(YAML_PATH.relative_to(ROOT)),
        "source_sha256": hashlib.sha256(YAML_PATH.read_bytes()).hexdigest(),
        "implementation": "Local reconstruction; not the authors' official implementation",
        "scale": "n", "depth": depth, "width": width, "max_channels": cap,
        "input_shape": [640, 640, 3], "nc": data["nc"],
        "repeat_rule": "max(round(yaml_repeats * depth), 1) when yaml_repeats > 1",
        "fusion": "Upsample -> Concat -> Conv 1x1 (local implementation)",
        "nodes": nodes, "edges": edges,
    }


def layout():
    positions = {i: (100, 1150 - 80 * i) for i in range(12)}
    positions.update({12: (300, 950), 13: (300, 710), 14: (300, 390)})
    positions.update({i: (470, 470 + 80 * (i - 15)) for i in range(15, 21)})
    positions.update({i: (690, 470 + 80 * (i - 21)) for i in range(21, 27)})
    positions.update({i: (900, 790 - 80 * (i - 27)) for i in range(27, 33)})
    return positions


class Diagram:
    def __init__(self, graph):
        self.graph = graph
        self.drawing = Drawing(PAGE_W, PAGE_H)
        self.drawing.add(Rect(0, 0, PAGE_W, PAGE_H, fillColor=HexColor("#ffffff"), strokeColor=None))
        self.positions = layout()
        self.routes = {}

    def text(self, x, y, text, size=17, bold=False, color=INK, anchor="middle"):
        font = "PaperBold" if bold else "Paper"
        self.drawing.add(String(x, y, text, fontName=font, fontSize=size,
                                textAnchor=anchor, fillColor=HexColor(color)))

    def rectangle(self, x, y, w, h, fill, stroke="#707070", radius=6, line_width=1):
        self.drawing.add(Rect(x, y, w, h, rx=radius, ry=radius,
                              fillColor=HexColor(fill) if fill else None,
                              strokeColor=HexColor(stroke), strokeWidth=line_width))

    def frame(self, x, y, w, h, title):
        self.drawing.add(Rect(x, y, w, h, rx=11, ry=11, fillColor=None,
                              strokeColor=HexColor("#d85b58"), strokeWidth=1.4,
                              strokeDashArray=[2, 3]))
        self.text(x + w / 2, y + h - 29, title, 20, True)

    def port(self, i, side):
        x, y = self.positions[i]
        return {
            "top": (x, y + BOX_H / 2),
            "bottom": (x, y - (46 if i < 12 else BOX_H / 2)),
            "left": (x - BOX_W / 2, y),
            "right": (x + BOX_W / 2, y),
        }[side]

    def arrow(self, points, *, casing=False, head=True):
        if casing:
            path = DrawPath(strokeColor=HexColor("#ffffff"), strokeWidth=5.6, fillColor=None)
            path.moveTo(*points[0])
            for point in points[1:]:
                path.lineTo(*point)
            self.drawing.add(path)
        path = DrawPath(strokeColor=HexColor(INK), strokeWidth=1.55, fillColor=None)
        path.moveTo(*points[0])
        for point in points[1:]:
            path.lineTo(*point)
        self.drawing.add(path)
        if head:
            x, y = points[-1]
            px, py = points[-2]
            angle = math.atan2(y - py, x - px)
            self.drawing.add(Polygon([
                x, y,
                x - 7.5 * math.cos(angle - .39), y - 7.5 * math.sin(angle - .39),
                x - 7.5 * math.cos(angle + .39), y - 7.5 * math.sin(angle + .39),
            ], fillColor=HexColor(INK), strokeColor=None))

    def route(self, a, b, a_side, b_side, via=()):
        self.routes[a, b] = [self.port(a, a_side), *via, self.port(b, b_side)]

    def connect(self):
        # Backbone: every node is displayed separately, with nano repeats on C2f/SOM.
        for i in range(11):
            self.route(i, i + 1, "bottom", "top")
        # Three backbone taps into the ARM modules.
        for source, target, lane in [(4, 12, 207), (7, 13, 218), (11, 14, 229)]:
            self.route(source, target, "right", "left",
                       [(lane, self.positions[source][1]), (lane, self.positions[target][1])])
        # Local top-down fusion (14 -> 15 ... 20).
        self.route(14, 15, "right", "bottom", [(470, 390)])
        for source in range(15, 20):
            self.route(source, source + 1, "top", "bottom")
        self.route(13, 16, "right", "left", [(385, 710), (385, 550)])
        self.route(12, 19, "right", "left", [(385, 950), (385, 790)])
        # A distinct upsample of ARM's coarse feature begins the PAN top-down path.
        self.route(14, 21, "right", "bottom", [(376, 390), (376, 320), (690, 320)])
        for source in range(21, 26):
            self.route(source, source + 1, "top", "bottom")
        self.route(17, 22, "right", "left", [(580, 630), (580, 550)])
        self.route(20, 25, "right", "left", [(580, 870), (580, 790)])
        # PAN bottom-up path and its skip connections.
        self.route(26, 27, "right", "top", [(900, 870)])
        for source in range(27, 32):
            self.route(source, source + 1, "bottom", "top")
        self.route(23, 28, "right", "left", [(795, 630), (795, 710)])
        self.route(14, 31, "right", "left", [(376, 390), (376, 250), (806, 250), (806, 470)])
        # Three graphical branches of the single WTHead YAML layer (33).
        for source, y in [(26, 870), (29, 630), (32, 390)]:
            points = [self.port(source, "right"), (1036, y)]
            self.routes[source, 33] = points

    def validate(self):
        expected = set(map(tuple, self.graph["edges"]))
        if set(self.routes) != expected:
            raise ValueError(f"Routes differ from YAML: missing {expected - self.routes.keys()}, "
                             f"extra {self.routes.keys() - expected}")
        for (a, b), points in self.routes.items():
            for p, q in zip(points, points[1:]):
                if p[0] != q[0] and p[1] != q[1]:
                    raise ValueError(f"Non-orthogonal segment: {a}->{b}: {p}, {q}")
                for node, (x, y) in self.positions.items():
                    if node in (a, b):
                        continue
                    # Backbone sizes sit outside the boxes; the neck shows names only.
                    left, right = x - BOX_W / 2 - 2, x + BOX_W / 2 + 2
                    bottom, top = y - (43 if node < 12 else BOX_H / 2 + 2), y + BOX_H / 2 + 2
                    if p[0] == q[0]:
                        hit = left < p[0] < right and max(min(p[1], q[1]), bottom) < min(max(p[1], q[1]), top)
                    else:
                        hit = bottom < p[1] < top and max(min(p[0], q[0]), left) < min(max(p[0], q[0]), right)
                    if hit:
                        raise ValueError(f"Edge {a}->{b} intersects layer {node}")

    def module(self, node):
        i, name = node["id"], node["module"]
        x, y = self.positions[i]
        self.rectangle(x - BOX_W / 2, y - BOX_H / 2, BOX_W, BOX_H, COLORS[name])
        title = name
        if node["nano_repeats"] > 1:
            title += f" x{node['nano_repeats']}"
        if name == "Conv":
            args = node["yaml_args"]
            kernel, stride = (args[1] if len(args) > 1 else 1), (args[2] if len(args) > 2 else 1)
            self.text(x, y + 3, title, 18, True)
            self.text(x, y - 14, f"{kernel} x {kernel}, s={stride}", 13.5)
        else:
            self.text(x, y - 5, title, 17 if name == "nn.Upsample" else 18, True)
        self.text(x - BOX_W / 2 + 3, y + BOX_H / 2 + 5, f"[{i}]", 11.5, color="#595959", anchor="start")
        if i < 12:
            self.text(x, y - 38, " x ".join(map(str, node["shape"])), 14)

    def draw(self):
        self.connect()
        self.validate()
        self.text(600, 1360, "YOLO-RD (nano)", 26, True)
        self.frame(20, 210, 160, 1000, "Backbone")
        self.frame(205, 230, 795, 880, "Neck")
        self.frame(1025, 230, 160, 880, "Head")
        self.frame(20, 1230, 160, 95, "Input")
        for x, y, color in [(66, 1261, "#ff0000"), (79, 1252, "#00ad54"), (92, 1243, "#057eb6")]:
            self.rectangle(x - 21, y - 10, 42, 32, color, radius=0)
        self.text(100, 1220, "640 x 640 x 3", 14)
        self.arrow([(100, 1215), (28, 1215), (28, 1150), (38, 1150)])
        self.frame(205, 1230, 980, 95, "Conv module")
        for x, label, fill, w in [
            (315, "Conv", COLORS["Conv"], 120), (620, "Conv2d", "#ffe39a", 140),
            (825, "BN", "#cd918b", 120), (1030, "SiLU", "#813eac", 120),
        ]:
            self.rectangle(x - w / 2, 1246, w, 40, fill)
            self.text(x, 1259, label, 19, True, color="#ffffff" if label == "SiLU" else INK)
        self.text(455, 1258, "=", 30, True)
        self.arrow([(690, 1266), (765, 1266)])
        self.arrow([(885, 1266), (970, 1266)])
        self.text(300, 1035, "Attention", 16, True)
        self.text(470, 1035, "Top-down fusion", 16, True)
        self.text(795, 1035, "PAN", 16, True)
        # Draw longer skips first. White casings distinguish crossings from junctions.
        for key in sorted(self.routes, key=lambda k: len(self.routes[k]), reverse=True):
            self.arrow(self.routes[key], casing=True)
        # Mark actual shared feature branches explicitly, after the crossing casings.
        for x, y in [(376, 390), (376, 320), (900, 870)]:
            self.drawing.add(Circle(x, y, 3, fillColor=HexColor(INK), strokeColor=None))
        for node in self.graph["nodes"][:-1]:
            self.module(node)
        for k, source in enumerate([26, 29, 32]):
            x, y = 1100, self.positions[source][1]
            self.rectangle(1036, y - BOX_H / 2, 128, BOX_H, COLORS["WTHead"])
            self.text(x, y - 5, "WTHead", 18, True)
            self.text(x, y - 38, f"P{k+3} / stride {8 * 2**k}", 14)
        self.text(1105, 1010, "[33]", 12, color="#595959")
        self.text(1105, 985, "One head,", 15)
        self.text(1105, 965, "three scales", 15)
        self.text(600, 170, "Backbone sizes: H x W x C.  [i]: YAML layer.  xN: repeats at nano scale.", 16)
        self.text(600, 125, "Local YOLO-RD implementation (depth 0.33; width 0.25).", 16)
        self.text(600, 100, "SOM repeats: YAML 8 / 5 -> nano 3 / 2. Three WTHead boxes represent layer [33].", 15)
        return self.drawing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="Output stem (no suffix)")
    parser.add_argument("--graph-output", type=Path, default=GRAPH_PATH)
    parser.add_argument("--dpi", type=int, default=180)
    args = parser.parse_args()
    selection_path = ROOT / "docs/figures/architectures/yolo_rd_assets.json"
    if selection_path.exists():
        selection = json.loads(selection_path.read_text())
        selected_png = ROOT / selection["active_png"]
        if (selection.get("selection") == "user_provided_png"
                and args.output.with_suffix(".png").resolve() == selected_png.resolve()):
            parser.error("The active PNG was selected/edited by the user. "
                         "Choose another --output stem to preserve it and the existing vectors.")
    for font, file in [("Paper", "LiberationSerif-Regular.ttf"), ("PaperBold", "LiberationSerif-Bold.ttf")]:
        pdfmetrics.registerFont(TTFont(font, str(FONT_DIR / file)))
    graph = graph_from_yaml()
    diagram = Diagram(graph)
    drawing = diagram.draw()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.graph_output.parent.mkdir(parents=True, exist_ok=True)
    renderPDF.drawToFile(drawing, str(args.output.with_suffix(".pdf")),
                         title="YOLO-RD nano - local YAML architecture")
    renderSVG.drawToFile(drawing, str(args.output.with_suffix(".svg")))
    # ReportLab uses the PDF registration aliases in SVG CSS. Replace those
    # aliases with real font families so SVG editors preserve serif/bold text.
    svg_path = args.output.with_suffix(".svg")
    svg = svg_path.read_text()
    svg = svg.replace("font-family: PaperBold;", "font-family: 'Liberation Serif', 'Times New Roman', serif; font-weight: bold;")
    svg = svg.replace("font-family: Paper;", "font-family: 'Liberation Serif', 'Times New Roman', serif;")
    svg = svg.replace("<title>...</title>", "<title>YOLO-RD nano - local YAML architecture</title>")
    svg = svg.replace("<desc>...</desc>", "<desc>34 YAML layers and 41 connections; local nano implementation with SOM, ARM and WTHead.</desc>")
    svg_path.write_text(svg)
    subprocess.run(["pdftoppm", "-png", "-singlefile", "-r", str(args.dpi),
                    str(args.output.with_suffix(".pdf")), str(args.output)], check=True)
    graph["producer"] = str(Path(__file__).relative_to(ROOT))
    graph["diagram_routes"] = [{"from": a, "to": b, "points": points}
                                for (a, b), points in sorted(diagram.routes.items())]
    args.graph_output.write_text(json.dumps(graph, indent=2) + "\n")
    print(f"Validated {len(graph['nodes'])} YAML layers and {len(graph['edges'])} connections.")
    for suffix in [".png", ".pdf", ".svg"]:
        print(args.output.with_suffix(suffix))
    print(args.graph_output)


if __name__ == "__main__":
    main()

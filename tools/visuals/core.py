"""Primitivas SVG para as demonstrações do portfólio (somente dados fictícios)."""
from html import escape

W, H = 1200, 720
SANS = "Segoe UI, Inter, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
C = {
    "ink": "#102725", "teal": "#123b3b", "teal2": "#1f5b58", "paper": "#f7f5f0", "mist": "#e8efec",
    "bg": "#dfeae6", "line": "#c9d5d0", "magenta": "#b33670", "muted": "#566966", "white": "#ffffff",
    "gold": "#c9973a", "sage": "#8fb9b1", "rose": "#e9bcd0", "soft": "#f1f5f3", "amber": "#f4e2b8",
}


def est_width(text, size, bold=False, upper=False, spacing=0.0):
    k = 0.6 if bold else 0.55
    if upper:
        k += 0.08
    return len(text) * size * k + max(len(text) - 1, 0) * spacing


class Svg:
    def __init__(self, title, desc):
        self.parts = []
        self.title, self.desc = title, desc

    def add(self, s):
        self.parts.append(s)

    def rect(self, x, y, w, h, fill="none", rx=0, stroke=None, sw=1, opacity=None):
        extra = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{extra}{op}/>')

    def circle(self, cx, cy, r, fill="none", stroke=None, sw=1):
        extra = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{extra}/>')

    def line(self, x1, y1, x2, y2, stroke=None, sw=2, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#arrow)"' if arrow else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke or C["line"]}" '
                 f'stroke-width="{sw}" stroke-linecap="round"{d}{m}/>')

    def path(self, d, fill="none", stroke=None, sw=2, opacity=None):
        extra = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        self.add(f'<path d="{d}" fill="{fill}"{extra}{op}/>')

    def text(self, x, y, s, size=16, color=None, bold=False, serif=False, anchor="start", upper=False,
             spacing=0.0, max_w=None, italic=False, weight=None):
        s = s.upper() if upper else s
        if max_w:
            while size > 9 and est_width(s, size, bold, upper, spacing) > max_w:
                size -= 0.5
        fam = SERIF if serif else SANS
        w = weight or (700 if bold else 400)
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        it = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size:g}" font-weight="{w}" '
                 f'fill="{color or C["ink"]}" text-anchor="{anchor}"{ls}{it}>{escape(s)}</text>')
        return est_width(s, size, bold, upper, spacing)

    def wrap(self, x, y, s, size, max_w, max_lines=3, lh=None, **kw):
        words, line, lines = s.split(), "", []
        for w in words:
            if line and est_width(line + " " + w, size, kw.get("bold", False)) > max_w:
                lines.append(line)
                line = w
            else:
                line = (line + " " + w).strip()
        lines.append(line)
        for i, ln in enumerate(lines[:max_lines]):
            self.text(x, y + i * (lh or size * 1.3), ln, size, max_w=max_w, **kw)
        return len(lines[:max_lines])

    def render(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
                f'role="img" aria-labelledby="t d"><title id="t">{escape(self.title)}</title>'
                f'<desc id="d">{escape(self.desc)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" '
                f'refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" '
                f'fill="{C["teal2"]}"/></marker></defs>')
        return head + "".join(self.parts) + "</svg>\n"


# ---------- componentes ----------

def frame(svg, app, view, badge, sub=None):
    svg.rect(0, 0, W, H, C["bg"])
    svg.rect(40, 30, 1120, 660, C["white"], rx=24, stroke=C["line"])
    svg.path("M40 54a24 24 0 0 1 24-24h1072a24 24 0 0 1 24 24v48H40z", fill=C["teal"])
    svg.circle(82, 66, 13, C["magenta"])
    svg.circle(82, 66, 5, C["white"])
    svg.text(108, 73, app, 18, C["white"], bold=True, upper=True, spacing=1.6, max_w=560)
    bw = est_width(badge, 13, True, True, 1.2) + 32
    svg.rect(1124 - bw, 50, bw, 32, "#2a5654", rx=16)
    svg.text(1124 - bw / 2, 71, badge, 13, "#e3efeb", bold=True, anchor="middle", upper=True, spacing=1.2)
    svg.text(80, 152, view, 34, C["ink"], serif=True, max_w=700 if sub else 1040)
    if sub:
        svg.text(1120, 150, sub, 15, C["muted"], anchor="end", max_w=330)


def card(svg, x, y, w, h, fill=None, stroke=True, rx=16):
    svg.rect(x, y, w, h, fill or C["paper"], rx=rx, stroke=C["line"] if stroke else None)


def kpi(svg, x, y, w, h, label, value, color=None, note=None):
    card(svg, x, y, w, h)
    lab = label.upper()
    if est_width(lab, 14, True, True, 0.8) > w - 44:
        svg.wrap(x + 22, y + 28, lab, 12.5, w - 40, 2, 15, color=C["muted"], bold=True, spacing=0.4)
    else:
        svg.text(x + 22, y + 34, lab, 14, C["muted"], bold=True, spacing=0.8)
    svg.text(x + 22, y + 34 + (h - 34) * 0.62, value, 40, color or C["ink"], bold=True, max_w=w - 44)
    if note:
        svg.text(x + 22, y + h - 18, note, 14, C["muted"], max_w=w - 44)


def pill(svg, x, y, s, fill, color, size=14, anchor="start", bold=True):
    w = est_width(s, size, bold) + 26
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    svg.rect(x0, y - size - 6, w, size + 14, fill, rx=(size + 14) / 2)
    svg.text(x0 + w / 2, y + 1, s, size, color, bold=bold, anchor="middle")
    return w


def hbars(svg, x, y, label_w, bar_w, items, maxv, row=46, size=15, value_fmt=str):
    for i, (label, val, color) in enumerate(items):
        yy = y + i * row
        svg.text(x, yy + 6, label, size, C["ink"], max_w=label_w - 14)
        svg.rect(x + label_w, yy - 9, bar_w, 18, C["mist"], rx=9)
        svg.rect(x + label_w, yy - 9, max(bar_w * val / maxv, 18), 18, color, rx=9)
        svg.text(x + label_w + bar_w + 14, yy + 6, value_fmt(val), size, C["ink"], bold=True)


def donut(svg, cx, cy, r, segments, center, sub=None, width=34, center_color=None, sub_color=None):
    total = sum(v for v, _ in segments)
    circ = 2 * 3.14159265 * r
    off = 0.0
    svg.circle(cx, cy, r, stroke=C["mist"], sw=width)
    for v, col in segments:
        seg = circ * v / total
        svg.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{width}" '
                f'stroke-dasharray="{seg - 3:.2f} {circ - seg + 3:.2f}" stroke-dashoffset="{-off:.2f}" '
                f'transform="rotate(-90 {cx} {cy})"/>')
        off += seg
    svg.text(cx, cy + (8 if not sub else 2), center, 38, center_color or C["ink"], bold=True, anchor="middle")
    if sub:
        svg.text(cx, cy + 28, sub, 14, sub_color or C["muted"], anchor="middle", max_w=r * 1.5)


def legend(svg, x, y, items, size=14, gap=26):
    xx = x
    for label, col in items:
        svg.rect(xx, y - 11, 14, 14, col, rx=4)
        w = svg.text(xx + 22, y + 1, label, size, C["muted"])
        xx += 22 + w + gap


def node(svg, x, y, w, h, title, sub=None, fill=None, title_color=None, sub_color=None, stroke=None, size=18):
    svg.rect(x, y, w, h, fill or C["paper"], rx=14, stroke=stroke or C["line"])
    if not sub and est_width(title, size, True) > w - 24 and " " in title:
        lh = size * 1.2
        svg.wrap(x + w / 2, y + h / 2 - lh / 2 + size * 0.35, title, size, w - 24, 2, lh,
                 color=title_color or C["ink"], bold=True, anchor="middle")
        return
    ty = y + h / 2 + (6 if not sub else -4)
    svg.text(x + w / 2, ty, title, size, title_color or C["ink"], bold=True, anchor="middle", max_w=w - 24)
    if sub:
        svg.text(x + w / 2, ty + 24, sub, 14, sub_color or C["muted"], anchor="middle", max_w=w - 24)


def arrow(svg, x1, y1, x2, y2, color=None, dash=None):
    svg.line(x1, y1, x2, y2, color or C["teal2"], 2.5, dash=dash, arrow=True)


def check(svg, cx, cy, ok=True, r=13):
    if ok:
        svg.circle(cx, cy, r, C["teal2"])
        svg.path(f"M{cx - 6} {cy}l4 4 8-8", stroke=C["white"], sw=3)
    else:
        svg.circle(cx, cy, r, C["mist"], stroke=C["line"])
        svg.line(cx - 5, cy, cx + 5, cy, C["muted"], 3)


def status_dot(svg, cx, cy, color):
    svg.circle(cx, cy, 7, color)


def fmt(n, lang, dec=0):
    s = f"{n:,.{dec}f}"
    if lang in ("pt", "es"):
        s = s.replace(",", "\u0001").replace(".", ",").replace("\u0001", ".")
    return s

from PIL import ImageFont
import cairosvg, html, os

def _find_font(filename):
    """Find DejaVu Sans (regular or bold). Set DIAGRAM_FONT_DIR to override."""
    dirs = [os.environ.get("DIAGRAM_FONT_DIR", ""),
            "/usr/share/fonts/truetype/dejavu",           # Linux
            "/usr/share/fonts/dejavu",                    # Fedora and others
            "/Library/Fonts", os.path.expanduser("~/Library/Fonts"),  # macOS
            "C:/Windows/Fonts", os.path.expanduser("~/AppData/Local/Microsoft/Windows/Fonts")]  # Windows
    for d in dirs:
        if d and os.path.exists(os.path.join(d, filename)):
            return os.path.join(d, filename)
    raise FileNotFoundError(f"{filename} not found. Install the DejaVu Sans font or set DIAGRAM_FONT_DIR.")

FONT = _find_font("DejaVuSans.ttf")
BOLD = _find_font("DejaVuSans-Bold.ttf")
_fonts = {}
def font(size, bold=False):
    k = (size, bold)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(BOLD if bold else FONT, size)
    return _fonts[k]

def tw(text, size, bold=False):
    return font(size, bold).getlength(text)

def wrap(text, size, bold, maxw):
    out = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            t = (cur + " " + w).strip()
            if tw(t, size, bold) <= maxw:
                cur = t
            else:
                if not cur:
                    raise ValueError(f"word too wide: {w!r} for {maxw}")
                out.append(cur)
                cur = w
        out.append(cur)
    return out

STYLES = {
    "neutral": ("#F3F4F6", "#4B5563"),
    "you":     ("#FFF1CC", "#8A5A00"),
    "ai":      ("#DBEAFE", "#1D4E9E"),
    "sheet":   ("#DCF3E3", "#1B6B38"),
    "stop":    ("#FDE2E0", "#A32A22"),
    "assess":  ("#EBDDF6", "#6A3A8E"),
    "white":   ("#FFFFFF", "#4B5563"),
}
INK = "#111827"
FF = "DejaVu Sans, Verdana, Arial, sans-serif"

class Diagram:
    def __init__(self, name, w, h, title, desc):
        self.name, self.w, self.h = name, w, h
        self.title, self.desc = title, desc
        self.el = []

    def _t(self, x, y, s, size=14, bold=False, anchor="middle", fill=INK, italic=False):
        st = f' font-style="italic"' if italic else ""
        self.el.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FF}" font-size="{size}" '
                       f'font-weight="{"bold" if bold else "normal"}"{st} text-anchor="{anchor}" fill="{fill}">{html.escape(s)}</text>')

    def text(self, x, y, s, size=14, bold=False, anchor="middle", fill=INK, italic=False, maxw=None):
        lines = wrap(s, size, bold, maxw) if maxw else s.split("\n")
        for i, l in enumerate(lines):
            self._t(x, y + i * size * 1.35, l, size, bold, anchor, fill, italic)
        return len(lines)

    def box(self, x, y, w, h, head, body="", kind="neutral", hs=15, bs=13, dashed=False, sw=2, pad=10, valign="center"):
        fill, stroke = STYLES[kind]
        d = ' stroke-dasharray="7 4"' if dashed else ""
        self.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
        hl = wrap(head, hs, True, w - 2 * pad) if head else []
        bl = wrap(body, bs, False, w - 2 * pad) if body else []
        hh, bh = hs * 1.3, bs * 1.3
        gap = 5 if (hl and bl) else 0
        total = len(hl) * hh + gap + len(bl) * bh
        if total > h - 10:
            raise ValueError(f"[{self.name}] text overflows box '{head}': need {total:.0f} have {h-10}")
        cy = y + (h - total) / 2 if valign == "center" else y + 8
        for l in hl:
            cy += hh
            self._t(x + w / 2, cy - hs * 0.28, l, hs, True)
        cy += gap
        for l in bl:
            cy += bh
            self._t(x + w / 2, cy - bs * 0.28, l, bs, False)

    def band(self, x, y, w, h, label=None, fill="#FAFAFA", stroke="#9CA3AF"):
        self.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="1.5" stroke-dasharray="3 3"/>')
        if label:
            self._t(x + 14, y + 22, label, 14, True, "start", "#374151")

    def arrow(self, pts, label=None, dashed=False, lx=None, ly=None, color="#374151", lanchor="middle"):
        p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        d = ' stroke-dasharray="6 4"' if dashed else ""
        self.el.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.2"{d} marker-end="url(#ah)"/>')
        if label:
            if lx is None:
                lx = (pts[0][0] + pts[1][0]) / 2
                ly = (pts[0][1] + pts[1][1]) / 2 - 6
            base = (f'<text x="{lx}" y="{ly}" font-family="{FF}" font-size="12" text-anchor="{lanchor}" font-style="italic" ')
            self.el.append(base + f'fill="#FFFFFF" stroke="#FFFFFF" stroke-width="5">{html.escape(label)}</text>')
            self.el.append(base + f'fill="{INK}">{html.escape(label)}</text>')

    def legend(self, x, y, items):
        cx = x
        for kind, label in items:
            fill, stroke = STYLES[kind]
            self.el.append(f'<rect x="{cx}" y="{y}" width="20" height="14" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
            self._t(cx + 27, y + 12, label, 12, False, "start")
            cx += 27 + tw(label, 12) + 26

    def raw(self, s):
        self.el.append(s)

    def svg(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'role="img" aria-labelledby="t-{self.name} d-{self.name}">'
                f'<title id="t-{self.name}">{html.escape(self.title)}</title>'
                f'<desc id="d-{self.name}">{html.escape(self.desc)}</desc>'
                '<defs><marker id="ah" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
                '<path d="M0,0 L10,4 L0,8 z" fill="#374151"/></marker></defs>'
                f'<rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>')
        return head + "".join(self.el) + "</svg>"

    def save(self, outdir):
        os.makedirs(outdir, exist_ok=True)
        s = self.svg()
        open(f"{outdir}/{self.name}.svg", "w", encoding="utf-8").write(s)
        cairosvg.svg2png(bytestring=s.encode("utf-8"), write_to=f"{outdir}/{self.name}.png", scale=2)

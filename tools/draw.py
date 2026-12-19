"""Regenerate the figures with Python 3.10+ and no third party packages."""
from html import escape
from math import exp, sqrt
from pathlib import Path

DEST = Path(__file__).resolve().parents[1] / "diagrams"
INK, MUTED, AXIS, GRID = "#142947", "#465d72", "#788fa1", "#dee7ed"
TEAL, SEA, BLUE, SKY = "#086b64", "#c9eee7", "#3644a5", "#dce1ff"
ORANGE, GOLD = "#a34410", "#fde6ca"
PAPER = "#fbfcfe"


class Figure:
    def __init__(self, w, h, title, desc):
        self.lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="desc">{escape(desc)}</desc>',
            f'<rect width="{w}" height="{h}" fill="{PAPER}" rx="14"/>',
            '<g font-family="DejaVu Sans, Arial, sans-serif">',
        ]

    def write(self, name):
        (DEST / (name + ".svg")).write_text(
            "\n".join(self.lines + ["</g>", "</svg>", ""]), encoding="utf8")

    def text(self, x, y, s, size=17, color=INK, weight=400, align="start"):
        self.lines.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{align}" '
                          f'font-size="{size}" font-weight="{weight}" '
                          f'fill="{color}">{escape(s)}</text>')

    def center(self, x, y, s, *args):
        self.text(x, y, s, *args, align="middle")

    def rect(self, x, y, w, h, fill, radius=0):
        self.lines.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
                          f'fill="{fill}" rx="{radius:g}"/>')

    def path(self, d, color="none", width=2, fill="none", dash=""):
        pattern = f' stroke-dasharray="{dash}"' if dash else ""
        self.lines.append(f'<path d="{d}" fill="{fill}" stroke="{color}" '
                          f'stroke-width="{width}" stroke-linejoin="round"{pattern}/>')

    def line(self, x, y, u, v, color=AXIS, width=1, dash=""):
        self.path(f"M{x:g} {y:g} L{u:g} {v:g}", color, width, dash=dash)

    def dot(self, x, y, color, r=5, inner=None):
        self.lines.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{inner or color}" '
                          f'stroke="{color if inner else PAPER}" stroke-width="2"/>')

    def arrow(self, x, y, u, v, color=MUTED, width=2, size=9):
        a, b = u - x, v - y
        s = size / (a*a+b*b)**0.5
        a, b = a*s, b*s
        self.line(x, y, u-a/2, v-b/2, color, width)
        self.path(f"M{u:g} {v:g} l{-a+b/2:g} {-b-a/2:g} l{-b:g} {a:g} Z", fill=color)


def two_columns():
    f = Figure(1000, 430, "The active image at two grades",
               "A parabola and two rays bound the upset. Its image has dimension two "
               "below y = 1/4 and dimension one at and above the cutoff. "
               "Moving from p to q removes the second row.")
    f.text(32, 37, "Dimension over the rationals", 21, INK, 700)
    f.line(518, 27, 518, 404, GRID, 2)
    # x = 355 + 245u, y = 328 - 245v. A quadratic Bézier is the exact arc.
    f.path("M110 53 H490 V328 H355 Q232.5 328 110 83 Z", fill=SEA)
    f.path("M232.5 266.75 H490 V328 H355 Q293.75 328 232.5 266.75 Z", fill=SKY)
    for x, label in [(110, "−1"), (232.5, "−½"), (355, "0"), (477.5, "½")]:
        f.line(x, 53, x, 358, AXIS if x == 355 else GRID)
        f.center(x, 379, label, 16, MUTED)
    for y, label in [(83, "1"), (205.5, "½"), (266.75, "¼"), (328, "0")]:
        f.line(64, y, 490, y, AXIS if y == 328 else GRID)
        f.text(50, y+5, label, 16, MUTED, 400, "end")
    f.text(489, 351, "x", 17, INK, 700)
    f.text(335, 70, "y", 17, INK, 700)
    f.path("M110 53 V83 Q232.5 328 355 328 H490", TEAL, 3)
    f.line(65, 266.75, 490, 266.75, BLUE, 2, "7 5")
    f.center(245, 142, "dim 1", 20, TEAL, 700)
    f.center(422, 305, "dim 2", 18, BLUE, 700)
    f.center(126, 292, "dim 0", 18, MUTED, 700)
    f.text(85, 185, "y = x²", 16, TEAL, 700)
    f.arrow(299, 309, 348, 272, INK, 2.4)
    f.dot(293.75, 312.6875, INK, 6)
    f.dot(355, 266.75, INK, 6)
    f.text(263, 321, "p", 19, INK, 700)
    f.text(366, 258, "q", 19, INK, 700)
    f.center(273, 410, "The early row disappears at y = 1/4.", 16, MUTED)
    f.text(553, 37, "What the map keeps", 21, INK, 700)
    f.text(553, 82, "p = (−1/4, 1/16)", 19, BLUE, 700)
    f.text(553, 111, "Both rows are active.", 17, MUTED)
    for y, color, name, b in [(146, SEA, "everywhere", "1"),
                              (186, SKY, "early", "−1"), (323, SEA, "everywhere", "1")]:
        f.rect(554, y-23, 403, 36, color, 6)
        f.text(571, y+1, name, 17, INK)
        f.center(798, y+2, "1", 21, INK, 700)
        f.center(896, y+2, b, 21, INK, 700)
    f.arrow(574, 211, 574, 251, INK)
    f.text(597, 237, "Project onto the first row.", 17, INK, 700)
    f.text(553, 285, "q = (0, 1/4)", 19, TEAL, 700)
    f.text(553, 373, "Both columns now give the same vector.", 17, MUTED)
    f.text(553, 403, "The structure map has rank 1.", 17, INK, 700)
    f.write("two-columns")


def regions():
    f = Figure(1020, 398, "Three ways to specify support",
               "The left support uses a union of quadrants, the middle a pair of "
               "linear inequalities and the right a positive hyperbola and a line.")
    for x in (340, 680):
        f.line(x, 22, x, 338, GRID, 2)
    for x, title, subtitle in [(170, "Staircase", "Two minimal grades"),
                               (510, "Diagonal strip", "A whole line of births"),
                               (850, "Hyperbola", "A curved boundary")]:
        f.center(x, 40, title, 21, INK, 700)
        f.center(x, 323, subtitle, 16, MUTED)
    # 58 px per unit. Origin (91,259).
    f.path("M91 201 V85 H265 V259 H149 V201 Z", fill=SEA)
    for i in range(4):
        x, y = 91+58*i, 259-58*i
        f.line(x, 64, x, 276, GRID)
        f.line(66, y, 292, y, GRID)
        f.center(x, 292, str(i), 14, MUTED)
        if i:
            f.text(58, y+5, str(i), 14, MUTED, 400, "end")
    f.line(66, 259, 292, 259)
    f.line(91, 64, 91, 276)
    f.path("M91 85 V201 H149 V259 H265", TEAL, 3)
    f.path("M91 85 H265 V259", TEAL, 3, dash="6 5")
    f.dot(91, 201, TEAL)
    f.dot(149, 259, TEAL)
    # 48 px per unit. Origin (486,199), y=64..274, x=379..640.
    f.path("M379 92 V64 H447 L640 257 V274 H561 Z", fill=SKY)
    f.line(379, 199, 640, 199)
    f.line(486, 64, 486, 274)
    f.line(379, 92, 561, 274, BLUE, 3)
    f.line(447, 64, 640, 257, BLUE, 3, "6 5")
    f.text(465, 218, "0", 15, MUTED)
    f.text(589, 192, "2", 15, MUTED)
    f.text(457, 118, "2", 15, MUTED)
    f.text(622, 190, "x", 15, INK)
    f.text(494, 76, "y", 15, INK)
    # 49 px per unit. Intersections of xy=1 and x+y=4 are 2 ± sqrt(3).
    a, b = 2-sqrt(3), 2+sqrt(3)
    xs = [a*(b/a)**(i/160) for i in range(161)]
    curve = "M"+" L".join(f"{745+49*x:.3f} {265-49/x:.3f}" for x in xs)
    f.path(curve+" Z", fill=GOLD)
    f.line(727, 265, 960, 265)
    f.line(745, 59, 745, 277)
    for i in range(5):
        f.center(745+i*49, 290, str(i), 14, MUTED)
        if i:
            f.text(729, 270-49*i, str(i), 14, MUTED, 400, "end")
    f.path(curve+" Z", ORANGE, 3)
    f.dot(794, 216, ORANGE)
    f.text(808, 208, "xy = 1", 16, ORANGE, 700)
    f.line(291, 367, 332, 367, INK, 3)
    f.text(344, 373, "Included edge", 16)
    f.line(545, 367, 586, 367, INK, 3, "6 5")
    f.text(598, 373, "Excluded edge", 16)
    f.write("regions")

def replacement():
    f = Figure(960, 262, "The same dimension at every grade",
               "Both examples have dimension one. Only the upper class persists "
               "across t = 1. The lower bars meet at one open and one closed endpoint.")
    f.text(28, 39, "Module", 18, INK, 700)
    f.text(742, 39, "Rank from 0 to 1", 18, INK, 700)
    for x, s in [(365, "0"), (502, "1"), (639, "2")]:
        f.center(x, 39, s, 16, MUTED)
        f.line(x, 49, x, 231, AXIS, 1, "4 5")
    f.line(25, 127, 932, 127, GRID, 2)
    f.text(28, 91, "Persistent", 18, INK, 700)
    f.text(28, 189, "Replacement", 18, INK, 700)
    f.arrow(464, 85, 209, 85, TEAL, 6, 15)
    f.arrow(463, 85, 695, 85, TEAL, 6, 15)
    f.arrow(502, 164, 209, 164, BLUE, 6, 15)
    f.dot(502, 164, BLUE, 8, PAPER)
    f.arrow(502, 205, 695, 205, ORANGE, 6, 15)
    f.dot(502, 205, ORANGE, 9)
    f.center(824, 94, "1", 26, TEAL, 700)
    f.center(824, 192, "0", 26, ORANGE, 700)
    f.center(453, 247, "time t", 15, MUTED)
    f.write("replacement")


def merge():
    f = Figure(1010, 340, "A merge along the slice y = 1",
               "At x = 1, a and b are independent. At x = 2, a equals b. "
               "At x = 3, both are zero. The quotient and the image agree.")
    f.text(27, 41, "Along y = 1", 20, INK, 700)
    f.line(25, 65, 985, 65, GRID, 2)
    f.line(25, 163, 985, 163, GRID, 2)
    f.text(28, 104, "SCC2020", 19, TEAL, 700)
    f.text(28, 133, "Quotient", 16, MUTED)
    f.text(28, 209, "Fringe", 19, BLUE, 700)
    f.text(28, 238, "Image", 16, MUTED)
    f.text(28, 308, "Dimension", 17, INK, 700)
    for x, t, title, desc, col1, col2, dim in [
        (300, "1", "a and b", "independent", "a ↦ (1, 1)", "b ↦ (0, 1)", "2"),
        (588, "2", "a = b", "impose a + b = 0", "a ↦ (1)", "b ↦ (1)", "1"),
        (875, "3", "a = b = 0", "also impose a = 0", "a ↦ 0", "b ↦ 0", "0")]:
        f.center(x, 42, "x = "+t, 21, INK, 700)
        f.center(x, 104, title, 20, TEAL, 700)
        f.center(x, 134, desc, 16, MUTED)
        f.rect(x-102, 182, 204, 77, SKY, 9)
        f.center(x, 211, col1, 18, BLUE, 700)
        f.center(x, 241, col2, 18, BLUE, 700)
        f.center(x, 309, dim, 23, INK, 700)
    for x in (444, 732):
        f.arrow(x-33, 100, x+33, 100, TEAL, 2.5, 11)
        f.arrow(x-27, 220, x+27, 220, BLUE, 2.5, 11)
    f.write("merge")


def chords():
    f = Figure(1000, 438, "The cost of two chords",
               "Left, the upper orange boundary consists of two line segments. "
               "Right, a magnification near p shows the diagonal shift needed to "
               "reach the chord. Coordinates have equal scales within each panel.")
    f.line(493, 25, 493, 410, GRID, 2)
    f.text(29, 39, "Two chords of the parabola", 21, INK, 700)
    f.text(524, 39, "At the largest required shift", 21, INK, 700)
    # Scale 276, origin (370, 353).
    f.line(54, 353, 443, 353)
    f.line(370, 58, 370, 369)
    for x, y, label in [(94, 77, "−1"), (232, 284, "−½"), (370, 353, "0")]:
        f.line(x, y, x, 353, GRID, 1.5, "4 5")
        f.center(x, 378, label, 16, MUTED)
    f.path("M94 77 L232 284 L370 353 Q232 353 94 77", fill=GOLD)
    f.path("M94 77 Q232 353 370 353 H443", TEAL, 3)
    f.path("M94 77 L232 284 L370 353", ORANGE, 3)
    for x, y in [(94, 77), (232, 284), (370, 353)]:
        f.dot(x, y, INK)
    f.text(71, 83, "1", 16, MUTED)
    f.text(243, 235, "x + 2y = 0", 16, ORANGE, 700)
    f.text(178, 147, "3x + 2y + 1 = 0", 16, ORANGE, 700)
    f.line(286, 244, 302, 319, ORANGE, 1, "3 4")
    f.line(175, 151, 156, 170, ORANGE, 1, "3 4")
    f.text(92, 304, "y = x²", 17, TEAL, 700)
    f.dot(301, 335.75, BLUE, 6)
    f.text(278, 346, "p", 17, BLUE, 700)
    f.line(84, 408, 117, 408, TEAL, 3)
    f.text(125, 413, "Original", 16, MUTED)
    f.line(236, 408, 269, 408, ORANGE, 3)
    f.text(277, 413, "Approximation", 16, MUTED)
    # Magnification centered at p=(-1/4,1/16), 2400 pixels per unit.
    # For horizontal offset s the curve is 285 + s/2 - s²/2400.
    # Quadratic Bézier control point determined by both endpoint tangents.
    f.path("M534 60 L962 274 L962 391.798333 Q748 334.375 534 200.625 Z", fill=GOLD)
    f.line(534, 60, 962, 274, ORANGE, 3)
    f.path("M534 200.625 Q748 334.375 962 391.798333", TEAL, 3)
    f.line(684, 285, 684, 135, MUTED, 2, "5 4")
    f.dot(684, 135, MUTED)
    f.text(669, 217, "1/16", 17, MUTED, 700, "end")
    f.line(684, 285, 784, 285, BLUE, 1.6, "4 4")
    f.line(784, 285, 784, 185, BLUE, 1.6, "4 4")
    f.arrow(684, 285, 784, 185, BLUE, 3, 12)
    f.dot(684, 285, BLUE, 6)
    f.dot(784, 185, BLUE, 6)
    f.text(659, 306, "p", 19, BLUE, 700)
    f.text(792, 171, "p + e", 18, BLUE, 700)
    f.center(748, 276, "1/24", 17, BLUE, 700)
    f.text(796, 249, "1/24", 17, BLUE, 700)
    f.text(533, 411, "p = (−1/4, 1/16)", 17, INK, 700)
    f.write("chords")


def subanalytic():
    f = Figure(1000, 432, "One class above an exponential arc",
               "The teal band lies above exp(-x) in the closed unit square. "
               "At p a point of the arc witnesses membership. The class maps "
               "to the corner q and dies on the way to r outside the cap.")
    f.text(27, 39, "The support inside the cap", 21, INK, 700)
    f.line(526, 26, 526, 407, GRID, 2)
    # Coordinates map (x,y) to (75+288x, 380-288y).
    arc = "M"+" L".join(f"{75+i} {380-288*exp(-i/288):.4f}" for i in range(289))
    f.path(arc+" V92 Z", fill=SEA)
    for t, label in [(0, "0"), (0.5, "½"), (1, "1")]:
        x, y = 75+288*t, 380-288*t
        f.line(x, 63, x, 380, GRID if t else AXIS)
        f.line(75, y, 490, y, GRID if t else AXIS)
        f.center(x, 406, label, 16, MUTED)
        f.text(58, y+5, label, 16, MUTED, 400, "end")
    f.text(485, 370, "x", 17, INK, 700)
    f.text(53, 67, "y", 17, INK, 700)
    f.path("M75 92 H363 V274.051", TEAL, 3)
    f.path(arc, TEAL, 3)
    f.dot(75, 92, TEAL)
    f.dot(363, 380-288*exp(-1), TEAL)
    f.text(117, 263, "y = exp(−x)", 16, TEAL, 700)
    f.text(215, 136, "dim 1", 17, TEAL, 700)
    f.center(196, 334, "dim 0", 17, MUTED, 700)
    f.text(398, 204, "dim 0", 17, MUTED, 700)
    f.arrow(225, 184, 356, 97, BLUE, 2.3)
    f.arrow(371, 92, 450, 92, INK, 2.3)
    f.line(219, 188, 219, 380-288*exp(-0.5), BLUE, 2)
    f.dot(219, 380-288*exp(-0.5), TEAL, 4)
    for x, y, s, color in [(219, 188, "p", BLUE), (363, 92, "q", BLUE),
                            (459, 92, "r", INK)]:
        f.dot(x, y, color, 6)
        f.center(x, y-14, s, 19, color, 700)
    f.text(558, 39, "One witness, two maps", 21, INK, 700)
    for i, (label, line1, line2, fill, color) in enumerate([
        ("p = (1/2, 2/3)", "Choose t = 1/2 on the arc.", "Its height is below 2/3.", SEA, TEAL),
        ("q = (1, 1)", "The same witness still works.", "The map from p has rank 1.", SKY, BLUE),
        ("r = (4/3, 1)", "The row ends at x = 1.", "The map from q has rank 0.", GOLD, ORANGE)]):
        y = 64+118*i
        f.rect(557, y, 416, 105, fill, 8)
        f.text(575, y+29, label, 18, color, 700)
        f.text(575, y+59, line1, 17, INK)
        f.text(575, y+85, line2, 17, INK)
    f.write("subanalytic")


if __name__ == "__main__":
    DEST.mkdir(exist_ok=True)
    two_columns()
    regions()
    replacement()
    merge()
    chords()
    subanalytic()

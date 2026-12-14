"""Generate the README diagrams in docs/images (matplotlib only)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Wedge, FancyArrowPatch

OUT = Path(__file__).resolve().parent / "images"
OUT.mkdir(exist_ok=True)
INK, MUTED = "#1f2937", "#6b7280"
C = dict(frame="#64748b", eng="#2563eb", form="#7c3aed", human="#db2777", nature="#059669", plus="#16a34a", decide="#ea580c", out="#0f172a")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})


def box(ax, x, y, w, h, text, color, fs=10.5, tc="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=color, ec="none"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=tc, fontsize=fs, fontweight="bold", wrap=True)


def save(fig, name):
    fig.savefig(OUT / name, dpi=170, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 1. Workflow ---------------------------------------------------------------
stages = [("0 · Inputs", "frame"), ("1 · Opportunity\n& needs → specs", "frame"), ("2 · Part-count\naudit (DFA)", "eng"),
          ("3 · Manufacture\n(DFM)", "eng"), ("4 · Form &\naesthetics", "form"), ("5 · Emotion\nV · B · R", "form"),
          ("6 · Ergonomics", "human"), ("7 · Biomimicry", "nature"), ("8 · Plus:\nenvironment", "plus"),
          ("9 · Concepts &\nselection", "decide"), ("10 · Scorecard &\nredesign brief", "out")]
fig, ax = plt.subplots(figsize=(13, 3.6))
ax.set_xlim(0, 13); ax.set_ylim(0, 3.6); ax.axis("off")
w, h = 2.15, 0.95
pos = [(0.2 + i * 2.5, 2.3) for i in range(5)] + [(0.2 + (5 - i) * 2.5 + 0.0, 0.55) for i in range(5)][::-1]
pos = [(0.2 + i * 2.5, 2.3) for i in range(5)] + [(0.2 + i * 2.5, 0.55) for i in range(4, -1, -1)] + [(12.7 - w, 0.55)]
pos = [(0.25 + i * 2.55, 2.35) for i in range(5)] + [(0.25 + i * 2.55, 0.6) for i in (4, 3, 2, 1, 0)] + [(0, 0)]
for (txt, k), (x, y) in zip(stages[:10], pos[:10]):
    box(ax, x, y, w, h, txt, C[k])
for i in range(4):
    ax.annotate("", xy=(pos[i + 1][0] - 0.02, pos[i][1] + h / 2), xytext=(pos[i][0] + w + 0.02, pos[i][1] + h / 2), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.6))
ax.annotate("", xy=(pos[5][0] + w / 2, pos[5][1] + h + 0.02), xytext=(pos[4][0] + w / 2, pos[4][1] - 0.02), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.6))
for i in range(5, 9):
    ax.annotate("", xy=(pos[i + 1][0] + w + 0.02, pos[i][1] + h / 2), xytext=(pos[i][0] - 0.02, pos[i][1] + h / 2), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.6))
box(ax, 0.25, -0.95, 12.5 - 0.25, 0.75, stages[10][0].replace("\n", " ") + "  ·  ranked changes  ·  next prototype  ·  IP note", C["out"], fs=11)
ax.annotate("", xy=(0.25 + w / 2, -0.18), xytext=(pos[9][0] + w / 2, pos[9][1] - 0.02), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.6))
ax.set_ylim(-1.05, 3.5)
save(fig, "workflow.png")

# 2. Form transitions --------------------------------------------------------
fig, axes = plt.subplots(1, 5, figsize=(13, 2.9))
shapes = {
    "Step": [(0, 0), (3, 0), (3, 1), (2, 1), (2, 2), (1, 2), (1, 2.6), (0, 2.6)],
    "Taper": [(0, 0), (3, 0), (2.3, 2.4), (0.7, 2.4)],
    "Shear": [(0, 0), (2.2, 0), (2.2, 1.1), (3.0, 1.1), (3.0, 2.2), (0.8, 2.2), (0.8, 1.1), (0, 1.1)],
}
for ax, name in zip(axes, ["Step", "Taper", "Shear", "Streamline", "Sculpture"]):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.4, 3.4); ax.set_ylim(-0.4, 3.0)
    if name in shapes:
        ax.add_patch(Polygon(shapes[name], closed=True, fc="#ede9fe", ec=C["form"], lw=2.5))
    elif name == "Streamline":
        t = np.linspace(0, np.pi, 80)
        top = np.c_[1.5 - 1.5 * np.cos(t), 0.9 * np.sin(t) ** 0.8 * (1 - 0.35 * (1 - np.cos(t)) / 2)]
        pts = np.vstack([top, [[3, 0], [0, 0]]])
        ax.add_patch(Polygon(pts, closed=True, fc="#ede9fe", ec=C["form"], lw=2.5))
    else:
        t = np.linspace(0, 2 * np.pi, 200)
        r = 1.05 + 0.18 * np.sin(3 * t) + 0.08 * np.cos(5 * t)
        ax.add_patch(Polygon(np.c_[1.5 + r * np.cos(t) * 1.25, 1.25 + r * np.sin(t)], closed=True, fc="#ede9fe", ec=C["form"], lw=2.5))
    ax.set_title(name, fontsize=13, fontweight="bold", color=INK)
fig.suptitle("Form transitions: how one volume meets another. Pick one dominant transition per product.", fontsize=11.5, color=MUTED, y=0.02)
save(fig, "form-transitions.png")

# 3. Prototype map -----------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 6))
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ax.axvline(5, color=MUTED, lw=1); ax.axhline(5, color=MUTED, lw=1)
cells = {(0, 1): ("Focused · physical", "joint test print\nfoam appearance model\nsnap-fit coupon", C["eng"]),
         (1, 1): ("Comprehensive · physical", "alpha / beta prototype\nfield test\nfull arm build", C["decide"]),
         (0, 0): ("Focused · analytical", "beam bending calc\ntorque budget\nFEA of one part", C["form"]),
         (1, 0): ("Comprehensive · analytical", "full CAD assembly\nmulti-body dynamics\nsystem simulation", C["nature"])}
for (cx, cy), (title, ex, col) in cells.items():
    x0, y0 = cx * 5, cy * 5
    ax.add_patch(FancyBboxPatch((x0 + 0.35, y0 + 0.35), 4.3, 4.3, boxstyle="round,pad=0,rounding_size=0.3", fc=col, alpha=0.12, ec=col, lw=2))
    ax.text(x0 + 2.5, y0 + 3.7, title, ha="center", fontsize=12, fontweight="bold", color=col)
    ax.text(x0 + 2.5, y0 + 2.1, ex, ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.6)
ax.text(5, -0.4, "focused  ←  how much of the product  →  comprehensive", ha="center", color=MUTED)
ax.text(-0.4, 5, "analytical  ←  form  →  physical", rotation=90, va="center", color=MUTED)
ax.set_title("Prototype map: choose the cheapest prototype that answers the question", fontsize=12, color=INK)
save(fig, "prototype-map.png")

# 4. Design hierarchy of needs ------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 5.2))
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
levels = ["Functional", "Reliable", "Usable", "Proficient", "Creative"]
cols = ["#1e3a8a", "#2563eb", "#7c3aed", "#c026d3", "#db2777"]
for i, (lv, col) in enumerate(zip(levels, cols)):
    y0, y1 = i * 1.1, (i + 1) * 1.1
    hw0, hw1 = 4.6 * (1 - y0 / 6), 4.6 * (1 - y1 / 6)
    ax.add_patch(Polygon([(5 - hw0, y0), (5 + hw0, y0), (5 + hw1, y1 - 0.06), (5 - hw1, y1 - 0.06)], fc=col, ec="white", lw=2))
    ax.text(5, (y0 + y1) / 2, lv, ha="center", va="center", color="white", fontsize=12, fontweight="bold")
ax.annotate("pleasure lives here,\nonly once the levels below work", xy=(5.6, 5.0), xytext=(7.2, 5.4), fontsize=10, color=MUTED, arrowprops=dict(arrowstyle="-", color=MUTED))
ax.set_title("Design hierarchy of needs", fontsize=13, color=INK)
save(fig, "design-hierarchy.png")

# 5. Horizons -------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.6, 6))
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.set_aspect("equal")
for r, col, lab in [(10, "#fde68a", "H3 · new category"), (7, "#bfdbfe", "H2 · adjacent"), (4, "#bbf7d0", "H1 · improve / vary")]:
    ax.add_patch(Wedge((0, 0), r, 0, 90, fc=col, ec="white", lw=3))
for r, lab in [(2.1, "H1\nimprove,\nvary,\ncost-down"), (5.5, "H2\nadjacent market\nor technology"), (8.6, "H3\nnew category")]:
    ax.text(r * 0.70, r * 0.70, lab, ha="center", va="center", fontsize=11, fontweight="bold", color=INK)
ax.set_xlabel("knowledge of solution  →  new", color=MUTED); ax.set_ylabel("knowledge of need / market  →  new", color=MUTED)
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_visible(False)
ax.set_title("Opportunity horizons: risk rises outward", fontsize=12.5, color=INK)
save(fig, "horizons.png")

# 6. Scorecard radar for the worked example ------------------------------------
pillars = ["Function", "DFA", "DFM", "Aesthetics", "Emotion", "Ergonomics", "Biomimicry", "Plus / DFE"]
orig = [2, 2, 3, 2, 2, 3, 1, 3]
new = [3, 5, 4, 4, 4, 4, 4, 4]
ang = np.linspace(0, 2 * np.pi, len(pillars), endpoint=False).tolist(); ang += ang[:1]
fig = plt.figure(figsize=(6.4, 6.4)); ax = fig.add_subplot(polar=True)
for vals, col, lab in [(orig, "#94a3b8", "Original arm (2.3 / 5)"), (new, C["form"], "ÆRGO+ link (4.0 / 5)")]:
    v = vals + vals[:1]; ax.plot(ang, v, color=col, lw=2.5, label=lab); ax.fill(ang, v, color=col, alpha=0.18)
ax.set_xticks(ang[:-1]); ax.set_xticklabels(pillars, fontsize=10.5); ax.set_ylim(0, 5); ax.set_yticks([1, 2, 3, 4, 5]); ax.set_yticklabels(["1", "2", "3", "4", "5"], color=MUTED, fontsize=8)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=False)
ax.set_title("ÆRGO+ scorecard: robot-arm link", fontsize=12.5, color=INK, pad=18)
save(fig, "scorecard-radar.png")
print("diagrams written to", OUT)

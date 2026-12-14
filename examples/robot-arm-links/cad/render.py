"""Render the links and a two-link assembly to PNG with matplotlib (flat-shaded triangles)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import cadquery as cq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from aergo_link import make_link, SERVO_L, SERVO_W, SERVO_H, SHAFT_FROM_END, FLANGE_L, FLANGE_Z, FLANGE_T

PURPLE, GREY, ORANGE = np.array([0.42, 0.36, 0.86]), np.array([0.25, 0.27, 0.32]), np.array([0.97, 0.55, 0.15])

def tris(shape, tol=0.08):
    v, t = shape.val().tessellate(tol, 0.2)
    v = np.array([(p.x, p.y, p.z) for p in v]); return v[np.array(t)]

def shade(T, base, light=np.array([0.35, -0.55, 0.85])):
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)
    k = np.clip(np.abs(n @ (light / np.linalg.norm(light))), 0, 1)[:, None]
    c = base * (0.32 + 0.68 * k); return np.clip(np.hstack([c, np.ones((len(c), 1))]), 0, 1)

def servo_dummy(x_axis):
    x0 = x_axis - (SERVO_L - SHAFT_FROM_END)
    body = cq.Workplane("XY").center(x0 + SERVO_L / 2, 0).rect(SERVO_L, SERVO_W).extrude(SERVO_H)
    fl = cq.Workplane("XY").workplane(offset=FLANGE_Z).center(x0 + SERVO_L / 2, 0).rect(FLANGE_L, SERVO_W).extrude(FLANGE_T)
    shaft = cq.Workplane("XY").workplane(offset=SERVO_H).center(x_axis, 0).circle(2.4).extrude(3.5)
    return body.union(fl).union(shaft)

def draw(ax, parts, elev, azim, title=None, zoom=1.0):
    allv = []
    for T, col in parts:
        ax.add_collection3d(Poly3DCollection(T, facecolors=shade(T, col), edgecolors="none")); allv.append(T.reshape(-1, 3))
    V = np.vstack(allv); mn, mx = V.min(0), V.max(0); c = (mn + mx) / 2; ext = (mx - mn) / 2 / zoom
    ax.set_xlim(c[0]-ext[0], c[0]+ext[0]); ax.set_ylim(c[1]-ext[1], c[1]+ext[1]); ax.set_zlim(c[2]-ext[2], c[2]+ext[2])
    ax.set_box_aspect(tuple(2 * ext)); ax.view_init(elev, azim); ax.set_axis_off()
    if title: ax.set_title(title, fontsize=12, pad=0)

def rotz(T, deg, about):
    a = np.radians(deg); R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    return (T - about) @ R.T + about

out = HERE.parent / "renders"; out.mkdir(exist_ok=True)
L1, L2 = 110.0, 95.0
link1 = tris(make_link(L1)); link2 = tris(make_link(L2))

# single-link views
fig = plt.figure(figsize=(15, 4.6), dpi=150)
for i, (e, a, t) in enumerate([(30, -62, "Isometric"), (88, -90, "Top"), (20, 30, "Servo end")]):
    draw(fig.add_subplot(1, 3, i + 1, projection="3d"), [(link1, PURPLE)], e, a, t, zoom=0.82)
fig.subplots_adjust(left=0, right=1, top=0.92, bottom=0, wspace=0)
fig.savefig(out / "link_views.png", facecolor="white"); plt.close(fig)

# two-link assembly with stand-in servos (grey) at both joints
s1 = tris(servo_dummy(L1))
l2 = rotz(link2 + np.array([L1, 0, 0]), 35, np.array([L1, 0, 0]))
s2 = rotz(tris(servo_dummy(L2)) + np.array([L1, 0, 0]), 35, np.array([L1, 0, 0]))
fig = plt.figure(figsize=(11, 6.5), dpi=160)
draw(fig.add_subplot(projection="3d"), [(link1, PURPLE), (s1, GREY), (l2, PURPLE * 0.92 + 0.05), (s2, GREY)], 32, -64, None, zoom=0.86)
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
fig.savefig(out / "assembly_hero.png", facecolor="white"); plt.close(fig)
print("saved renders")

"""
ÆRGO+ example: parametric robot-arm link (CadQuery).

One part family replaces the original plate links, servo mounting discs and
their screws.

* Servo housing (SG90): the servo drops in from the top and two printed
  snap hooks hold its flange. No screws.
* Clevis: the cheeks straddle the previous link's servo. The top cheek takes
  the servo horn in a moulded recess (one horn screw, supplied with the
  servo); the bottom cheek snaps over a printed pivot peg (no tools).
* Beam: a hollow Warren-truss girder, tapered so it is deepest at the
  proximal end where the bending moment is largest (bird bone and tree
  growth strategies). Integrated wire slot.
* One material (PLA or PETG), printed flat, no supports in the beam, no paint.

Every key dimension is a variable below. Run:
    python aergo_link.py          # writes STEP and STL files to ../exports
"""
from pathlib import Path
import cadquery as cq

# ---------- SG90 micro-servo (measure yours and adjust) ----------
SERVO_L, SERVO_W, SERVO_H = 22.6, 12.2, 22.7   # body length (X), width (Y), height incl. top (Z)
FLANGE_Z, FLANGE_T, FLANGE_L = 15.9, 2.5, 32.3  # flange underside height, thickness, overall length
SHAFT_FROM_END = 5.9                             # shaft axis distance from the near body end
HORN_TOP_Z = 26.7                                # top of horn above servo bottom
HORN_HUB_D, HORN_ARM_L, HORN_ARM_W, HORN_T = 7.2, 16.0, 6.0, 2.0

# ---------- link parameters ----------
CLR = 0.3          # print clearance per side
WALL = 2.4         # housing wall and truss strut width
FLOOR = 2.4        # housing floor under the servo
CHEEK_T = 3.2      # clevis cheek thickness
PEG_D = 6.0        # pivot peg diameter
R_PROX, R_DIST = 13.0, 11.0   # beam half-depth: proximal (high moment) to distal
SWING_R = 21.0     # clearance radius around a joint for the neighbour's swing


def z_levels():
    """Z bands shared by every link (servo bottom at z = 0)."""
    cheek_b_top = -FLOOR - 0.5
    cheek_b_bot = cheek_b_top - CHEEK_T
    cheek_a_bot = HORN_TOP_Z - HORN_T
    cheek_a_top = cheek_a_bot + CHEEK_T + HORN_T
    return cheek_b_bot, cheek_b_top, cheek_a_bot, cheek_a_top


def make_link(length: float, name: str = "link") -> cq.Workplane:
    zb_bot, zb_top, za_bot, za_top = z_levels()
    H = za_top - zb_bot
    L = length

    # 1) Outer tapered stadium, deepest at the proximal joint
    outline = (
        cq.Workplane("XY").workplane(offset=zb_bot)
        .polyline([(0, -R_PROX), (L, -R_DIST), (L, R_DIST), (0, R_PROX)]).close()
        .extrude(H)
    )
    outline = outline.union(cq.Workplane("XY").workplane(offset=zb_bot).circle(R_PROX).extrude(H))
    outline = outline.union(cq.Workplane("XY").workplane(offset=zb_bot).center(L, 0).circle(R_DIST).extrude(H))
    body = outline

    # 2) Proximal clevis: clear the middle band for the previous servo housing
    mid_lo, mid_hi = zb_top, za_bot
    body = body.cut(cq.Workplane("XY").workplane(offset=mid_lo).circle(SWING_R).extrude(mid_hi - mid_lo))
    # pivot hole in the bottom cheek (with lead-in), horn recess and screw hole in the top cheek
    body = body.cut(cq.Workplane("XY").workplane(offset=zb_bot - 1).circle(PEG_D / 2 + 0.15).extrude(CHEEK_T + 2))
    horn = (cq.Workplane("XY").workplane(offset=za_bot - 0.01).circle(HORN_HUB_D / 2 + CLR).extrude(HORN_T + CLR)
            .union(cq.Workplane("XY").workplane(offset=za_bot - 0.01).center(HORN_ARM_L / 2, 0)
                   .rect(HORN_ARM_L, HORN_ARM_W + 2 * CLR).extrude(HORN_T + CLR)))
    body = body.cut(horn)
    body = body.cut(cq.Workplane("XY").workplane(offset=za_bot).circle(1.3).extrude(CHEEK_T + HORN_T + 1))
    body = body.cut(cq.Workplane("XY").workplane(offset=za_top - 1.6).circle(2.4).extrude(2))  # screw-head counterbore

    # 3) Distal end: clear the cheek bands so the next link's cheeks can swing
    body = body.cut(cq.Workplane("XY").workplane(offset=FLANGE_Z).center(L, 0).circle(SWING_R).extrude(za_top - FLANGE_Z + 1))
    body = body.cut(cq.Workplane("XY").workplane(offset=zb_bot - 1).center(L, 0).circle(SWING_R).extrude(zb_top - zb_bot + 1.5))

    # 4) Servo housing at the distal joint (shaft axis at x = L)
    x0 = L - (SERVO_L - SHAFT_FROM_END)          # body near end
    x1 = L + SHAFT_FROM_END                       # body far end
    fx0 = (x0 + x1) / 2 - FLANGE_L / 2
    fx1 = (x0 + x1) / 2 + FLANGE_L / 2
    housing = (cq.Workplane("XY").workplane(offset=-FLOOR)
               .center((fx0 + fx1) / 2, 0).rect(fx1 - fx0 + 2 * WALL, SERVO_W + 2 * (CLR + WALL))
               .extrude(FLANGE_Z + FLOOR))
    body = body.union(housing)
    pocket = (cq.Workplane("XY").center((x0 + x1) / 2, 0)
              .rect(x1 - x0 + 2 * CLR, SERVO_W + 2 * CLR).extrude(FLANGE_Z + 0.01))
    body = body.cut(pocket)
    # snap hooks over the flange ends (cantilevers rising from the housing ends)
    for sx, inward in ((fx0 - WALL, 1), (fx1, -1)):
        arm = (cq.Workplane("XY").workplane(offset=FLANGE_Z)
               .center(sx + WALL / 2, 0).rect(WALL * 0.7, 8).extrude(FLANGE_T + 1.2))
        lip = (cq.Workplane("XY").workplane(offset=FLANGE_Z + FLANGE_T + 0.1)
               .center(sx + WALL / 2 + inward * 1.1, 0).rect(1.6, 8).extrude(1.1))
        body = body.union(arm).union(lip)
    # pivot peg under the housing, coaxial with the servo shaft
    peg = cq.Workplane("XY").workplane(offset=zb_bot).center(L, 0).circle(PEG_D / 2).extrude(-zb_bot - FLOOR + 0.01)
    body = body.union(peg.edges("<Z").chamfer(0.6))
    # wire exit from the pocket into the beam
    body = body.cut(cq.Workplane("XY").workplane(offset=1.5).center(x0 - WALL / 2 - CLR, 0).rect(WALL + 1, 4.5).extrude(4))

    # 5) Hollow truss beam between the joints (windows through Y, Warren pattern)
    b0, b1 = SWING_R + 2, x0 - WALL - 3
    zlo, zhi = zb_bot + WALL, za_top - WALL
    n = max(2, int((b1 - b0) // 22))
    pitch = (b1 - b0) / n
    for i in range(n):
        a = b0 + i * pitch
        up = i % 2 == 0
        pts = ([(a + WALL, zlo), (a + pitch - WALL, zlo), (a + pitch / 2, zhi - WALL)] if up else
               [(a + WALL, zhi), (a + pitch - WALL, zhi), (a + pitch / 2, zlo + WALL)])
        tri = cq.Workplane("XZ").polyline(pts).close().extrude(R_PROX + 2, both=True)
        body = body.cut(tri)
    # hollow the girder core (keeps top and bottom flanges and the truss webs)
    core = (cq.Workplane("XY").workplane(offset=zlo)
            .polyline([(b0, -(R_PROX - WALL - 2)), (b1, -(R_DIST - WALL)), (b1, R_DIST - WALL), (b0, R_PROX - WALL - 2)])
            .close().extrude(zhi - zlo))
    body = body.cut(core.translate((0, 0, 0)).intersect(
        cq.Workplane("XY").workplane(offset=zlo).center((b0 + b1) / 2, 0).rect(b1 - b0, 2 * R_PROX).extrude(zhi - zlo)))

    try:
        body = body.edges("|Z").fillet(0.8)
    except Exception:
        pass
    return body


def volume_cm3(wp: cq.Workplane) -> float:
    return wp.val().Volume() / 1000.0


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "exports"
    out.mkdir(exist_ok=True)
    for name, length in (("upper_arm_link_L110", 110.0), ("forearm_link_L95", 95.0)):
        link = make_link(length, name)
        cq.exporters.export(link, str(out / f"{name}.step"))
        cq.exporters.export(link, str(out / f"{name}.stl"), tolerance=0.05, angularTolerance=0.1)
        v = volume_cm3(link)
        print(f"{name}: volume {v:.1f} cm^3, mass ~{v * 1.24:.1f} g solid PLA (~{v * 1.24 * 0.6:.1f} g at typical infill)")

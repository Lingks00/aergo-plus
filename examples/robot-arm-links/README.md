# Worked example: ÆRGO+ on a robot-arm link

The subject is the 3D-printed mobile robot arm from my undergraduate design project: an Arduino Uno, five SG90 micro-servos, 4 DOF and about 30 cm of reach ([original repo](https://github.com/Lingks00/robot-arm-mobile-manipulator)). This folder shows the skill's output and a **parametric CadQuery redesign of the arm links**.

> **Lenses selected:** this is a full redesign of a part that gets printed and assembled, so almost every lens applies: needs and specs, parts and assembly, manufacturing, form, emotion, ergonomics, prototyping, plus biomimicry for the structure and environment for material choice. A narrower request, such as *"make the gripper look nicer"*, would use only form and emotion.

<img src="renders/assembly_hero.png" alt="Two ÆRGO+ links assembled at the elbow" width="820" />
<br/><sub>Upper-arm link (110 mm) and forearm link (95 mm), from one parametric part family, joined at the elbow. The servos are shown in grey.</sub>

<img src="renders/link_views.png" alt="Link views" width="900" />

---

## 1. Frame

**Mission.** A low-cost desktop pick-and-place arm for teaching and hobby use. It's printed on a home FDM printer, driven by hobby servos and assembled in minutes.

| Need | Metric | Target |
|---|---|---|
| Quick to build | Assembly time per joint | < 1 min |
| No special tools | Tools needed | 1 small screwdriver (horn screw) |
| Lifts small objects | Payload at full reach | ≥ 10 g |
| Light, so small servos cope | Link mass | ≤ 30 g each |
| Looks like one product | Visual language | One part family, one radius family |
| Printable | Supports in the beam | None |

## 2. Part-count audit (DFA)

| Original part | Moves relative? | Different material? | Separate for assembly or service? | Decision |
|---|:-:|:-:|:-:|---|
| Link plates (separate bars) | no | no | no | **Merge** into one link |
| Servo mounting discs and brackets | no | no | no | **Merge**: servo housing is built into the link |
| Servo-to-bracket screws | no | yes (steel) | no | **Delete**: replaced by 2 printed snap hooks |
| Link-to-horn screws | no | yes | yes (horn removable) | **Keep 1** per joint (supplied with the servo) |
| Idler-side pivot hardware | no | yes | no | **Delete**: printed peg and snap-on cheek |
| Loose servo wires | — | — | — | **Route** through the integrated wire slot |

The original bill of materials listed **49 screws** for the robot. In the redesign, each arm joint uses **one** screw: the horn screw that comes with the servo. Each link is **one printed part** that includes the clevis, the pivot, the servo housing and the wire route.

Ideal-assembly check per joint: the servo drops in **from the top** → the snap hooks **secure it on insertion** → the next link's clevis is **pushed straight on** over the peg and horn (**self-aligning**, no reorientation) → **one** horn screw.

## 3. Manufacturability (DFM)

- **Process:** FDM, PLA or PETG, printed flat with the clevis cheeks on the bed. The truss windows are triangles with edges at 60° or less, so the beam needs **no support**.
- **Parametric:** every dimension (servo size, clearance, wall, peg, taper, length) is a variable in [`cad/aergo_link.py`](cad/aergo_link.py), so a test print can be tuned without remodelling.
- **One design, two lengths:** the upper arm (110 mm) and forearm (95 mm) come from the same function. If it were moulded, it would be one family of tools.
- **Removed steps:** no painting, no tapping holes, no drilling.
- **Mass (from the CAD volume):** 34.8 cm³ for the upper arm and 31.3 cm³ for the forearm. That's about **26 g and 23 g** at typical FDM infill, or 43 g and 39 g if printed solid.

## 4. Form and aesthetics

Visual language:
1. **One spine**: a single tapered girder per link, deepest at the root and slimmer toward the tip, so the eye follows the load path toward the gripper (*movement*).
2. **Rhythm**: a repeating Warren-truss triangle pattern on every link (*unity* and *rhythm*).
3. **Joints are the heroes**: rounded clevis lobes and a crisp servo block, which could be printed in a contrasting colour (*emphasis* and *contrast*).
4. **Honest form**: every opening is either structural lightening or wire routing; nothing is decoration.

## 5. Emotion

- **Visceral:** a light skeletal look that reads as precise and "engineered", not a stack of flat plates and screws.
- **Behavioural:** snap-in servos and a push-on clevis give a positive click when parts are in place. Nothing rattles, and there are fewer screws to lose.
- **Reflective:** you build it in minutes and it looks like a product, so people are proud to show it. Swapping colours per joint invites personalisation.

## 6. Ergonomics

- No exposed screw tips. The root fillets and rounded lobes remove sharp edges where fingers go.
- **Pinch points** at the clevis gaps: keep the arm's speed and torque low near people, and consider a printed finger guard over the elbow.
- The servo cable leaves the pocket through a slot, so it can't be caught in the joint.

## 7. Biomimicry

| Challenge | Organism and strategy | Design translation |
|---|---|---|
| Stiff but light link | Bird bones: hollow tubes braced by internal struts | Hollow girder with Warren-truss webs |
| Material where the load is | Trees grow thicker where bending is higher | Link tapers from 26 mm deep at the root to 22 mm at the tip |
| Joints that don't crack at the root | Tendon and root-flare transitions | Rounded lobes and generous section changes at the clevis |
| One part repeated along a chain | Vertebrae | One link family repeated at each joint |
| *Next:* heavy actuators far from the body | Muscles near the trunk, tendons to the fingers | Move the wrist and gripper servos to the base and drive them with cables (see §10) |

## 8. Plus: environment

A single material, so the whole link is one recycling stream. There's no glue, paint or metal insert in the link, and the servos come out with no tools. The parametric design means a broken link is reprinted, not the whole arm.

## 9. Engineering check: shoulder torque

Worst case, with the arm horizontal and fully extended:

| Item | Mass | Lever | Moment |
|---|---:|---:|---:|
| Upper-arm link | 26 g | 5.5 cm | 143 g·cm |
| Elbow SG90 | 9 g | 11.0 cm | 99 g·cm |
| Forearm link | 23 g | 15.8 cm | 362 g·cm |
| Wrist SG90 | 9 g | 20.5 cm | 184 g·cm |
| Wrist, gripper and gripper servo (estimate) | 30 g | 23.5 cm | 705 g·cm |
| Payload | 10 g | 26.5 cm | 265 g·cm |
| **Total** | | | **≈ 1.76 kg·cm** |

The SG90 stalls at about 1.8 kg·cm at 4.8 V. A servo should run at around **50 % of stall** or less, so **the shoulder SG90 is not enough, even with the lighter links.** The original report's assumption (a ~1 kg arm on a 1.5 kg·cm servo) was far more overloaded, at roughly 10 kg·cm or more.

**Fix, in order of preference:**
1. **A spring counterbalance at the shoulder** (a tendon-like elastic band to the base): it cancels most of the gravity moment, needs no extra electronics, and lets SG90s work.
2. **A metal-gear standard servo at the shoulder** (MG996R class, about 9–11 kg·cm). Change `SERVO_*` in the script to its size to generate a matching housing.
3. **Move the distal mass to the base** (see §10).

## 10. ÆRGO+ scorecard

| Pillar | Weight | Original | Evidence | ÆRGO+ link | Evidence |
|---|---:|:-:|---|:-:|---|
| Function | 20 % | 2 | Shoulder servo heavily overloaded | 3 | Lighter; still needs a counterbalance or stronger shoulder servo (§9) |
| DFA | 20 % | 2 | Many plates; 49 screws in the BOM | 5 | One part per link, snap-in servo, 1 screw per joint |
| DFM | 15 % | 3 | Simple plates, but many parts | 4 | No supports in the beam, parametric; snap hooks need tuning |
| Aesthetics | 15 % | 2 | Stacked plates, visible screws | 4 | Unified tapered spine, rhythm, emphasised joints |
| Emotion | 10 % | 2 | Looks like a kit | 4 | Skeletal "engineered" look, click-together build |
| Ergonomics | 10 % | 3 | Screw tips and edges | 4 | Rounded lobes, wires routed; pinch points remain |
| Biomimicry | 5 % | 1 | None | 4 | Bone truss, tree taper, vertebra modularity |
| Plus / DFE | 5 % | 3 | PLA, but mixed hardware | 4 | Mono-material, tool-free disassembly |
| **Weighted total** | | **2.3 / 5** | | **4.0 / 5** | |

## 11. Next prototype

**A focused physical prototype of one joint.** Print one link and a short test link, then check:
1. that the SG90 snap hooks hold under shaking and release with a fingernail;
2. that the clevis snaps over the peg without whitening;
3. backlash at the horn recess.

Adjust `CLR`, `WALL` and `PEG_D` and reprint. Then build a full arm with a shoulder counterbalance and measure the payload at full reach.

## Files

```
cad/aergo_link.py    parametric link (CadQuery). Run it to regenerate the STEP and STL files.
cad/render.py        renders the PNGs in renders/
exports/*.step       open in Fusion 360 (Insert → Insert Mesh / Open .step)
exports/*.stl        print-ready
renders/             images used here
```

```bash
pip install cadquery matplotlib
python cad/aergo_link.py
python cad/render.py
```

*The CAD is a concept model. Measure your servos and do a test print before building the full arm.*

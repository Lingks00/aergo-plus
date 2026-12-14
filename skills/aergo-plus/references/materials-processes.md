# Materials and processes reference

## Choosing a material
1. **Define the requirements**: load and stiffness, temperature, environment (humidity, chemicals, UV), electrical needs, appearance and feel, cost, volume.
2. **Screen**: set minimum and maximum limits and give each material and process a firm yes or no.
3. **Rank the candidates** on performance, cost and impact, then confirm with a prototype.

Material families: metals · ceramics · glasses · polymers (thermoplastics, thermosets) · elastomers · hybrids and composites.

Thermoplastics re-melt and are recyclable, e.g. PE, PP, PA (nylon), PC, ABS, PEEK. Thermosets cure permanently, e.g. epoxy, phenolic, polyurethane. Polymers are light, insulating and easy to shape, but weaker, more temperature-sensitive and prone to creep under sustained load.

## Process families
- **Casting**: sand, die, centrifugal, permanent mould.
- **Moulding**: injection, blow, rotational, transfer, compression, extrusion, thermoforming.
- **Forming**: rolling, forging, extrusion, drawing (bulk); bending, deep drawing, shearing and stamping (sheet).
- **Machining**: turning, milling, drilling.
- **Joining**: welding, soldering, adhesives, fasteners.
- **Coating**: powder coat, electroplating, sputtering.

**Hot vs cold working**
- *Cold* (below recrystallisation): good finish and accuracy, strain-hardens the part, needs high forces.
- *Hot*: low force and big shape change, improves toughness, but gives a poorer finish and costs more to handle.

## Moulding variants
- **Injection moulding**: screw zones are feed → transition → metering. The screw's length-to-diameter ratio is typically about 20:1. Back pressure, injection speed and screw RPM affect melt quality.
  - Defects and causes:
    - **flow lines**: small runners, a poor gate, a cold mould;
    - **warp or shrinkage**: wrong speeds or pressures, a hot mould on thick walls;
    - **flash**: poor parting-line seal, high injection pressure, low clamp force;
    - **short shot**: low pressure, speed or melt temperature;
    - **sink marks**: thick sections.
- **Blow moulding**: a parison or preform is inflated. Types are extrusion, injection and injection-stretch. It's for hollow, thin parts such as bottles and tanks, with cheaper tooling but trimming required.
- **Rotational moulding**: powder in a biaxially rotating heated mould. It's for large hollow parts (tanks, kayaks, cones), with cheap tooling, low stress and little waste, but cycles of about an hour.
- **Transfer moulding**: a preheated charge is plunged from a pot through a sprue. Good for thermosets and encapsulation.

## Material testing in service
Test parts under real service conditions: fluids, water and salt, temperature extremes (e.g. −40 °C to +150 °C), thermal cycling, impact, and static and dynamic loads.

## Process by volume
| Volume | Good fits | Design rules |
|---|---|---|
| 1–100 (prototype, hobby) | FDM / SLA / SLS 3D printing, laser-cut sheet | Orient for strength (layers carry tension poorly across them); avoid overhangs over 45° or add chamfers; at least 3 perimeters at load points; around 0.2–0.4 mm clearance for fits; heat-set inserts instead of tapped plastic |
| 100–10,000 | CNC, sheet metal, urethane casting, SLS / MJF printing | Standard tools and radii; avoid deep narrow pockets and sharp internal corners; bend radius at least the sheet thickness; standard hole sizes |
| 10,000+ | Injection moulding, die casting, stamping | Uniform wall (2–3 mm typical for ABS/PP); draft of 1–2°; ribs about 0.6 × the wall; bosses cored out; no undercuts unless they pay for a slide; gate and parting line placed away from show surfaces |

## Injection moulding: what matters
Clamp → inject → cool → eject. Cost is dominated by **tooling** (often tens of thousands) spread over volume. Cycle time is driven by the **thickest wall** (cooling). Sink marks and warping come from uneven walls. Integrated features (snaps, living hinges, bosses, ribs) are almost free once the tool exists, which makes moulding the natural partner of DFA part-merging.

## Fastening hierarchy (best first, for DFA)
Integral snap-fit or press-fit → twist-lock or bayonet → heat-set insert + one standard screw size → multiple screw types (avoid).

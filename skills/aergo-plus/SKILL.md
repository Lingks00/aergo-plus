---
name: aergo-plus
description: ÆRGO+ — a product-design review and redesign method that balances function, manufacturability, assembly, aesthetics, emotion, ergonomics, biomimicry and environmental impact. Use when the user wants to design, critique, simplify or redesign a physical product, part, enclosure, mechanism or CAD model; asks for DFM/DFA, part-count reduction, easier assembly, "make it look better", visceral/emotional design, ergonomics, biomimicry, sustainability or a concept-selection matrix; or shares a sketch, BOM, render or CAD file and asks how to improve it.
---

# ÆRGO+ — Aesthetic · Ergonomic · Engineering design, plus

ÆRGO+ turns a product (or a single part) into a scored review and a concrete redesign brief. It joins two traditions that are usually taught separately: **engineering design** (what the product does, and how it is made and assembled) and **industrial design** (form, feel, emotion and fit to people). "Plus" is the environmental and life-cycle layer on top.

Work through the stages below in order. Skip a stage only when it truly does not apply, and say so. Load a reference file only when its stage needs the detail.

## 0. Gather inputs

Ask only for what is missing; infer the rest and state your assumptions.

- **What it is and who it is for** (one-line mission statement, users, context of use).
- **Current design**: photos, renders, sketches, CAD, bill of materials (BOM), cost list.
- **Production intent**: one-off / prototype / batch / mass production; available processes (FDM or SLA printing, laser cutting, CNC, injection moulding, sheet metal…).
- **Hard constraints**: size, mass, load, motors or electronics that must fit, budget, standards.

## 1. Frame the problem — opportunity, needs → metrics

1. Place the work on the **Horizons map** (H1 improve · H2 adjacent · H3 new category) and run a quick **Real–Win–Worth-it** check if it is a new product.
2. Write the mission statement (product, users, key goal, constraints, stakeholders).
3. Gather needs: observe the product **in use**, interview end users and **lead users**, and keep a **bug list**. Write need statements by the five rules (what not how · specific · positive · product attribute · no must/should), group them into a hierarchy, rate importance and flag **latent** needs.
4. Build a **needs–metrics matrix**; benchmark competitors on each metric; set **ideal and marginally acceptable** values (at least / at most / between / exactly / set). Use `templates/design-review.md`.
5. Decompose the problem: **physical** (assembly → parts), **functional** (energy, material, signal flows), by **user-action sequence**, or by **key needs**. Every part must serve at least one sub-function.
Detail: `references/planning-and-needs.md`.

## 2. Part-count audit (DFA)

For each part in the BOM ask the three **minimum-part questions**. A part must stay separate only if at least one answer is "yes":

1. Does it **move relative** to the parts it is attached to (beyond what a flexure or living hinge can do)?
2. Must it be a **different material** (conductive, transparent, elastic, insulating, wear-resistant)?
3. Must it be **separate for assembly, service or replacement**?

Every "no / no / no" part is a candidate to **merge**. Fasteners are almost always candidates — replace with snap-fits, press-fits, twist-locks or captive features.

Then check each remaining part against the **ideal assembly**: inserted from the top · self-aligning · no reorientation · one hand · no tools · one straight motion · secured on insertion. Also apply the visual DFA rules: **spring features instead of springs**, **assembly guides**, **symmetric (or obviously asymmetric) parts**, **top-down stacking**. Score with the DFA rules and the **DFA index** in `references/dfma.md`, report part count before → after, and tally a **complexity scorecard** (new parts, vendors, tools, processes).

## 3. Manufacturability (DFM)

Pick the process for the expected volume (see `references/materials-processes.md`) and design to its rules: uniform walls, draft, no unnecessary undercuts, generous radii, print orientation and overhangs, standard stock and hole sizes. Remove processing steps nobody sees (painting hidden faces, tight tolerances on non-functional surfaces). Estimate cost as **material + processing + tooling (÷ volume) + assembly + overhead**, and state which dominates.

## 4. Form and aesthetics

First decide the **product character** (budget · playful · premium · professional · retro/heritage) and the **colour–emotion** intent. Make the **appearance follow and express the function**, at no extra cost unless appearance is the point. Pick one dominant **form transition** (step · taper · shear · streamline · sculpture), a **proportion system** (e.g. 1 : 1.618), and use the *elements* (line, shape, form, colour, value, space, texture) composed with the *principles* (unity, variety, balance, contrast, emphasis, proportion, rhythm, movement). Define a **visual language** in 3–5 rules (e.g. "one fillet radius family", "continuous tapering spine", "functional colour only"). Detail: `references/aesthetics.md`.

## 5. Emotion — visceral, behavioural, reflective

Check the **design hierarchy of needs** first (functional → reliable → usable → proficient → creative), then judge the design at Norman's three levels and give one improvement per level:

- **Visceral** — first impression before any reasoning: silhouette, proportion, colour, finish.
- **Behavioural** — how it feels to use: clarity, feedback, effort, reliability.
- **Reflective** — what owning it says about the user: story, identity, pride, personalisation.

## 6. Ergonomics and human factors

Check **safety · comfort · ease of use · performance · aesthetics**. Reach, grip, force, pinch and crush points, sharp edges, heat, noise, legibility, error-proofing (poka-yoke). Detail: `references/ergonomics.md`.

## 7. Biomimicry

Go **design → biology**: name the functional challenge, ask "how does nature do this?", and abstract a *principle* (not a look). Biomorphism — merely *looking* like nature — does not count. Starting points in `references/biomimicry.md` (bones and tendons for light structures and actuation, trees for load-path growth, insect exoskeletons for shells, etc.).

## 8. Plus — design for environment

Fewer materials, mono-material where possible, no incompatible bonded materials, label plastics, easy disassembly, no needless coatings, lighter and smaller, recycled or renewable feedstock, repair and upgrade paths. Most of a product's impact is locked in early in design, so decide this now. Detail: `references/dfe.md`.

## 9. Concepts and selection

Generate many concepts: search **externally** (lead users, experts, **patents**, literature, **benchmarking and teardown**) and **internally** (suspend judgement, quantity, welcome wild ideas, sketch and build). Organise them with a **concept classification tree** and a **concept combination table**. Screen with a **Pugh matrix** against a reference (+ / 0 / −), **combine and improve**, then **score survivors with weighted criteria** and check sensitivity to the weights. If market response matters, **test the concept** (storyboard, render or appearance model; 5-point purchase intent; forecast Q = N × A × P). Detail: `references/concept-selection.md`; IP check: `references/ip.md`.

## 10. Output

Deliver, in this order:

1. **ÆRGO+ scorecard** (`templates/scorecard.md`) — each pillar scored 1–5 with one-line evidence, for the current design and the proposed one.
2. **Top changes**, ranked by impact ÷ effort, each tied to the principle it applies.
3. **Redesign brief** — part list before → after, process and material per part, visual-language rules, key dimensions or interfaces, assembly sequence.
4. **Next prototype** — place it on the prototype map (physical/analytical × focused/comprehensive), state its purpose (learning · communication · integration · milestone), level of approximation, test plan and dates; avoid the "hardware swamp".
5. **IP note** — anything to search (freedom to operate) or protect (patent, registered design) before showing it publicly.

If CAD is in scope, model parametrically (variables for every key dimension) so the design can be tuned after the first print.

## Principles to keep in mind

- Function first, then form that expresses it; never decoration that fights manufacture.
- The cheapest part is the one you delete; the cheapest assembly step is the one that disappears.
- Design for the process you will actually use at the volume you will actually make.
- Delight at every level — the glance, the use, and the memory.
- Learn from nature's strategies, not its surfaces.

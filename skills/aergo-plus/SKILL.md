---
name: aergo-plus
description: ÆRGO+ — a product-design toolkit. Pick the lenses a design task actually needs (form and aesthetics, emotion, ergonomics, part-count and assembly, manufacturing, customer needs and specs, concept generation and selection, prototyping, biomimicry, environment, IP) and apply only those. Use when the user wants to design, critique, simplify or redesign a physical product, part, enclosure, mechanism or CAD model, e.g. "make it look better", "fewer parts / easier to assemble", "make it manufacturable", "help me choose between concepts", "what should I prototype", "make it more sustainable", or shares a sketch, BOM, render or CAD file and asks how to improve it.
---

# ÆRGO+ — Aesthetic · Ergonomic · Engineering design, plus

ÆRGO+ is a **toolkit, not a fixed process**. Each *lens* below is a self-contained set of techniques. For every task:

1. **Read the brief** — what is the user trying to achieve, for whom, at what stage (idea · concept · CAD · prototype · production), and is anything going to be manufactured at volume?
2. **Select the lenses** that serve that goal. Usually two to four. Use the selection table; add a lens only if it clearly changes the answer.
3. **Apply them** and deliver what the user asked for. Say in one line which lenses you used and which you left out (and why), so the user can ask for more.

Ask only for missing information that would change the answer; otherwise state assumptions and proceed. Load a reference file only when its lens is selected.

## Selecting lenses

| If the user wants to… | Core lenses | Often add |
|---|---|---|
| Make it look better / more premium / on-brand | **Form & aesthetics**, **Emotion** | Ergonomics |
| Make it easier or nicer to use | **Ergonomics**, **Emotion** (behavioural) | Form |
| Reduce parts, screws, assembly time | **Part count & assembly** | Manufacturing |
| Make it manufacturable / cheaper | **Manufacturing**, **Part count & assembly** | Materials |
| Start a new product or feature | **Opportunity & needs**, **Concepts** | Form, Prototyping |
| Choose between options | **Concept selection** | Opportunity & needs (for criteria) |
| Plan what to build or test next | **Prototyping** | Concept testing |
| Make it lighter / stronger / smarter structurally | **Biomimicry**, Manufacturing | Part count |
| Make it more sustainable | **Environment** | Part count (disassembly), Materials |
| Share, publish or launch it | **IP** | — |
| A one-off or hobby build | skip volume-manufacturing advice; design for the tools the user actually has (3D printer, laser cutter, hand tools) | — |

Optional lenses — biomimicry, environment, IP, concept testing, opportunity analysis — are used only when the goal calls for them or the user asks.

---

## Lens: Opportunity & needs
Horizons (H1 improve · H2 adjacent · H3 new); Real–Win–Worth-it. Mission statement. Needs from observing use, interviews and **lead users**; write them by the five rules (what not how · specific · positive · product attribute · no must/should); organise and rate them; flag **latent** needs. **Needs–metrics matrix**, benchmarking, **ideal vs marginally acceptable** targets. Decompose physically, functionally, by user actions or by key needs. → `references/planning-and-needs.md`, `templates/design-review.md`

## Lens: Part count & assembly (DFA)
For each part, the three **minimum-part questions** — keep it separate only if it *moves relative* to its neighbours, must be a *different material*, or must be *separate for assembly/service*; otherwise merge it. Replace fasteners with snap-fits, press-fits, twist-locks or captive features. Check the **ideal assembly** (top-down · self-aligning · no reorientation · one hand · no tools · one motion · secured on insertion) and the visual rules: **spring features instead of springs**, **assembly guides**, **symmetric or obviously asymmetric parts**. Report part count before → after; use the **DFA index** and **complexity scorecard** when comparing designs. → `references/dfma.md`

## Lens: Manufacturing (DFM) & materials
Only when something will be made in quantity, or the user asks. Pick the process for the real volume and the tools actually available; design to its rules (walls, draft, radii, undercuts, print orientation, standard sizes); remove steps nobody sees; estimate cost as material + processing + tooling ÷ volume + assembly + overhead. Screen materials by requirement. → `references/dfma.md`, `references/materials-processes.md`

## Lens: Form & aesthetics
Decide the **product character** and **colour–emotion** intent; let appearance **express the function**. Choose one dominant **form transition** (step · taper · shear · streamline · sculpture) and a **proportion system**; compose the elements (line, shape, form, colour, value, space, texture) with the principles (unity, variety, balance, contrast, emphasis, proportion, rhythm, movement). Output a **visual language** of 3–5 rules. → `references/aesthetics.md`

## Lens: Emotion
Check the **design hierarchy of needs** (functional → reliable → usable → proficient → creative), then one improvement each at Norman's **visceral** (first impression), **behavioural** (use, feedback) and **reflective** (identity, story, personalisation) levels. → `references/aesthetics.md`

## Lens: Ergonomics
**Safety · comfort · ease of use · performance · aesthetics**: reach, grip, force, pinch points, edges, heat, noise, legibility, error-proofing; include the assembler and repairer as users. → `references/ergonomics.md`

## Lens: Concepts & selection
Generate widely (external: lead users, experts, patents, benchmarking/teardown; internal: suspend judgement, quantity, wild ideas, sketch), organise with a **classification tree** and **combination table**, screen with a **Pugh matrix**, combine and improve, then **weighted scoring** with a sensitivity check. **Concept testing** (storyboard/render/model, purchase intent, Q = N × A × P) only if market response matters. → `references/concept-selection.md`

## Lens: Prototyping
Place the next prototype on the **physical/analytical × focused/comprehensive** map; state its purpose (learning · communication · integration · milestone), the simplest approximation that answers the question, the test plan and dates; avoid the "hardware swamp". If CAD is involved, model **parametrically**. → `references/concept-selection.md`

## Lens: Biomimicry (optional)
Design → biology: name the functional challenge, find how nature solves it, abstract the *strategy*, not the look (biomorphism ≠ biomimicry). → `references/biomimicry.md`

## Lens: Environment — the "Plus" (optional)
Fewer and separable materials, labelled plastics, easy disassembly, no needless coatings, lighter and smaller, recycled or renewable inputs, repair and life-extension. → `references/dfe.md`

## Lens: IP (optional)
Patents as idea source and risk (freedom to operate); decide what to file (patent, registered design) before public disclosure. → `references/ip.md`

---

## Output
Shape the output to the request — a quick critique, a redesign brief, a concept matrix or a CAD change. When comparing designs, add a short **ÆRGO+ scorecard** (`templates/scorecard.md`) covering only the lenses used, and list the top changes ranked by impact ÷ effort, each tied to the principle it applies.

## Principles
- Use the lens that answers the question; more lenses is not better design.
- Function first, then form that expresses it.
- The cheapest part is the one you delete.
- Design for the process and volume you will actually use.
- Learn from nature's strategies, not its surfaces.

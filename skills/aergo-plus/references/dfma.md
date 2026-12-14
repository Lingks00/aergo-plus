# DFM and DFA reference

## Why
Defects come from three sources: bad design, bad material, wrong process. Even the right material and process cannot save a part that is badly designed (loose or rattling parts, misalignment, over-tight fits, missing parts, labour-heavy assembly). Design for Manufacturing (DFM) keeps production in view throughout development so cost falls without losing quality.

DFM is one of a family of "Design for X" checklists: environment, manufacturing, assembly, reliability, testing, maintenance and cost.

*Quality* is how well a product performs its function; *reliability* is how well it keeps that quality over time and conditions.

## The five DFM steps
1. **Estimate manufacturing cost.** Build a BOM. Split costs into
   - *components*: standard parts (compare with similar parts or get quotes) and custom parts (material + processing + tooling; for a sub-assembly add assembly and overhead);
   - *assembly*: sum the operation times (roughly 4–60 s each) × labour rate;
   - *overhead*: support costs, often charged as a percentage of materials and labour;
   - *fixed vs variable*: tooling and setup are fixed; material is per unit.
   Material cost ≈ part mass × (1 + scrap allowance) × cost per kg.
2. **Reduce component cost.** Learn each process's cost drivers (e.g. a sharp internal corner on a milled part may need EDM). Remove steps nobody needs (paint on hidden aluminium). Match the process to the volume: tooling is spread over the units made.
3. **Reduce assembly cost.** Integrate parts, and make each remaining part easy to handle and insert (see the DFA rules below).
4. **Reduce production-support cost.** Every extra supplier, part number, variant or process adds systemic complexity. Prefer standard parts, shared fasteners and common datums.
5. **Check the impact on everything else**: development time, development cost, quality, reuse and life-cycle cost.

## Integrating parts
Integrated parts don't need assembling, are often cheaper than the parts they replace, and let the moulding or printing process, not the assembler, control the critical geometry between features.

**Minimum-part test (Boothroyd–Dewhurst).** A part stays separate only if it
1. moves relative to its neighbours, **or**
2. must be a different material, **or**
3. must be separate for assembly or service.

## The ideal part for assembly
Inserted from the top · self-aligning · no orientation needed · one hand · no tools · one linear motion · secured immediately on insertion.

## Ten DFA rules
1. Minimise part count.
2. Use modular sub-assemblies.
3. Stack assemblies along one axis (top-down).
4. Eliminate adjustments.
5. Eliminate cables (board-to-board connectors, routed channels, fewer harnesses).
6. Use self-fastening parts (snap-fits, press-fits, twist-locks).
7. Use self-locating parts (chamfers, pins, keyed features).
8. Eliminate reorientation during assembly.
9. Make parts easy to handle: symmetric, or obviously asymmetric; no tangling; grippable.
10. Specify standard parts.

## DFA versus DFM
- **DFA** lowers *assembly* cost by cutting operations. Single parts become more complex.
- **DFM** lowers *part production* cost by simplifying processes, with common datums and primary axes.
- Balance the two. A merged part that needs a slide-core mould may cost more than the screw it removed.

## Visual DFA and DFM rules (from worked examples)
- **Combine parts using a spring feature**: moulding a flexing arm into a lever removes a separate coil spring (a compliant mechanism).
- **Merge whole assemblies**: a bracket made of 24 parts (8 different), with several processes and assembly steps, becomes **2 parts made by 2 processes in one assembly step** once bends, tabs and snap features are designed into a single part.
- **Assembly guides**: a locating step, pin or chamfer removes position error between mating parts.
- **Symmetry**: make parts symmetric, such as an evenly spaced hole pattern, so they can't be fitted the wrong way round. If they can't be symmetric, make them *obviously* asymmetric.
- **Stack top-down**: build along one axis, as in a fan or motor assembly dropped into its housing.
- **Match internal corner radii to the cutting tool**: a sharp internal corner needs EDM, while a corner equal to the tool radius is machined in one pass.
- **Sheet metal**: avoid complex multi-bend parts that waste material; split them into simpler parts and join them.
- **Handling and insertion times** (Boothroyd–Dewhurst tables): a screw takes several times longer to handle and insert than a snap-fit; a coil spring is slower to handle than a pin because it tangles and needs orienting.
- **Complexity scorecard**: count new parts, new vendors, custom parts, new "major tools" and new production processes for each revision, to make the hidden support cost visible.
- **Manufacturing cost tree**: components (standard; custom = raw material + processing + tooling) + assembly (labour; equipment and tooling) + overhead (support; indirect allocation).
- **DFX family**: design for manufacture, assembly, cost, quality, reliability, testing, maintenance, supply chain and sustainability.

## Quick DFA index (manual)
DFA efficiency ≈ (3 s × theoretical minimum parts) ÷ estimated total assembly time.

Compare this index before and after a redesign, and report part count, fastener count, tool changes and reorientations alongside it.

*Sources: Ulrich & Eppinger, Product Design and Development, ch. 13; Boothroyd, Dewhurst & Knight, Product Design for Manufacture and Assembly.*

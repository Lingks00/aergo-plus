# ÆRGO+ techniques catalogue

Every technique available in the toolkit, grouped by topic, with the reference file that holds the detail. **You don't use them all.** Each task picks the few lenses that serve its goal, as shown in the chart below.

<img src="docs/images/lens-selector.png" alt="ÆRGO+ lens selector" width="760" />

---

## 1. Design foundations
*`planning-and-needs.md`*
- **Function vs form**: engineering design decides what the product does; industrial design decides how it looks, feels and fits people.
- **Analysis vs synthesis**: solving a stated problem vs creating something when no problem has been stated.
- **Criteria vs constraints**: there's no perfect design, only good trade-offs.
- **"What to make", not just "how to make"**.
- **Product evolution timelines**: study how a category's form changed (cameras, phones) to see where it goes next.

## 2. Development process
*`planning-and-needs.md`*
- **Stage-gate (waterfall)** vs **spiral** processes.
- **6 generic phases** with gates: planning → concept → system-level → detail → testing and refinement → ramp-up.
- **Alpha** prototypes (production-intent parts) vs **beta** prototypes (production-process parts).
- **Contract book**: mission, needs, concept, specs, economics, schedule, staffing, budget.
- **5 measures of success**: product quality, product cost, development time, development cost, development capability.

## 3. Opportunity identification
*`planning-and-needs.md`*

<img src="docs/images/horizons.png" alt="Opportunity horizons" width="380" />

- **Horizons 1 / 2 / 3**: improve, adjacent, new category.
- **Opportunity tournament**: many ideas, of high average quality, with high variance, filtered in rounds.
- **6 steps**: charter → generate → screen → develop → select → reflect.
- **Ways to generate opportunities**: personal passion · **bug lists** · studying customers · trends · **imitate but improve** · lead users and internal sources.
- **Screening**: multi-voting and web surveys; **Real–Win–Worth-it**.

## 4. Customer needs
*`planning-and-needs.md`*
- **6 steps**: scope → gather → interpret → organise → rate importance → reflect.
- **Interviews vs focus groups vs observing the product in use**.
- **10–50 interviews**; most needs surface after about 10.
- **Lead users**; interview end users as well as buyers.
- **5 rules for need statements**: what not how · specific · positive · product attribute · no "must" or "should".
- **Card-sort hierarchy** (primary → secondary → tertiary); importance ratings; **latent needs**.

## 5. Specifications
*`planning-and-needs.md`*
- **Spec = metric + value**.
- **Needs–metrics matrix** (the House of Quality in QFD); metric guidelines.
- **Competitive benchmarking**; **ideal vs marginally acceptable** values (at least · at most · between · exactly · a set).
- **Final specs**: technical models and **design of experiments** · cost model (BOM) · **competitive maps** and trade-offs · flow-down to subsystems.

## 6. Concept generation
*`concept-selection.md`*
- **Decomposition**: physical · functional (function diagrams of energy, material and signal flows) · user-action sequence · key needs.
- **External search**: lead users · experts and the contacts they suggest · **patents** · literature · **benchmarking and teardown**.
- **4 rules for internal search**: suspend judgement · quantity · welcome wild ideas · sketch and build.
- **Concept classification tree** and **concept combination table**.

## 7. Concept selection and testing
*`concept-selection.md`*
- **Pugh screening** against a reference → **combine and improve** (D + F → DF, G → G+).
- **Weighted scoring** (Sⱼ = Σ rᵢⱼwᵢ), with a **sensitivity check** on the weights.
- **Showing the concept**, in rising fidelity: verbal → sketch → render → **storyboard** → **appearance model** → working prototype.
- **5-point purchase intent** (top box and second box) → forecast **Q = N × A × P**.

## 8. Design for environment ("Plus")
*`dfe.md`*
- **Life-cycle assessment** (SimaPro, GaBi, openLCA); **Cradle to Cradle**, with biological and technical cycles.
- Most of the impact is locked in early: apply DFE at concept and system-level design.
- **Design and material guidelines**: separable materials, labelled resins, no coatings, lighter and smaller, recycled or renewable materials.
- **Patterns**: take-back schemes · grow-with-user products · single-material closed loops.

## 9. Design for manufacture and assembly
*`dfma.md`*
- **5 DFM steps**: estimate cost → reduce components → reduce assembly → reduce support → check the wider impact.
- **10 DFA rules** · the **ideal part** · the **minimum-part test** · the **DFA index**.
- **DFX wheel**: manufacture, assembly, cost, quality, reliability, testing, maintenance, supply chain, sustainability.
- **Visual rules**: a **spring feature instead of a spring** · **24 parts → 2 parts** · **assembly guides** · **symmetric hole patterns** · **top-down stacking** · **matching corner radii to the tool** · **splitting complex sheet metal**.
- **Handling and insertion time tables** · **complexity scorecard** · **manufacturing cost tree**.

## 10. Aesthetics and emotion
*`aesthetics.md`*

<img src="docs/images/form-transitions.png" alt="Form transitions" width="760" />

- **Elements**: line, shape, form, colour, value, space, texture, composition.
- **Principles**: unity, variety, balance, contrast, emphasis, proportion, rhythm, movement.
- **Form transitions**: step · taper · shear · streamline · sculpture.
- **Golden-ratio** proportion systems.
- **Product character and semantics**; **heritage and brand DNA**; **colour–emotion mapping**.
- **Tactile aesthetics**: texture, weight, temperature, vibration, sharpness.
- **Design hierarchy of needs** · **Norman's visceral, behavioural and reflective levels** · "attractive things work better".
- **Desire** (consequence, presence, identity) · **personalisation** · **PrEmo** emotion measurement.
- **Cultural design**: inspiration → analysis → redesign → measure → refine.

<img src="docs/images/design-hierarchy.png" alt="Design hierarchy of needs" width="420" />

## 11. Ergonomics
*`ergonomics.md`*
- **5 aspects**: safety · comfort · ease of use · productivity and performance · aesthetics.
- Anthropometric percentiles · grip, reach and force · error-proofing (poka-yoke) · ergonomics for assembly and service.

## 12. Biomimicry
*`biomimicry.md`*
- **Design → biology** and **biology → design**; biomorphism is not biomimicry.
- **Benyus's 9 principles of nature**.
- **Examples**: bird flight → aircraft · gecko feet → dry adhesive tape · shark skin → antibacterial surfaces · boxfish → low-drag car · lotus → self-cleaning paint.
- **Mechanical strategy library**: bone trusses, tree taper, tendons, the fin-ray effect, vertebra-style modules.

## 13. Prototyping
*`concept-selection.md`*

<img src="docs/images/prototype-map.png" alt="Prototype map" width="460" />

- **Physical / analytical × focused / comprehensive**.
- **4 uses**: learning · communication · integration · milestones.
- **Principles**, **4-step planning**, and avoiding the **"hardware swamp"**.
- **Methods**: SLA, SLS, FDM, LOM, CNC, urethane casting, foam.

## 14. Materials and manufacturing processes
*`materials-processes.md`*
- **3-step material selection**: requirements → screen → rank; material families.
- **Process families**: casting · moulding · forming (bulk and sheet) · machining · joining · coating.
- **Hot vs cold working**; testing parts in real service conditions.
- **Injection moulding**: screw zones, length-to-diameter ratio, back pressure, injection speed; **defects and their causes** (flow lines, warping, flash, short shot, sink marks).
- **Blow, rotational and transfer moulding**; **process by volume**; the fastening hierarchy.

## 15. Intellectual property
*`ip.md`*
- **Patents** (about 20 years) · **registered designs** · **copyright** · **trademarks** and trade dress · **trade secrets**.
- **WIPO** and the Paris and Berne conventions.
- **Patents** as a source of ideas *and* a risk to check (freedom to operate); file before you show a concept publicly.

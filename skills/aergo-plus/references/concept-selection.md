# Concept generation, selection, testing and prototyping

## Generating concepts (five steps)
1. **Clarify the problem.** Turn the needs into target specs, then decompose them:
   - **physical decomposition**: assembly → subassembly → part;
   - **functional decomposition**: a function diagram of energy, material and signal flows, e.g. "convert electrical energy → accumulate energy → apply translational energy";
   - **by the sequence of user actions**, for products that are mostly about use;
   - **by key customer needs**, for products where form is the main problem, such as a toothbrush or a container.

   Work on the critical sub-problems first.
2. **Search externally**:
   - lead users;
   - experts (always ask for "second-generation" contacts);
   - **patents** (rich drawings, but recent ones are protected for about 20 years);
   - literature and handbooks;
   - **benchmarking and teardown** of related products.
3. **Search internally**: suspend judgement · generate a lot of ideas · welcome ideas that seem infeasible · use sketches and physical props (thumbnail sketches, foam).
4. **Explore systematically**:
   - a **concept classification tree** to split the solution space into classes, prune weak branches and spot the sub-problem that drives the rest;
   - a **concept combination table** with one column per sub-problem and solution fragments down each column, combined across them (useful up to 3–4 columns).
5. **Reflect**: was the space fully explored? Are there other function diagrams or decompositions? Did everyone's ideas get in?

## Selecting concepts
Methods include external decision, product champion, intuition, multi-voting, web survey, pros and cons, prototype-and-test, and **decision matrices** (preferred).

**Stage 1: Pugh concept screening**
1. Prepare the matrix: criteria (customer and enterprise needs that *differentiate* the concepts) and a **reference concept** (industry standard, best in class or the previous generation).
2. Rate each concept `+`, `0` or `−` against the reference.
3. Rank by the net score.
4. **Combine and improve**: is a good concept dragged down by one bad feature? Can two concepts be merged to keep the pluses and cancel the minuses (e.g. D + F → DF, G → G+)?
5. Select one or more.
6. Reflect.

**Stage 2: Concept scoring**
Use more detailed criteria and weights *wᵢ*, with ratings *rᵢⱼ* from 1 to 5 (or 1 to 9) and the reference in the middle. The score is Sⱼ = Σ rᵢⱼ wᵢ. Then combine and improve, **check how sensitive the result is to the weights**, and consider the uncertainty in the ratings.

## Testing concepts (seven steps)
1. Define the purpose of the test.
2. Choose a survey population that reflects the target market.
3. Choose a format: face to face, phone, post, email or web.
4. **Communicate the concept**, in rising fidelity: verbal description → sketch → photo or render → **storyboard** → video or interactive media → **appearance model** (foam or wood) → working prototype.
5. **Measure the response**: choose between concepts, and use the five-point **purchase-intent scale** ("definitely would" is the top box, "probably would" the second box).
6. **Interpret it as a forecast:**
   - Q = N × A × P
   - N = potential buyers per period; A = awareness × availability
   - P = C_def·F_def + C_prob·F_prob, with typical calibrations C_def ≈ 0.4 and C_prob ≈ 0.2
7. Reflect.

## Prototyping
- **Two dimensions:**
  - **physical vs analytical**: a physical prototype can reveal behaviour you didn't model and is best for communication; an analytical one (CAD, FEA, dynamics, equations) is flexible but only shows what you modelled;
  - **focused vs comprehensive**: a focused prototype answers one or two questions (looks-like or works-like); a comprehensive one (alpha or beta) tests integration.
- **Four uses**: learning, communication, integration and milestones.
- **Alpha prototypes** use production-intent geometry and material but not the production process. **Beta prototypes** use production parts but may not be assembled the production way.
- **Principles**: analytical prototypes are more flexible; physical ones catch the unexpected; a prototype can avoid costly iterations, speed up other steps and restructure task dependencies.
- **Planning (four steps)**: define the purpose → set the level of approximation (the best prototype is the simplest one that answers the question) → outline the experiment (variables, measurements, analysis) → schedule procurement, build and test.
- **Strategy**: use prototypes to reduce uncertainty; make each one for a defined purpose; try multiple forms; time the cycles and leave time to learn from them; avoid the **"hardware swamp"** of debugging prototypes that are too complex.
- **Technologies**: 3D CAD and FEA · rapid prototyping (SLA, SLS, FDM, LOM, 3D printing) · traditional methods (foam, wood, CNC, silicone rubber moulds with urethane casting).

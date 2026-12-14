<div align="center">

# ÆRGO+

**Aesthetic · Ergonomic · Engineering design — plus.**

A Claude skill for product design. It's a **toolkit of design lenses**, not a fixed process: aesthetics, emotion, ergonomics, **part count and assembly (DFA)**, **manufacturing (DFM)**, needs and specs, concept selection, prototyping, and the optional biomimicry, environment and IP lenses. For each task it **picks the 2–4 lenses that matter** and applies only those.

<img src="https://img.shields.io/badge/Claude-Skill-D97757?style=flat" /> <img src="https://img.shields.io/badge/DFM%20%2F%20DFA-2563EB?style=flat" /> <img src="https://img.shields.io/badge/Industrial_Design-7C3AED?style=flat" /> <img src="https://img.shields.io/badge/Biomimicry-059669?style=flat" /> <img src="https://img.shields.io/badge/CadQuery-374151?style=flat" /> <img src="https://img.shields.io/badge/License-MIT-green?style=flat" />

*by **Lau Ling Kei***

<img src="docs/images/lens-selector.png" alt="ÆRGO+ lens selector" width="820" />

</div>

---

## What it does

Give ÆRGO+ a product and a goal: a description, photos, a BOM, a render or a CAD model, plus what you want, such as *"make it look premium"*, *"fewer screws"* or *"which concept should I build?"*. It:

1. **reads the brief**: the goal, the users, the stage (idea, concept, CAD, prototype or production), and whether anything will actually be manufactured at volume;
2. **selects the lenses** that serve that goal (see the chart above). You're not always designing for manufacture, and biomimicry, environment and IP are optional;
3. **applies them** and delivers what you asked for: a critique, a redesign brief, a concept matrix or a CAD change. It says which lenses it used and which it left out.

| Lens | Key techniques |
|---|---|
| **Form & aesthetics** | Product character, form transitions, proportion systems, elements and principles of design, visual-language rules |
| **Emotion** | Design hierarchy of needs; Norman's visceral, behavioural and reflective levels; personalisation |
| **Ergonomics** | Safety, comfort, ease of use, performance, aesthetics; error-proofing |
| **Parts & assembly (DFA)** | Minimum-part test, ideal assembly, spring features, assembly guides, DFA index |
| **Manufacturing (DFM)** | Process for the real volume, cost drivers, moulding and printing rules, material screening |
| **Needs & specs** | Horizons, need statements, needs–metrics matrix, ideal and marginal targets |
| **Concepts** | Classification tree, combination table, Pugh screening, weighted scoring, concept testing |
| **Prototyping** | Physical/analytical × focused/comprehensive, test planning |
| *Biomimicry* (optional) | Nature's strategies, not its looks |
| *Environment* (optional) | Separable materials, disassembly, life extension |
| *IP* (optional) | Patents, registered designs, freedom to operate |

The full list is in the **[techniques catalogue →](TECHNIQUES.md)**.

## Toolkit at a glance

<table>
<tr>
<td width="50%"><img src="docs/images/form-transitions.png" alt="Form transitions" /><br/><sub><b>Form transitions</b>: one dominant way volumes meet gives a product unity</sub></td>
<td width="50%"><img src="docs/images/design-hierarchy.png" alt="Design hierarchy" /><br/><sub><b>Design hierarchy of needs</b>: delight only works once function, reliability and usability do</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/images/horizons.png" alt="Horizons" /><br/><sub><b>Opportunity horizons</b>: how far from today's market and technology the idea sits</sub></td>
<td width="50%"><img src="docs/images/prototype-map.png" alt="Prototype map" /><br/><sub><b>Prototype map</b>: pick the cheapest prototype that answers the question</sub></td>
</tr>
</table>

## Repository

```
skills/aergo-plus/
  SKILL.md                      the skill: workflow and principles
  references/                   loaded only when a stage needs detail
    dfma.md                     5 DFM steps, 10 DFA rules, minimum-part test, DFA index
    aesthetics.md               elements and principles of design, tactile, Norman's 3 levels, cultural design
    ergonomics.md               5 aspects, practical checks, assembly and service ergonomics
    biomimicry.md               two approaches, nature's principles, mechanical strategy library
    dfe.md                      life cycle, Cradle to Cradle, DFE guidelines
    materials-processes.md      material screening, process by volume, moulding, fastening hierarchy
    concept-selection.md        5-step generation, classification tree and combination table, Pugh and weighted matrices, concept testing and sales forecast, prototyping
    planning-and-needs.md       stage-gate and spiral, Horizons, opportunity tournament, RWW, customer needs (6 steps), needs–metrics matrix, specs
    ip.md                       patents, registered designs, copyright, trademarks, trade secrets for designers
  templates/
    design-review.md            fill-in review document
    scorecard.md                weighted ÆRGO+ scorecard
TECHNIQUES.md                   every technique, grouped by topic, mapped to its reference file
docs/images/                    diagrams (generated by docs/make_diagrams.py)
examples/robot-arm-links/       worked example: redesigning a 3D-printed robot-arm link with the skill
dist/aergo-plus.zip             the skill folder, zipped for upload
```

## Install

**Claude Code** (personal skills):

```bash
git clone https://github.com/Lingks00/aergo-plus.git
cp -r aergo-plus/skills/aergo-plus ~/.claude/skills/
```

On Windows PowerShell: `Copy-Item -Recurse aergo-plus\skills\aergo-plus $HOME\.claude\skills\`

**Claude apps:** upload `dist/aergo-plus.zip` under *Settings → Capabilities → Skills*.

Then ask, for example: *"Run ÆRGO+ on this robot arm: here's the BOM and a render"* or *"Reduce the part count of this enclosure and make it look premium."*

## Worked example: robot-arm links

<table>
<tr>
<td width="60%"><img src="examples/robot-arm-links/renders/assembly_hero.png" alt="ÆRGO+ arm links" /><br/><sub>One parametric link family: snap-in servo housing, push-on clevis, bone-like tapered truss</sub></td>
<td width="40%"><img src="docs/images/scorecard-radar.png" alt="Scorecard radar" /><br/><sub>Scorecard for a full redesign, where every lens applied: 2.3 → 4.0 / 5</sub></td>
</tr>
</table>

See [`examples/robot-arm-links`](examples/robot-arm-links): an ÆRGO+ review and a **parametric CadQuery redesign** of the links from my earlier [mobile robot arm](https://github.com/Lingks00/robot-arm-mobile-manipulator). The servo screws go from 49 in the original BOM to **one horn screw per joint**, and the torque check shows why the shoulder needs a counterbalance. It includes STEP and STL exports you can open in Fusion 360.

## Background

The method condenses well-established product-design practice into one workflow:

- Ulrich & Eppinger, *Product Design and Development*: development process, specifications, concept generation and selection, DFM, prototyping
- Boothroyd, Dewhurst & Knight, *Product Design for Manufacture and Assembly*: DFA
- Norman, *Emotional Design*: visceral, behavioural and reflective design
- Benyus, *Biomimicry: Innovation Inspired by Nature*
- McDonough & Braungart, *Cradle to Cradle*: design for environment

It was distilled from my notes for a postgraduate course on functional design, aesthetics and manufacturing (MSc Innovative Design Technology, The University of Hong Kong). All text is my own summary.

## License

MIT. See [LICENSE](LICENSE).

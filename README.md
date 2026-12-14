<div align="center">

# ÆRGO+

**Aesthetic · Ergonomic · Engineering design — plus.**

A Claude skill that reviews and redesigns physical products the way a product-design team would: function and specifications, **design for manufacture and assembly (DFM/DFA)**, **aesthetics**, **emotional design** (visceral, behavioural, reflective), **ergonomics**, **biomimicry** and **design for environment**. It ends with a scorecard and a redesign brief.

<img src="https://img.shields.io/badge/Claude-Skill-D97757?style=flat" /> <img src="https://img.shields.io/badge/DFM%20%2F%20DFA-2563EB?style=flat" /> <img src="https://img.shields.io/badge/Industrial_Design-7C3AED?style=flat" /> <img src="https://img.shields.io/badge/Biomimicry-059669?style=flat" /> <img src="https://img.shields.io/badge/CadQuery-374151?style=flat" /> <img src="https://img.shields.io/badge/License-MIT-green?style=flat" />

*by **Lau Ling Kei***

</div>

---

## What it does

Give ÆRGO+ a product: a description, photos, a BOM, a render or a CAD model. It works through ten stages:

| # | Stage | Output |
|---|---|---|
| 0 | Gather inputs | Mission, users, volumes, constraints |
| 1 | Needs → metrics | Specification table (metric, unit, target) and function decomposition |
| 2 | **Part-count audit (DFA)** | Keep / merge / delete for every part, using the three minimum-part questions |
| 3 | **Manufacturability (DFM)** | Process for the volume, cost drivers, steps to remove |
| 4 | **Form and aesthetics** | A 3–5 rule visual language built from the elements and principles of design |
| 5 | **Emotion** | One improvement each at the visceral, behavioural and reflective levels |
| 6 | **Ergonomics** | Safety, comfort, ease of use, performance, aesthetics |
| 7 | **Biomimicry** | Challenge → organism → strategy → design (a function, not a look) |
| 8 | **Plus: environment** | Materials, disassembly, life extension |
| 9 | **Concepts and selection** | Pugh screening, then a weighted scoring matrix |
| 10 | **Deliver** | ÆRGO+ scorecard (before and after), ranked changes, redesign brief, next prototype |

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

See [`examples/robot-arm-links`](examples/robot-arm-links): an ÆRGO+ review and a **parametric CadQuery redesign** of the links from my earlier [mobile robot arm](https://github.com/Lingks00/robot-arm-mobile-manipulator). It includes STEP and STL exports you can open in Fusion 360.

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

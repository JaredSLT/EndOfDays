# Prep 31 — Manufacturing & repair (minimum industrial base)

| Field | Value |
|---|---|
| Volume | [Volume I — Prep (before cut-off only)](_index.md) |
| Chapter | Prep 31 |
| Readiness (`readiness.py` 2026-10-29) | **READY TO DRAFT** — evidence items 28 (STRONG 1 / PARTIAL 20 / SPECULATIVE 7; spec 25%); key rules: outcome 4, tiebreak 1. Prior audit §12 2026-10-09 said THIN (E 18, spec 39%). |
| Matching chapter(s) | [Crisis 3](../02-crisis-volume/crisis-03-life-support-casualty-procedures.md) |

## Purpose

**Purpose.** Keep the ability to make and repair parts after spares run out.

## Sections

- 31.1 Failure list: stock, make or redesign **[T/S]**
  - + Power rebuild-from-scrap feasibility (Crisis 29 §29.9); air and water rebuild from local materials (Crisis 3) (P0-31)
- 31.2 3D printing capability **[T]**
- 31.3 Machine tools and tool-making skills **[S]**
- 31.4 Staged capability plan **[S]**

## Current defaults (Key rules)

*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*

- MUST keep at least 1 working plastic 3D printer with feedstock, part files and spares, and ≥2 trained operators (NX-19 ISS demonstration — PARTIAL). The shell is stock-and-repair, not a print job. The paper card (meter, bypass, swap) is the power procedure; firmware reload is not the first step (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* PARTIAL
- MUST list likely-to-fail parts and decide stock / make / redesign for each (NX-20 analysis of ISS data; LG-09 — PARTIAL) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* PARTIAL
- SHOULD hold basic machine tools and tool-making skills (**MISSION TIEBREAK** — SPECULATIVE; follows LG-10 model) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* MISSION TIEBREAK; SPECULATIVE
- MAY plan staged capabilities over decades (metals, glass, electronics repair) (**MISSION TIEBREAK** — SPECULATIVE) (**phase6b ER 2026-10-09**, [`research/phase6-new-chapters-jots.md`](../06-project-log/research-log/phase6-new-chapters-jots.md)).
  - ↳ *register:* none cited · *strength:* MISSION TIEBREAK; SPECULATIVE
- **MAY** rewind a failed motor whose core is undamaged (LP-30 — PARTIAL); SHOULD NOT plan on fabricating Li-ion cells, power semiconductors, LED chips or PV cells inside (no feasible sealed-habitat fabrication — SPECULATIVE) (**P0-31 2026-10-09**, [`research/life-support-power-2026-10-09.md`](../06-project-log/research-log/life-support-power-2026-10-09.md#src-lp-7-6)).
  - ↳ *register:* [P0-31](../04-decisions/register.md#p0-31) · *strength:* PARTIAL; SPECULATIVE

## Outline notes

*(New chapter 2026-10-09, P0-28; no Crisis counterpart — equipment failures go to Crisis 3.)*
**Analog strength:** PARTIAL (ISS demonstration + systems model); full self-sufficiency = SPECULATIVE.
**Source families:** NX-19, NX-20; LG-09, LG-10.
**Diagrams planned:** Stock / make / redesign decision tree; workshop layout.
**Research Appendix hooks:** Appendix §AT (NX-19, NX-20).
**Uncertainty:** No demonstrated self-sustaining small industrial base (**SPECULATIVE**).

## Research jot notes

*Consolidated verbatim from the phase files (struck text removed → [history](../06-project-log/struck-text-history.md)). Each block keeps a source marker (old file + line) used by the readiness script.*

### From [`phase6-new-chapters-jots.md`](../06-project-log/research-log/phase6-new-chapters-jots.md)

<!-- src: phase6-new-chapters-jots.md L246 | applies: Prep 31 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l246"></a>

##### Prep 31 — Manufacturing & repair (minimum industrial base)

**Purpose [S].** Keep the ability to make and repair parts after spares run out.
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L250 | applies: Prep 31 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l250"></a>

###### Evidence

- **NX-19** Prater 2017 (ISS 3D-print demonstration, 21 parts printed in orbit vs ground copies): mission aim to "provide the first demonstration of on-demand manufacturing for space exploration"; "operating the FDM process in microgravity has no substantive effect on the material produced". → a small plastic printer can make usable parts on site — PARTIAL (one demonstration, plastic only).
- **NX-20** Owens & de Weck 2016 (systems analysis using ISS maintenance data): "maintenance logistics mass is directly linked to the Probability of Loss of Crew (P(LoC)), and the cost of driving down risk is an exponential increase in mass requirements"; in-space manufacturing "could reduce logistics requirements, mitigate risks". → making parts on site cuts the spares mass needed for the same risk — PARTIAL (model with real data).
- Re-cited **LG-09** NASA OIG 2024: ISS parts "may be more difficult to acquire as suppliers decrease or cease production" — PARTIAL.
- Re-cited **LG-10** Metzger 2013 model: start with "a sub-replicating system" and evolve "toward full self-sustainability (full closure) via an in situ technology spiral" — SPECULATIVE.
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L257 | applies: Prep 31 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l257"></a>

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 31-1 | **MUST** keep ≥1 working plastic 3D printer with feedstock, part files and spares, and train ≥2 operators (NX-19 demonstration) | NX-19 | PARTIAL |
| 31-2 | **MUST** list the parts most likely to fail and decide for each: stock, make on site, or redesign (NX-20 analysis; LG-09 supplier loss) | NX-20, LG-09 | PARTIAL |
| 31-3 | **SHOULD** recycle failed plastic parts into feedstock — **MISSION TIEBREAK** (not researched) | tiebreak | SPECULATIVE |
| 31-4 | **SHOULD** hold basic machine tools (lathe, mill, welder, hand tools) and the skills to make tools — **MISSION TIEBREAK** (follows LG-10 staged model) | tiebreak | SPECULATIVE |
| 31-5 | **MAY** plan a staged list of capabilities to add over decades (metals, glass, electronics repair) — **MISSION TIEBREAK** | tiebreak | SPECULATIVE |
<!-- /src -->

<!-- src: phase6-new-chapters-jots.md L267 | applies: Prep 31 | skip: 0 -->
<a id="src-phase6-new-chapters-jots-l267"></a>

###### Materials

- At least 1 plastic printer; filament stock; spare nozzles, belts, boards; digital and printed part library. The shell is stock-and-repair, not a print job.
- Bench lathe, small mill, welder, drill press; hand tools; measuring tools (callipers, micrometer).
- Bar stock, sheet metal, fasteners; electronics repair bench (soldering, meter).

---
<!-- /src -->

### Operate & fix when sealed — life-support research (P0-31)

#### From [`life-support-power-2026-10-09.md`](../06-project-log/research-log/life-support-power-2026-10-09.md)

<!-- src: life-support-power-2026-10-09.md L650 | applies: Crisis 29; Prep 31 | skip: 0 -->
<a id="src-lp-7-6"></a>

##### 7.6 Rebuild from scrap — feasibility
| Task | Feasible sealed? | Evidence | Label |
|---|---|---|---|
| Motor rewinding | Yes, with wire, insulation, varnish and a jig [S] | LP-30: "The change in efficiency ranged from -0.5% to +0.3%, with the overall average efficiency change of -0.1%" | PARTIAL (trained shops) |
| Induction motor → generator (micro-hydro, wind) | Yes, with capacitor excitation [S] | LP-31, LP-32 | PARTIAL |
| Small axial-flux PM wind turbine | Yes, with hand tools, but magnets must be in stock; corrosion and maintenance issues | LP-28, LP-29 | PARTIAL |
| Lead-acid refurbishment | Marginal: only "fair" batteries respond | LP-21 | PARTIAL |
| Re-crimp / re-terminate / rewire | Yes [T] | LP-08 | PARTIAL |
| PV module repair | Limited: j-box, connector and bypass diode yes; cells and glass no | LP-06 | PARTIAL |
| Li-ion cell manufacture or rebuild | No | — | SPECULATIVE |
| Power semiconductors, LED chips, PV cells | No (needs industrial fab) | — | SPECULATIVE |
| Copper or aluminium wire from scrap | Re-use yes; drawing new wire not assessed (gap) | — | SPECULATIVE |
<!-- /src -->

## See also — research filed elsewhere that also applies here

- [phase6-new-chapters-jots.md L1: Phase 6b — New chapters and sections: outcome jot notes (2026-10-09)](../06-project-log/research-log/phase6-new-chapters-jots.md#src-phase6-new-chapters-jots-l1)
- [phase6-new-chapters-jots.md L13: 0. Numbering and placement (outline changes)](../06-project-log/research-log/phase6-new-chapters-jots.md#src-phase6-new-chapters-jots-l13)
- [phase6-new-chapters-jots.md L468: Readiness of the new chapters (audit §10; same script and thresholds as §9)](../06-project-log/research-log/phase6-new-chapters-jots.md#src-phase6-new-chapters-jots-l468)
- [life-support-water-air-waste-2026-10-09-air.md — Air rebuild from local materials: lime kiln, charcoal](../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md#src-lsaa-fix) (P0-31)
- [life-support-water-air-waste-2026-10-09-water.md — Water treatment rebuild from local materials](../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md#src-lsww-fix) (P0-31)

## Open gaps and tiebreaks

- **Mission tiebreaks in current defaults:** 2 (listed in [tiebreaks](../04-decisions/tiebreaks.md#prep-31))
- **Uncertainty:** No demonstrated self-sustaining small industrial base (**SPECULATIVE**).
- Open research items and blocked sources: [open gaps](../04-decisions/open-gaps.md) (rows naming Prep 31 are listed there).

## Sources cited

*12 appendix IDs cited in this file (outline + jot notes), linked to their bibliography rows.*

- **LG:** [LG-09](../03-research-appendix/bibliography.md#lg-09) · [LG-10](../03-research-appendix/bibliography.md#lg-10)
- **LP:** [LP-06](../03-research-appendix/bibliography.md#lp-06) · [LP-08](../03-research-appendix/bibliography.md#lp-08) · [LP-21](../03-research-appendix/bibliography.md#lp-21) · [LP-28](../03-research-appendix/bibliography.md#lp-28) · [LP-29](../03-research-appendix/bibliography.md#lp-29) · [LP-30](../03-research-appendix/bibliography.md#lp-30) · [LP-31](../03-research-appendix/bibliography.md#lp-31) · [LP-32](../03-research-appendix/bibliography.md#lp-32)
- **NX:** [NX-19](../03-research-appendix/bibliography.md#nx-19) · [NX-20](../03-research-appendix/bibliography.md#nx-20)

## Related chapters

- **Matching chapter(s):** [Crisis 3](../02-crisis-volume/crisis-03-life-support-casualty-procedures.md)
- **Referenced in this chapter's outline text:** [Crisis 3](../02-crisis-volume/crisis-03-life-support-casualty-procedures.md)
- **Tools / templates:** —
- **Volume index:** [Prep volume](_index.md) · [Home](../Home.md)

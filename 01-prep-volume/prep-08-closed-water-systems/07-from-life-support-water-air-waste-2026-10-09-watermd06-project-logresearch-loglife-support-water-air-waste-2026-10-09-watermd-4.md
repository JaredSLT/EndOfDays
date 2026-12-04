# From [`life-support-water-air-waste-2026-10-09-water.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-water.md) (4)
##### Prep 8 §8.E — Humidity, condensate and crop water load [T]

###### Evidence

- **LW-01** BVAD Table 4-1: cabin relative humidity 25 / 40 / 75 % (low / nominal / high); perspired vapour 0.036–1.973 kg/CM-d, respired 0.803–0.975 kg/CM-d — PRECEDENT / PARTIAL
- **LW-01** BVAD: "plants require higher relative humidity – about 75% – to avoid water stress and minimize nutrient solution usage. Such humidity levels are at the high end for crew comfort." → separate crop and crew air volumes or accept mould risk (TH-21) — PARTIAL
- **LW-18** Balistreri et al. 2013 (ISS CCAA CHX, abstract): "there have been several instances of CHX coatings becoming hydrophobic and repelling water"; "If the water carryover is severe and widespread, this behavior can result in an inability to maintain humidity levels" → condensing heat exchangers foul and lose function; plan cleaning/dry-outs — PARTIAL
- **LA-25** Brown 2026: upgraded CHX coating for "microbial control, siloxane resistance, and overall lifetime"; hoped to give "longer periods between CHX dry outs" → ISS needs periodic dry-outs today — PARTIAL
- Own arithmetic (SPECULATIVE): 16 m² wheat (O2 for one person, see -air) × 11.79 kg/m²·d ≈ 190 kg/d transpired water to condense per person-equivalent of wheat; potato 28 m² × 4.00 ≈ 110 kg/d → crop condensers are 10–40× crew condensers

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST keep crew areas 30–60% RH (inside BVAD 25–75 band; cautious against mould TH-21 and dry-air at low end) | LW-01, TH-21 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST size crop-zone condensers from transpiration tables × canopy area, with N+1 units | LW-01, LW-25 | PARTIAL |
| 3 | MUST plan scheduled condenser dry-out/clean and carry-over detection (water in ducts) | LW-18, LA-25 | PARTIAL |
| 4 | SHOULD collect condensate separately (crew vs crop) and treat both before drinking (siloxane/VOC load from air) | LW-19, LW-21 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-water.md L203 | applies: Prep 8 | skip: 0 -->
<a id="src-lsww-build"></a>

##### Prep 8 §8.F — Water BUILD checklist (pre-crisis) [T]

*Materials, tools and skills only; no costs. Derived from §8.A–8.E; SPECULATIVE where not cited.*

- **Design rules** [T]
  - Two dissimilar treatment strings, each sized for 100% of the 20 L/p/d floor; together for the 50 L/p/d plan (Prep 8 + defaults above)
  - Separate stores: raw, in-process, potable (sealed, dark, residual-dosed), contingency reserve (§8.D #2)
  - Gravity paths wherever possible (sand filter, storage) so string 1 works with power shed (Crisis 29)
  - Sample ports before and after every stage; isolation valves around every pump, bed and membrane (swap without draining loop)
  - Wetted materials: food-grade plastics, stainless/titanium with silver compatibility checked (LW-17); avoid brass/copper in silver-dosed lines
  - Keep urine, faeces, greywater and condensate streams separate until treated (-waste)
- **Materials / spares** [T]
  - String 1: clean graded sand + gravel (two full refills), drums/tanks, diffuser plates, hypochlorite stock AND a salt-brine electrochlorinator with spare electrodes
  - String 2: UF/ceramic cartridges and UV lamps + quartz sleeves (spare count = mission years × change rate × 2), RO membranes if used + antiscalant
  - Pumps: one installed + one spare per duty; peristaltic tubing (ISS PCPA tubes ruptured at ~2,185–3,500 h, LW-02); diaphragms; O-ring kits in every size used (catalytic reactor life ~2 years limited by O-rings, LW-02)
  - Activated carbon (granular) for polishing; ion-exchange resin if used
  - Still/distiller (simple solar or heat still) as third fallback
- **Tools** [T]: pipe cutters, solvent welding kit, thread seal, torque wrench, multimeter, pressure gauges, flow meters, spare check valves (ISS MCV unreliable, LW-02)
- **Test kit**: see §8.C
- **Skills**: [E] everyone: boil, chlorinate a container by dose table, read a chlorine comparator, recognise turbidity; [T] two+ people: operate/clean sand filter, change cartridges and lamps, membrane integrity check, E. coli test; [S] one+ person: water chemistry, electrochlorinator and still build, distillation/brine troubleshooting
<!-- /src -->


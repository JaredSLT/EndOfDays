# From [`life-support-water-air-waste-2026-10-09-air.md`](../../06-project-log/research-log/life-support-water-air-waste-2026-10-09-air.md) (2)
##### Prep 7 §7.B — O2 supply options [T/S]

###### Evidence

- **LA-23** Jones 2016 (ISS OGA history 2009–14): Table 1 = 100 failure/maintenance events: H2 sensor 24, cell stack 11, ACTEX 5, TOC 4, other 56; "Half or more of the Oxygen Generation Assembly problems are due to design errors and common cause failures"; "Well-designed and tested mature systems typically have less than 10% of failures due to a common cause." → expect ~15–30 OGA events/year early in life — PARTIAL
- **LA-26** Takada et al. 2023 (AOGA status): upgrades = "redesign of the electrolysis cell stack, redesign of the hydrogen dome, replacement of the hydrogen sensors, redesign of the recirculation loop deionizing bed" → the weak parts of electrolysers = cell stack, H2 sensing, feed-water purity — PARTIAL
- **LA-25** Brown et al. 2026: H2 sensor tech demo — "One of the four sensors was declared failed after 3 months, and a second sensor failed in Jan 2025." → H2 sensing (explosion protection) is the recurring weak point — PARTIAL
- **LA-21** Johnson (Glasgow) 2009 on HMS Tireless: SCOGs were in use because "the primary oxygen supply relied on low pressure electrolysers that were liable to trip if ice formed in the hydrogen discharge piping"; mixture "smolders at about 600 °C" → when electrolysis is unreliable, the hazardous backup is used routinely — PARTIAL
- **LA-16** NASA History 2022 (Mir fire 1997): "Each canister provided enough oxygen to support one crew member per day. Although used without incident more than 2,500 times aboard Mir, on this day the canister burst into flames."; cause: "the most likely culprit as latex working glove material inadvertently introduced into the canister" — PARTIAL
- **LA-16** NASA History 2022: ISS now has "dissimilar redundancies that include three improved Elektron units in the Russian segment and the Oxygen Generation System" plus SFOG — PRECEDENT
- **LA-20** UK MoD 2008 (HMS Tireless Board of Inquiry summary): "the most likely cause as significant internal contamination of the SCOG canister with oil, possibly exacerbated by cracking within the canister"; after the deaths "the Department restricted the use of SCOGs in all submarines to emergency use only"; "35 recommendations" — PARTIAL
- **LA-18** NESC Technical Bulletin 09-05 (NASA engineering assessment after Tireless): "Liquid organic (oil) contamination can cause excessive heating and an increased burn rate in SCOGs."; iron filings "act as an accelerant"; when iron is uneven the result is "locally enriched “hot spots” with faster burn rates"; "Systems that have an undersized venting mechanism could fail as a result of pressure runaway."; "The United States Navy uses an open containment system for their SCOGs and this system has been working successfully." — PARTIAL–STRONG (engineering test programme)
- **LA-19** NASA LLIS lesson 1143 (ISS SFOG; page is script-rendered, content seen only as a search-engine extract, NOT quote-verified): reports lot testing and screening of ISS units and a non-flammable containment system after Mir — PRECEDENT (unverified text)
- **LA-28** NASA 2026 (international life-support history): after Mir, Russia worked "to improve the safety of the candles and to develop a fire-resistant screen to help mitigate a fire in case another candle malfunctioned" — PARTIAL
- **LA-15** Haug, Myers, Tanzar 1967 (NASA Tech Brief, chlorate candle): composition percentages are not printed here. The brief reports oxygen of high purity. Candles stay emergency-only. — PARTIAL
- **LA-28** NASA 2026 (international life-support history): one Mir/ISS candle "contains nearly a liter of lithium perchlorate and, when burned, could provide enough oxygen for one crewmember for one day" — PARTIAL
- **LW-01** BVAD Table 4-91 (crop O2 production, g/m²·d at nominal): wheat 56.00, white potato 32.23, sweet potato 41.12, lettuce 7.78 — PARTIAL
- **LW-25** Wheeler 1996 (NASA BPC): 1200+ days, "540 kg of oxygen" from crops in a 20 m² chamber — PARTIAL
- Own arithmetic (SPECULATIVE): 0.895 kg O2/p/d ÷ 56 g/m²·d = ~16 m² wheat per person at BVAD nominal; potato ~28 m²; lettuce ~115 m². (Food file LF-02 cites 11 m² wheat at very high light.) Electrolysis: 2H2O → 2H2 + O2 = 1.007 kg water → 0.895 kg O2 + 0.112 kg H2 per person per day.

###### O2 options compared (synthesis)

| Option | Strength | Weakness | Sealed repair? |
|---|---|---|---|
| Water electrolysis (OGA/Elektron-type) | continuous, uses recycled water | power; H2 handling (explosion); feed-water purity; cell stacks and H2 sensors fail (LA-23, LA-25) | PARTIAL — spares; stack rebuild [S] |
| Chlorate / perchlorate candles | no power; 99+% O2; long storage | fire/explosion if contaminated (oil, latex) or poorly mixed; heat ~600 °C; must vent (LA-18, LA-20) | NO — store only; chemistry possible but dangerous |
| Stored compressed / liquid O2 | instant, simple | finite; pressure-vessel and fire hazard; LOX boil-off | valves/regulators only |
| Photosynthesis (crops, algae) | renewable, also food, also CO2 sink | 16–28 m²/person + light power; slow to recover from crop loss; O2 drift (Bio2) | YES — seeds, but weeks–months |

###### Defaults

| # | Default | Evidence | Label |
|---|---|---|---|
| 1 | MUST have ≥ 3 dissimilar O2 sources: (1) electrolysis N+1, (2) stored O2 for ≥ 90 days at full crew as the bridge, (3) crops sized as supplement. Candles are emergency-only and are not that bridge. No live burn inside the habitat | LA-16, LA-23, Prep 7 | MISSION TIEBREAK — SPECULATIVE (evidence base PARTIAL) |
| 2 | MUST NOT burn a candle inside the habitat. Any emergency store stays sealed, away from oils, greases and latex | LA-16, LA-18, LA-20 | PARTIAL |
| 3 | Do not lot-test by a live burn inside the habitat | LA-19, LA-18 | PRECEDENT / PARTIAL |
| 4 | MUST treat candles as EMERGENCY ONLY; if the routine O2 source keeps tripping, fix it rather than burn candles | LA-20, LA-21 | PARTIAL |
| 5 | MUST have ≥ 2 independent H2 detectors on any electrolyser, with spares; vent H2 outside or to a reactor, never to cabin | LA-23, LA-25 | PARTIAL |
| 6 | SHOULD feed electrolysers with deionised water polished by its own bed; trend conductivity | LA-23, LA-26 | PARTIAL |
<!-- /src -->

<!-- src: life-support-water-air-waste-2026-10-09-air.md L114 | applies: Prep 7 | skip: 0 -->
<a id="src-lsaa-co2"></a>


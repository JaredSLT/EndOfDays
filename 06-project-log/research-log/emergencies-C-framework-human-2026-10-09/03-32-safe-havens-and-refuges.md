# 3.2 Safe havens and refuges
**What happens.** People gather where they feel safe. If that place is not built and tested as a refuge, it can become the place they die.
- Piper Alpha (EC-11): "a large number of men congregated near the galley on the top level of the accommodation. Conditions there were tolerable at first but deteriorated greatly owing to the entry of smoke." "At no stage was there 3 [sic] systematic attempt to lead men to escape from the accommodation. To remain in the accommodation meant certain death." Of 226 aboard, 165 died (plus 2 rescuers).
- Cullen's response (EC-11): "there should be a temporary safe refuge for personnel which should be a central feature of the Safety Case"; it "should be able to provide temporary protection for personnel while" the emergency is "being assessed"; "the acceptance standards for the endurance time and the risk of failure should be specified" (OCR text; see §12 for typo handling).
- ISS (EC-23): "A safe haven is anyplace on board the ISS with appropriate communication and computing resources, access to protective equipment, and has a clear path to the escape vehicle".
- Apollo 13 (EC-12): it was "necessary to use the LM as a 'lifeboat'"; consumables "appeared to be extremely marginal", but "once the LM was powered down to conserve electric power and to generate less heat and thus use less water, the situation improved greatly."
- Mir fire (EC-17): the flame "cut off access to one of the two Soyuz escape vehicles".

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-7 | **MUST** designate ≥2 refuges in different compartments, each with its own air (O₂ + CO₂ removal independent of main power), water, light, communications, first-aid kit, emergency cards and a stated **endurance time** | EC-11, EC-23, EC-12 | PARTIAL ; ≥2 = MISSION TIEBREAK |
| C-DP-8 | **MUST** size refuge endurance for the full population for ≥24 h without outside help, verified by a timed full-population occupancy test before sealing and yearly (*revised P0-32d 2026-10-09: book default ≥72 h at full load — cautious end vs Track A C30-B2; this occupancy test proves it*) | EC-11 ("endurance time" must be specified) | MISSION TIEBREAK (number; cautious end) |
| C-DP-9 | **MUST** post written **refuge-abandonment criteria** inside every refuge (smoke entering, O₂ / CO₂ / CO past the posted limits, heat, pressure falling) and the route to the second refuge | EC-11 | PARTIAL (case) |
| C-DP-10 | **MUST** keep refuges smoke-tight (positive pressure or sealed) and test smoke ingress yearly | EC-11 | PARTIAL |
| C-DP-11 | **SHOULD** keep a powered-down "lifeboat" mode for each life-support loop: the minimum load that keeps people alive, pre-written as a card | EC-12 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L156 | applies: Prep 28; Prep 4 | skip: 0 -->
<a id="src-ec-3-3"></a>

##### 3.3 Defence in depth and the Swiss cheese model
- Reason (EC-01): "Defences, barriers, and safeguards occupy a key position in the system approach"; real layers "are more like slices of Swiss cheese, having many holes"; "Nearly all adverse events involve a combination of these two sets of factors" (active failures + latent conditions); "Latent conditions are the inevitable 'resident pathogens' within the system."
- Texas City (EC-15): "The redundant high level alarm did not activate, and the tower was not equipped with any other level indications or automatic safety devices."
- Piper Alpha (EC-11): "the diesel fire pumps were on manual mode so that> even if they had not een disabled, they would have required manual intervention" (OCR).
- SUBSAFE (EC-10): "Between 1915 and 1963, sixteen submarines were lost due to non-combat causes, an average of one every three years. Since the inception of the SUBSAFE Program in 1963, only one submarine has been lost"; that one "was not a SUBSAFE certified submarine"; reviews found "an unacceptable level of complacency fostered by past success; standards were beginning to be seen as goals vice hard requirements". → **PARTIAL–STRONG** (40-year programme record; before/after, not a trial).
- HRO (EC-01): HROs have a "collective preoccupation with the possibility of failure"; in emergencies "control shifts to the experts on the spot". HRO implementation evidence (EC-09): associated with improved outcomes, "However, the overall strength of evidence is low".
- Perrow caution (EC-08): failures are "inevitable" with "complex versus linear interactions, and tight versus loose coupling".

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-12 | **MUST** protect each top event with ≥2 **independent and dissimilar** barriers (different principle, power feed, location, and maintainer) | EC-01, EC-15, EC-11, EC-12 | PARTIAL |
| C-DP-13 | **MUST** keep automatic protective systems in automatic during occupancy; any switch to manual is logged, time-limited and announced at handover | EC-11 | PARTIAL (case) |
| C-DP-14 | **MUST** treat written safety standards as hard requirements; waivers only by the Revision Board with a written expiry | EC-10 | PARTIAL–STRONG |
| C-DP-15 | **SHOULD** prefer loosely coupled designs (buffers, storage, slack time, manual bypass) over added automatic interlocks where both achieve the barrier | EC-08 | PARTIAL (theory) |
| C-DP-16 | **SHOULD** let the person on the spot with the expertise lead the technical response, with the incident lead keeping overall command | EC-01 | PARTIAL |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L177 | applies: Prep 4 | skip: 0 -->
<a id="src-ec-3-4"></a>

##### 3.4 Alarm design and alarm fatigue
- "Research has demonstrated that 72% to 99% of clinical alarms are false"; "Patient deaths have been attributed to alarm fatigue" (EC-26).
- "A total of 2,558,760 unique alarms occurred in the 31-day study period"; "audible alarm burden of 187/bed/day"; "88.8% of the 12,671 annotated arrhythmia alarms were false positives" (EC-28).
- "Alarm fatigue is a national problem and the number one medical device technology hazard in 2012" (EC-27).
- Milford Haven (EC-25): "In the last 11 minutes before the explosion" "two operators had to recognise, acknowledge and act on 275 alarms." HSE cites the EEMUA guide figure of "no more than ten displayed in the first ten minutes following a major plant upset" (precedent; benchmark only).
- Texas City (EC-15): "Critical alarms and control instrumentation provided false indications that failed to alert the operators".
- Quality-improvement fixes (electrode care, tailored limits) reduced false alarms but "need to be tested in rigorous clinical trials" (EC-26).

**Defaults**
| # | Default | Evidence | Label |
|---|---|---|---|
| C-DP-17 | **MUST** give every alarm a written meaning and a written first response (card); an alarm with no action is removed or made a log entry | EC-26, EC-28, EC-25 | PARTIAL |
| C-DP-18 | **MUST** use ≤3 alarm priorities, with the habitat-wide evacuation / breath alarm unique in sound, light and vibration and never used for anything else | EC-25 (flood); Prep 4 multisensory alarm rule | MISSION TIEBREAK (structure) |
| C-DP-19 | **MUST** audit alarm counts monthly; any alarm that sounds often without action is fixed within 7 days | EC-28, EC-26 | PARTIAL ; intervals = MISSION TIEBREAK |
| C-DP-20 | **MUST** back every critical alarm with a second, dissimilar indication readable by eye (sight glass, handheld meter, pressure gauge) and check the two against each other at each watch | EC-15 | PARTIAL (case) |
| C-DP-21 | **MUST** test every life-safety alarm end-to-end on a schedule and after maintenance | EC-15 | PARTIAL |
| C-DP-22 | **MUST NOT** permanently silence or inhibit a life-safety alarm; temporary inhibits are logged, time-limited and on the handover sheet | EC-26, EC-15 | MISSION TIEBREAK |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09.md L199 | applies: Crisis 25; Prep 22 | skip: 0 -->
<a id="src-ec-3-5"></a>


# From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md) (2)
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


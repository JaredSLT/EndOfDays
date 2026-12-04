# From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md) (2)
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


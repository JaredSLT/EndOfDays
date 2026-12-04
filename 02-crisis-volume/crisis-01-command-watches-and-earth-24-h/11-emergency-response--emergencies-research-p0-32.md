# Emergency response — emergencies research (P0-32)

#### From [`emergencies-C-framework-human-2026-10-09-human-cases.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09-human-cases.md)

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L112 | applies: Crisis 1; Prep 24 | skip: 0 -->
<a id="src-ec-5-4"></a>

##### 5.4 Leadership incapacitation and succession
**What happens.** The lead is injured, killed, absent, or the command post is lost; people wait for orders that never come.
- Piper Alpha (EC-11): "The system for control in the event of a major emergency was rendered almost entirely inoperative"; "At no stage was there 3 [sic] systematic attempt to lead men to escape from the accommodation."
- Shared leadership meta-analysis (EC-46): "overall positive relationship (ρ = .34)" with team effectiveness; "the effects of shared leadership are stronger when the work of team members is more complex" — **STRONG** (meta-analysis, 42 samples; normal work, not emergencies).
- Designated vs emergent leadership in CPR (EB-24, existing) and leadership instructions (EB-23, existing) — reuse, not repeat.
- ISS: crews must be able to act "without assistance from mission control" (EC-23).

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-14 | **MUST** keep a posted succession list ≥3 deep for incident lead, spread across households, shifts and compartments; updated at every roster change | EC-11 | PARTIAL ; depth = MISSION TIEBREAK |
| C-HO-15 | **MUST** use automatic succession: if the lead is silent or unreachable for 5 min in an emergency, the next on the list announces *I have the lead* | EC-11 | MISSION TIEBREAK (timer) |
| C-HO-16 | **MUST** train every adult [E] to act on the card without orders (gather, count, isolate) | EC-23; EC-11 | PARTIAL |
| C-HO-17 | **SHOULD** practise shared leadership in normal work (rotating lead roles) so that leading is familiar | EC-46 | STRONG (general) / PARTIAL (transfer) |
| C-HO-18 | **MUST** keep a second command point (status board + cards + comms) in a different compartment from the first | EC-11 | PARTIAL |
| C-HO-19 | **MUST** include *lead lost* in the twice-yearly compound drill (Part 1 C-CF-10) | EC-11 | MISSION TIEBREAK |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L148 | applies: Prep 24; Crisis 1 | skip: 0 -->
<a id="src-ec-5-6"></a>

##### 5.6 Mutiny, factional breakdown and governance crisis
**What happens.** A group refuses orders or splits; life-support decisions stall.
- Skylab 4 (EC-49): popular "strike" story was false: "no strike or mutiny took place"; the scheduling dispute was solved in "an inflight operations conference", after which "there were no further incidents about the timeline, and the crew's productivity remarkably increased" — PARTIAL (single case; agency history).
- Conflict meta-analyses: "strong and negative correlations between relationship conflict, team performance, and team member satisfaction" (EC-48); "Stable negative relationships were found between relationship and process conflict and group outcomes", while task conflict was not strongly negative (EC-47) — **STRONG** (meta-analyses).
- Biosphere 2 factions (CE-02, existing) — reuse.
- Existing wiki: Crisis 1 Patterns A/B/C; force Pattern A for 72 h + mediation on life-support deadlock (Prep 24) — **not repeated**.

| # | Default | Evidence | Label |
|---|---|---|---|
| C-HO-23 | **MUST** keep life-support watch, rations and medical care outside any dispute: every faction keeps them running (written *neutral services* rule) | Part 1 §3.9; CE-02 | MISSION TIEBREAK |
| C-HO-24 | **MUST** answer workload and schedule complaints at a meeting within 48 h, with the complainers in the room | EC-49 | PARTIAL ; 48 h = MISSION TIEBREAK |
| C-HO-25 | **SHOULD** steer disagreements to the task (what, how) and stop personal (relationship) conflict early via mediation | EC-47, EC-48 | STRONG (association) |
| C-HO-26 | **MUST** route any refusal of orders into the existing Crisis 1 / Prep 24 deadlock rule, not to force, unless life is in immediate danger (Crisis 8) | existing | — (link) |
<!-- /src -->

<!-- src: emergencies-C-framework-human-2026-10-09-human-cases.md L263 | applies: Crisis 1; Crisis 22 | skip: 0 -->
<a id="src-ec-7-3"></a>

##### 7.3 Return to normal operations
- No outcome source found on staged return in closed habitats → MISSION TIEBREAK.
| # | Default | Evidence | Label |
|---|---|---|---|
| C-RC-4 | **MUST** declare return to normal only when: hazard removed and verified by readings, barriers restored and tested, refuge restocked, masks recharged, cards updated or flagged, and the lead and LS watch agree in writing | EC-11 (refuge failure), EC-15 (barrier not tested) | MISSION TIEBREAK |
| C-RC-5 | **MUST** keep a heightened watch (extra readings, 2-person checks) for 72 h after a major event, because second failures and fatigue errors cluster after the event | EC-15 (fatigue), EC-08 | SPECULATIVE |
| C-RC-6 | **SHOULD** give responders rest before routine duties (link Crisis 1 watch limits) | GO-05 (existing) | PARTIAL |
<!-- /src -->

#### From [`emergencies-C-framework-human-2026-10-09.md`](../../06-project-log/research-log/emergencies-C-framework-human-2026-10-09.md)

<!-- src: emergencies-C-framework-human-2026-10-09.md L319 | applies: Crisis 1 | skip: 0 -->
<a id="src-ec-3-10"></a>

##### 3.10 Decision-making when everything is failing
**What happens.** Attention tunnels (EC-29), working memory shrinks, people freeze (EC-33), and the written procedure may not fit (EC-30, EC-29). Experts fall back on recognition (EC-36).

**Process (jot; MISSION TIEBREAK unless labelled):**
1. **Protect the shortest clock** (C-CF-1). Ask aloud: *What kills us first, and how long have we got?*
2. **Buy time before fixing**: move to refuge, isolate, power down to lifeboat mode (EC-12; EC-24).
3. **One lead, one log, one board**: one incident lead (Crisis 0 rule 0), one person keeping the time-stamped decision log, one status board with reserve times.
4. **Split thinking from doing**: lead names a small "plans" pair to work the next-but-one problem while the team works the current one (Apollo 13 ground teams worked consumables and procedures while crew executed, EC-12) — PARTIAL.
5. **Fixed re-assessment beat**: every 15 min in breath-fast tier, every hour in slower tiers (MISSION TIEBREAK).
6. **When no card fits**: say so aloud; use first principles (breath > heat > water > food); prefer reversible actions; record the reason.
7. **Speak-up rule**: anyone may call *STOP — unsafe* and must be heard (CRM, EC-34/EC-35 PARTIAL; just-culture channel already in Crisis 22).

| # | Default | Evidence | Label |
|---|---|---|---|
| C-CF-7 | **MUST** keep a time-stamped decision log and status board from the first minute of any multi-hazard event | EC-14 (lost telemetry made later timing "impossible"); Crisis 26 | PARTIAL |
| C-CF-8 | **SHOULD** assign a two-person planning cell once the immediate threat is contained | EC-12 | PARTIAL |
| C-CF-9 | **SHOULD** re-assess on a fixed beat (15 min breath-fast; 60 min otherwise) | — | MISSION TIEBREAK |
| C-CF-10 | **MUST** drill compound emergencies (two top events at once, plus loss of the lead) ≥2×/year (*P0-32e 2026-10-09: upgrades the Crisis 22 *semiannual full integrated emergency* SHOULD*) | EC-11, EC-12, EC-15 | MISSION TIEBREAK (cadence) |
<!-- /src -->


# Tool / template — quiet hours lighting schedule

- [Tool / template — quiet hours lighting schedule](quiet-hours-lighting-schedule.md#tool--template--quiet-hours-lighting-schedule)
- [Phase 1 — Quiet Hours + Lighting Schedule](quiet-hours-lighting-schedule.md#phase-1--quiet-hours--lighting-schedule)
- [Phase 1 — Quiet Hours + Lighting Schedule (2)](quiet-hours-lighting-schedule.md#phase-1--quiet-hours--lighting-schedule-2)

<a id="tool--template--quiet-hours-lighting-schedule"></a>
<a id="phase-1--quiet-hours--lighting-schedule"></a>
<a id="1-locked-setpoints-brief"></a>
<a id="11-noise--quiet-hours-p0-24"></a>
<a id="12-lighting--circadian-p0-18"></a>
<a id="13-temp--rh-reminder-cross-ref-only--p0-23"></a>
<a id="2-mermaid--24-h-schedule-diagram"></a>
<a id="3-printable-markdown-schedule-table"></a>
<a id="4-zone-notes--crew-sleep-vs-crop-lighting"></a>
<a id="5-must--should--may--enforcement-when-systems-degraded"></a>
<a id="6-source-families-phase-0-28--no-invented-citations"></a>
<a id="7-chapters-that-embed-this-schedule"></a>
<a id="8-door-card-tear-out-text"></a>
<a id="9-uncertainties"></a>

# Tool / template — quiet hours lighting schedule

*Primary chapter: [Prep 11](../01-prep-volume/prep-11-thermal-humidity-noise-lighting-circadian-design.md). Moved verbatim from `research/phase1-quiet-hours-lighting-schedule.md` (2026-10-09 restructure); struck text → [struck-text history](../06-project-log/struck-text-history.md).*

<!-- src: phase1-quiet-hours-lighting-schedule.md L1 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l1"></a>

# Phase 1 — Quiet Hours + Lighting Schedule

| Field | Value |
|---|---|
| **Project** | Closed Habitat Survival Bible |
| **Document** | Phase 1 deliverable 7 — Quiet Hours + circadian lighting schedule |
| **Date** | 2026-10-06 (America/Toronto, EDT) |
| **Authority** | Phase 0 defaults #18, #23, #24; Locked outline P0-18, P0-23, P0-24; Prep Ch. 11; Crisis Ch. 16 |
| **Clock** | Earth calendar + 24-hour habitat local time |
| **Quiet Hours default** | **23:00–07:00** (emergency exceptions loud-and-clear) |
| **Analog strength** | **STRONG** circadian/24 h watch (USN / NPS Crew Endurance); **PARTIAL–STRONG** acoustics (NASA NC-50 + WHO night noise); NASA temperature band is a checklist pending the quoted table, not STRONG; crew RH in this template is 30–60 % |

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L15 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l15"></a>

## 1. Locked setpoints (brief)
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L17 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l17"></a>

### 1.1 Noise / Quiet Hours (P0-24)

| Zone / rule | Target | Binding |
|---|---|---|
| Quiet Hours | **23:00–07:00** habitat local | **MUST** define; emergency exceptions only |
| Sleep continuous | ≤**30 dB(A)** indoor | **SHOULD** protect; engineer if rules fail |
| Night events | Limit events **&gt;45 dB(A)** | **SHOULD** (WHO night noise family) |
| Work zones (voice matters) | Design toward **NC-50**-class continuous | **SHOULD** (NASA acoustics analog) |
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L26 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l26"></a>

### 1.2 Lighting / circadian (P0-18)

| State | Lighting intent | Binding |
|---|---|---|
| Wake / work | Bright, blue-enriched (higher melanopic content) | **SHOULD** |
| Pre-sleep | Dim, warm; avoid bright light in sleep zones | **SHOULD** |
| Sleep / Quiet Hours | Dark or night-safe only; no bright commons spill into berths | **MUST** protect sleep opportunity |
| Habitat clock | Earth **24 h** enforced | **MUST** |
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L35 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l35"></a>

### 1.3 Temp / RH reminder (cross-ref only — P0-23)

| Parameter | Nominal | Notes |
|---|---|---|
| Crew air temp | **18–27 °C** (**64–81 °F**) | NASA-STD-3001 |
| RH | **30–60%** | Prep 11 P0-31k; not the older 25–75 % band |
| Comfort banding | ASHRAE 55 (illustrative ~20–23.5 °C winter / ~22.5–26 °C summer at typical clo/met) | Zone habitat; do not force crops onto human-only setpoints |
| Sleep | Prefer cooler end of comfort; shield drafts/noise | Prep Ch. 11 |

Full thermal design: Prep Ch. 11. This deliverable does not re-litigate HVAC sizing.

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L48 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l48"></a>

## 2. Mermaid — 24 h schedule diagram

```mermaid
gantt
    title Habitat local 24 h — wake / work / pre-sleep / Quiet Hours / lighting
    dateFormat HH:mm
    axisFormat %H:%M

    section Circadian_blocks
    Sleep_Quiet_Hours_dark     :qh1, 00:00, 07:00
    Wake_bright_blue           :wake, 07:00, 11:00
    Work_bright_blue           :work, 11:00, 18:00
    Evening_transition         :eve, 18:00, 21:00
    Pre_sleep_dim_warm         :pre, 21:00, 23:00
    Quiet_Hours_start_dark     :qh2, 23:00, 24:00

    section Noise_policy
    Sleep_protect_leq_30_dBA   :noise1, 00:00, 07:00
    Normal_work_NC50_target    :noise2, 07:00, 23:00
    Sleep_protect_leq_30_dBA_b :noise3, 23:00, 24:00

    section Maintenance_window
    Preferred_noisy_maint      :maint, 09:00, 17:00
```

**State key (for posters):**

| Time (24 h) | Crew state | Lighting | Noise posture |
|---|---|---|---|
| 07:00–18:00 | Wake / work | Bright / blue-enriched | NC-50-class work zones |
| 18:00–21:00 | Evening transition | Begin reducing melanopic content | Avoid starting noisy jobs |
| 21:00–23:00 | Pre-sleep | Dim / warm | Soft activity only |
| 23:00–07:00 | **Quiet Hours / sleep** | Dark / night-safe | ≤30 dB(A) continuous; no &gt;45 dB(A) events except emergency |

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L84 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l84"></a>

## 3. Printable markdown schedule table

*Post at berthing, ops, and commons. Metric primary; imperial where useful.*

| Local time | Block | Lighting | Noise / activity | Temp/RH reminder |
|---|---|---|---|---|
| **07:00** | Wake | Bright ON; blue-enriched commons/work | Quiet Hours end; normal voice OK | Crew 18–27 °C (64–81 °F) is a checklist pending the quoted table, not STRONG; RH 30–60% |
| 07:00–09:00 | Morning work / handoff | Bright / blue-enriched | Watch turnover; drills OK if scheduled | Prefer ASHRAE comfort band if power allows |
| 09:00–12:00 | Peak work | Bright / blue-enriched | **Preferred noisy maintenance window starts** | Crop zones may differ — do not spill into berths |
| 12:00–13:00 | Midday meal / rest | Bright | Voice-normal; protect NC-50 where coordination critical | — |
| 13:00–17:00 | Afternoon work | Bright / blue-enriched | Noisy maintenance OK through ~17:00 | — |
| 17:00–18:00 | Wrap noisy jobs | Still bright | Finish loud work; no new jackhammer-class tasks | — |
| 18:00–21:00 | Evening / social / arts | Transition: reduce blue; moderate level | Soft recreation; sport OK if not structurally loud | Sleep prep: cooler end of comfort later |
| **21:00–23:00** | **Pre-sleep** | **Dim / warm**; no bright spill into berths | Soft only; no elective PA pages | Dim lighting priority over “more work light” |
| **23:00** | **Quiet Hours begin** | Night-safe / dark berths | Continuous ≤**30 dB(A)**; limit events &gt;**45 dB(A)** | Emergency override only |
| 23:00–07:00 | Sleep | Dark; red/low night-safe for watch only | No elective maintenance; watch whispers / headsets | Protect sleep even under surge (Crisis Ch. 1) |
| **07:00** | Quiet Hours end | Return to wake lighting | Resume work noise policy | — |

**Watchstanding note:** Night watches MUST use night-safe lighting at posts without flooding sleep zones. Circadian-aligned watchbills SHOULD preserve a protected sleep opportunity for every person (Prep 11 / Crisis 1).

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L106 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l106"></a>

## 4. Zone notes — crew sleep vs crop lighting

Crew circadian needs and crop photoperiods **will conflict** if forced into one lighting circuit.

| Zone | Lighting rule | Noise rule |
|---|---|---|
| **Crew berths** | Dark during Quiet Hours; no crop-spectrum bleed | ≤30 dB(A) continuous |
| **Crew commons / work** | Bright/blue day; dim/warm pre-sleep | NC-50 where voice matters |
| **Crop bays** | Photoperiod per agronomy — **independent circuits** | Isolate fans/pumps acoustically from berths |
| **Medical / quarantine** | Clinical task lighting; night-safe after hours | Soft doors; protect patient sleep |
| **Watch posts** | Night-safe task lights; hooded | Headset / low-voice discipline in Quiet Hours |

**MUST** zone the habitat so crop “day” does not become crew “night.”  
**SHOULD** schedule crop noisy equipment outside Quiet Hours when biology allows.  
**MAY** use blackout barriers / airlocks between crop and berthing if circuits cannot fully separate.

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L124 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l124"></a>

## 5. MUST / SHOULD / MAY — enforcement when systems degraded

Pointer: **Crisis Ch. 16** (Circadian & quiet-hours enforcement when degraded). Prep Ch. 11 owns design; Crisis Ch. 16 owns fail-soft ops.

| Condition | Rule | Binding |
|---|---|---|
| Power / lighting degraded | Keep Earth **24 h** clock by mechanical/wind-up/marked duty time if needed | **MUST** |
| Quiet Hours | Keep **23:00–07:00**; emergency exceptions **loud-and-clear** on PA/watch log | **MUST** |
| Noisy maintenance | Schedule outside Quiet Hours when possible | **SHOULD** |
| Dim/warm pre-sleep | Preserve even on mid-tier power (lamps, filters, rationed LEDs) | **SHOULD** |
| Sleep ≤30 dB(A) | If machinery cannot comply, engineer fix or relocate sleep — rules alone insufficient | **SHOULD** → escalate to repair priority |
| Bright/blue wake light unavailable | Use brightest available wake cues + outdoor-analog if any; do not abandon 24 h structure | **MAY** technique; **MUST** keep clock |
| Total lighting failure | Night-safe chem lights / marked paths for watch; announce Quiet Hours verbally | **MUST** keep people accounting + watch |
| Conflict with life threat | Life threat stop overrides Quiet Hours (Crisis Ch. 0–2); restore Quiet Hours after | **MUST** |

**Emergency exception script (example):**  
“Quiet Hours override — [hazard] — all hands [action] — time [HH:MM]. Quiet Hours resume when secured.”

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L144 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l144"></a>

# Phase 1 — Quiet Hours + Lighting Schedule (2)
## 6. Source families (Phase 0 §28 — no invented citations)

| Family | Contribution |
|---|---|
| USN / Sub Force circadian lighting practice; NPS Crew Endurance Handbook | 24 h watch alignment; lighting as fatigue countermeasure (**STRONG**) |
| Peer-reviewed submarine circadian lighting intervention (PMC11543615) | Lighting intervention analog (**STRONG**–**PARTIAL**) |
| NASA OCHMO Acoustics / NASA-STD-3001 practice | NC-50-class work acoustics (**PARTIAL–STRONG**) |
| WHO Night Noise Guidelines | Sleep ≤30 dB(A); limit night events &gt;45 dB(A) (**PARTIAL–STRONG**) |
| ASHRAE Standard 55 | Comfort banding cross-ref. This row is a locator. The 30–60 % crew band is P0-31k. The standard’s own humidity limit was not verified from the standard text. |
| NASA-STD-3001 Vol 2 | Temp 18–27 °C is a checklist pending the quoted table, not STRONG; crew RH in this template is 30–60 % |

Prefer durable standard numbers over fragile URLs.

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L159 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l159"></a>

## 7. Chapters that embed this schedule

| Chapter | Use |
|---|---|
| Prep 11 | Design home — Quiet Hours, NC-50, lighting, circadian |
| Prep 4 | Zoning: separate crop vs crew lighting/noise |
| Prep 13 / Crisis 10 | Sleep as MH countermeasure |
| Crisis 1 | Watchbill + circadian protection under surge |
| Crisis 15 | Arts/sport timing vs Quiet Hours |
| **Crisis 16** | Degraded enforcement procedures (primary Crisis home) |
| Crisis 25 | Tear-out Quiet Hours door card / override PA script |

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L173 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l173"></a>

## 8. Door card (tear-out text)

```
QUIET HOURS  23:00–07:00  HABITAT LOCAL
Sleep: ≤30 dB(A) continuous · no elective events >45 dB(A)
Emergency override: loud-and-clear · log time · restore when secured
Pre-sleep 21:00–23:00: dim / warm lighting
Earth 24 h clock remains in force
→ Crisis Ch. 16 if systems degraded
```

---
<!-- /src -->

<!-- src: phase1-quiet-hours-lighting-schedule.md L186 | applies: Prep 11 | skip: 0 -->
<a id="src-phase1-quiet-hours-lighting-schedule-l186"></a>

## 9. Uncertainties

1. Machinery continuous noise may force engineering fixes, not only rules (**PARTIAL** — Prep 11 uncertainty).
2. Shared vs personalized lighting zones = engineering tradeoff (**PARTIAL**).
3. Crop photoperiod vs crew night conflict is habitat-layout specific — zone early.
4. Exact melanopic lux targets vary by fixture; ed.1 states qualitative bright/blue vs dim/warm unless Research Appendix adds measured recipes.

---

*End of Phase 1 deliverable 7 — Quiet Hours + lighting schedule.*
<!-- /src -->

# 3. Decision-tool stub: local SOP fields (blank by design)

*Fill per pathogen/risk class. No values in ed.1 body text. Values only in the local annex, with source cited.*

| # | Field | Content type | Notes |
|---|---|---|---|
| 1 | Risk class | enum: known pathogen / analog-class / unknown terrestrial / unknown external biosphere / goods-only / returning scout / daughter prove-out (Crisis 19.3 list) | Charter fills |
| 2 | Agent ID + evidence basis | text + citation | "Unknown" is a valid entry and forces SPECULATIVE flag |
| 3 | Incubation estimate source | citation; n; distribution; CI | If none: write "none, SPECULATIVE" |
| 4 | Percentile chosen | % | Who chose; date |
| 5 | Acceptable residual leak rate | per 10 000 (or "not quantifiable") | **Value judgment.** Charter-named authority signs |
| 6 | Window (days) | number or "open, review every __ d" | Derived from 3–5; never copied from another agent |
| 7 | Clock-start rule | last exposure / arrival / other | |
| 8 | Cohort reset rule | text | |
| 9 | Monitoring cadence | times per 24 h Earth clock | P0-18 |
| 10 | Test available? | Y/N; type; sens/spec if known; serial schedule | "N" → observation only |
| 11 | Release criteria | checklist | Window + test + authority signature |
| 12 | Extension triggers | checklist | |
| 13 | Max interval between reviews | days | Review MUST happen even if hold continues |
| 14 | Ordering authority | role | Medical/public-health authority (not security) |
| 15 | Independent reviewer | role (not the ordering authority) | Siracusa ¶24-style independent control |
| 16 | Appeal path + response time | text | WHO 2016 Guideline 6 due process |
| 17 | Care provisions checklist | see §4.3 | MUST be resourced before hold begins |
| 18 | Accommodations | disability / chronic meds / child care / belief within seal | Cross-ref disability gap-fill |
| 19 | Communication plan | cohort status board; private updates to quarantined | Anti-stigma; privacy |
| 20 | Step-down rule | evidence needed to shorten/relax | §2.6 |
| 21 | Hotwash link | Crisis 6.5 / Crisis 22 | |
| 22 | SPECULATIVE flag | Y/N | Auto-Y if field 2 or 3 = unknown |

**Worksheet formula stub (III.4 later):** residual risk ≈ P(infected | exposure class) × P(incubation > window | infected). Both terms are inputs; neither has a universal default. (Framing per Lauer 2020 discussion.)

---
<!-- /src -->

<!-- src: phase3-gapfill-pathogen-quarantine-ethics.md L137 | applies: Crisis 6 | skip: 0 -->
<a id="src-phase3-gapfill-pathogen-quarantine-ethics-l137"></a>


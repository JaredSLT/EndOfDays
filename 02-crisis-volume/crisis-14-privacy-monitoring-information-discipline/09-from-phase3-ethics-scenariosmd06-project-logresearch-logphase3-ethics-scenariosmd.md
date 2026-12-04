# From [`phase3-ethics-scenarios.md`](../../06-project-log/research-log/phase3-ethics-scenarios.md)

<!-- src: phase3-ethics-scenarios.md L138 | applies: Crisis 14 | skip: 0 -->
<a id="src-phase3-ethics-scenarios-l138"></a>

##### 3. Emergency privacy override [E/T/S] — *chapters (2026-10-09):* Crisis 14
<!-- /src -->

<!-- src: phase3-ethics-scenarios.md L140 | applies: Crisis 14 | skip: 0 -->
<a id="src-phase3-ethics-scenarios-l140"></a>

###### 3.1 Evidence

| Norm (text read) | Source | Strength |
|---|---|---|
| No "**arbitrary or unlawful** interference" with privacy, family, home or correspondence (Art 17). Art 17 is **not** in the Art 4(2) non-derogable list | ICCPR (ES-05) | **STRONG** |
| Limits must be prescribed, necessary (pressing need, proportionate), and the **least restrictive** means; not arbitrary | Siracusa ¶10–11 (QE-01) | **STRONG** |
| Emergency measures exceptional and **temporary** | GC29 (GV-06) | **STRONG** |
| Health data may be processed to protect **vital interests** where the person is physically or legally **incapable of consent** (Art 9(2)(c)); for **public health**, e.g., serious cross-border threats (Art 9(2)(i)). Vital interests as a lawful basis (Art 6(1)(d)) | GDPR (ES-18, ES-19) | **STRONG** (EU law) / **PARTIAL** (transfer) |
| Vital interest should be used "**only where** the processing cannot be manifestly based on another legal basis". Example: monitoring epidemics | GDPR Recital 46 (ES-20) | **STRONG** |
| WHO 2020 contact-tracing ethics: **time limitation** (temporary; withdrawn when the epidemic ends); **sunset clauses**; **voluntariness** ("Governments should not mandate"); **data minimization**; **transparency**; **independent oversight**; **no sharing with law enforcement or immigration** | WHO, *Ethical considerations to guide the use of digital proximity tracking technologies for COVID-19 contact tracing*, 28 May 2020 (ES-21, ES-22) | **STRONG** |
<!-- /src -->

<!-- src: phase3-ethics-scenarios.md L151 | applies: Crisis 14 | skip: 0 -->
<a id="src-phase3-ethics-scenarios-l151"></a>

###### 3.2 Defaults (P0-14a, ER 2026-10-07; P0-14 kept)

- **Kept:** P0-14 monitor systems, not people; no private-quarters audio/video. No source read authorises continuous in-quarters surveillance, even in an emergency. Least-restrictive and minimization rules point the other way (QE-01, ES-21; **STRONG**).
- **MAY** override privacy in an emergency **only** for:
  - life safety (vital interest of a person unable to consent, e.g., unresponsive behind a locked door); or
  - a declared public-health threat (quarantine contact tracing)

  (GDPR 9(2)(c)/(i), ES-18, ES-20; **STRONG** norm / **PARTIAL** transfer).
- Precedent, not a MUST (ICCPR, GDPR, Siracusa, and similar cites lose MUST and lose STRONG when they are the only basis). A 7-day sunset, if used, is a mission tiebreak. The older list was:
  1. **Declared** by the competent authority (Pattern A / Mission Command), in writing, with the reason.
  2. **Least intrusive** means first: physical welfare check before data search; symptom report before location history.
  3. **Data minimization**: collect only what serves the stated purpose.
  4. **Sunset**: tied to the existing **7-Earth-day field order expiry** (P0-9). Renewal needs a fresh written order. The existing sunset lock fits the WHO "time limitation" norm.
  5. **Firewall**: data gathered under a health / safety override **MUST NOT** be used for discipline, prosecution or entry decisions. WHO bars sharing with law enforcement / immigration; this fits the Crisis 22 just-culture split.
  6. **Transparency + log**: everyone affected is told what was collected and why, once it is safe to do so.
  7. **Oversight**: reviewed by the Revision Board / small-band review substitute. Data **destroyed** at sunset unless retained in the de-identified archive.
- **SHOULD** use voluntary participation for contact tracing first. Make it mandatory only under a declared quarantine order (WHO "should not mandate"; IHR/quarantine process; ES-21, WH-05; **STRONG** / **PARTIAL**: WHO addresses apps, not all tracing).
<!-- /src -->

<!-- src: phase3-ethics-scenarios.md L169 | applies: Crisis 14 | skip: 0 -->
<a id="src-phase3-ethics-scenarios-l169"></a>

###### 3.3 What remains uncertain

- **Compulsory vs voluntary tracing in a sealed band:** WHO's "should not mandate" is about **digital apps** by governments. A small band under quarantine order may need compulsory symptom reporting. Existing quarantine law (IHR / Siracusa) allows least-restrictive compulsion. The exact line is **PARTIAL**.
- **Archive vs destroy:** genealogical / CRVS needs (P0-22) may conflict with destroy-at-sunset. Best-supported rule: de-identify before archive. **PARTIAL.**

---
<!-- /src -->


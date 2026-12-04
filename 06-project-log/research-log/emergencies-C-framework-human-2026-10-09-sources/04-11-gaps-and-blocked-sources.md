# 11. Gaps and blocked sources

**Evidence gaps (no source found or reachable)**
- No comparative outcome trial of FMEA vs HAZOP vs bow-tie vs FTA vs pre-mortem → TB-C1.
- No habitat / closed-community outcome data on refuge sizing, succession timers, two-person rules, return-to-normal criteria → tiebreaks.
- Habitat-wide heat-rejection failure time: no source; must be computed per habitat from thermal mass and load (Crisis 29 / life-support track).
- Massive-bleeding time-to-death: not sourced in this track (stays with Crisis 5).
- Kursk (2000) official report: none found in English → case omitted.
- Salyut 7 (1985) recovery: no primary source searched/reached → omitted.
- Soviet Soyuz 11 commission report: not reached; NASA pages used (EC-21, EC-22).
- Antarctic station incidents: only BBC news for Comandante Ferraz (EC-64); no official Brazilian Navy report reached.
- Run-Hide-Fight and other violent-incident protocols: no outcome evidence; and outside process-level scope → not used.
- Negotiator/decider separation: practice norm, no outcome data found.
- HOBAS primary data: only reached through secondary report (EC-44).
- Psychological first aid: only one RCT in the latest review (EC-54).

**Blocked / unusable sources (record; not worked around)**
| Source | URL | Result | What was used instead |
|---|---|---|---|
| GAO-09-385 (Fogbank) | https://www.gao.gov/assets/gao-09-385.pdf ; https://www.gao.gov/assets/a286696.html | 403 / 403 | NNSA FAQ quoting GAO (EC-52) |
| CERT Common Sense Guide to Mitigating Insider Threats, 7th ed. | dni.gov PDF; insights.sei.cmu.edu PDF | 403 / 404 | 2005 Insider Threat Study (EC-42) |
| USNI Proceedings, Thresher Court of Inquiry article | https://www.usni.org/magazines/proceedings/2021/august/what-did-thresher-disaster-court-inquiry-find | 403 | SUBSAFE testimony (EC-10) |
| NTSB AAR-90/06 (United 232) | https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR9006.pdf | 200 but HTML stub | Predmore NTRS (EC-35) |
| NTSB CAROL recommendation A-89-124 | data.ntsb.gov | JavaScript-only | — |
| NTSB AAR-10/03 (US Airways 1549) mirror | airsafe.com PDF | timeout | FAA Lessons Learned (EC-30) |
| Burian checklist-design paper | humansystems.arc.nasa.gov | TLS error | NASA TM-2005-213462 (EC-29) |
| Cullen report, official HSE PDF | hse.gov.uk | 200 but scanned image, no text | OCR mirror (EC-11) |
| Cullen mirror 2 | diving-rov-specialists.com | TLS error | — |
| Premortem thesis (MTU) | digitalcommons.mtu.edu | 403 | Klein HBR mirror (EC-07) |
| NCBI Bookshelf (HRO; StatPearls hypoxic brain injury) | NBK542883; NBK537310 | 200 but block stubs | VA PDF (EC-09); Ramiro & Kumar (EC-58) |
| Princeton press Perrow page | press.princeton.edu | 403 from box | WebFetch 200 (EC-08) |
| Peel et al. BMJ (no full text in Europe PMC) | PMC2127586 | not used | — |

---

## 12. Quote check

- Method: script `/workspace/ec-src/qcheck.py` (outside the wiki) takes every double-quoted string (≥4 characters) on every line of Parts 1–2 that cites an EC- ID; splits on `…`, `...` and `[sic]`; normalises whitespace, case, curly / cp1252 quote marks, dashes and PDF line-break hyphens; then searches for each segment in the cached text of the EC- sources cited on that line.
- Quotes from existing IDs (GO-, EB-, TD-, CE-, LW-) were **not** added; those rows were only cited.
- Non-source phrases (card wording, examples) were changed to *italics* so that every double-quoted string is a source quote.
- OCR typos in EC-11 kept as `[sic]` (e.g. "there 3 [sic] systematic attempt"). The OCR also shows "> even" and "een disabled" in the fire-pump sentence (Part 1 §3.3); those are printed as they appear in the OCR.
- **Result (run 2026-10-09): see the line appended below.**
- **checked 291 quoted segments; verified 291; unverified 0** across Parts 1–3 (0 unverified = every checked quote found in its cited cached source).

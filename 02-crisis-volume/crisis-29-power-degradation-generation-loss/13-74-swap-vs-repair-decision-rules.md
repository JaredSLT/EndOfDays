# 7.4 Swap vs repair (decision rules)
| Situation | Rule | Evidence | Label |
|---|---|---|---|
| Critical-bus device failed | [T] **MUST** swap the whole module (inverter, controller, contactor) to restore service first, then repair the removed unit offline | LP-05 (long outages = biggest loss) | PARTIAL |
| Inverter repair | [S] **MUST** follow the paper card first: meter, bypass, swap. Firmware reload is not the first step. Component-level PCB repair only once spares are exhausted | LP-05 | PARTIAL |
| Li-ion cell failure | [S] **MUST** replace the whole module; **MUST NOT** open or rebuild Li-ion modules inside the envelope | LP-09, LP-10, LP-17 | PARTIAL |
| Lead-acid low capacity | [T] **SHOULD** equalise and test; **SHOULD NOT** expect desulfation to save badly sulfated cells; move weak banks to low-priority loads | LP-21, LP-20 | PARTIAL |
| Motor failed (winding) | [S] **MAY** rewind if the core is undamaged; a good-practice rewind loses no meaningful efficiency | LP-30 | PARTIAL |
| LED fixture dark | [T] **SHOULD** check and swap the driver first | LP-03 | PARTIAL |
| Wind turbine blade or bearing failure | [T] **SHOULD** park and secure the turbine; repair only in safe weather with fall protection; never run it unbalanced | LP-24 | PARTIAL |
<!-- /src -->

<!-- src: life-support-power-2026-10-09.md L631 | applies: Crisis 29 | skip: 0 -->
<a id="src-lp-7-5"></a>


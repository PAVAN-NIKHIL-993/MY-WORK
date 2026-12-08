# 300 W Bench PSU — Range Extension to 0.1–60 V and LTSpice Verification — Project Report

**Document type:** Publication-grade technical report refined from a complete chat
**Domain:** Linear bench PSU architecture · buck pre-regulator duty limits · 600:1 setpoint span · Vds/Vce servo · LTSpice/ngspice verification
**Source:** User-pasted chat — "Bench-psu-300w60v" (responder: Max)
**Refined:** 2026-12-07

---

## 1. Abstract

This report refines the complete "Bench-psu-300w60v" chat: the analysis and simulation deliverables produced in response to **"if possible i need 0.1v to 60v"** for the 300 W / 60 V isolated bench supply. The work delivered (1) **`docs/10-range-extension-0p1v.md`** — a 228-line addendum proving the buck pre-regulator's rail can fall to **≈1.7 V** (D_min = 100 ns / 4 µs = 2.5 % → 1.75 V at 72 V in) so a 0.1 V output works with margin, while exposing a **defect in the shipped 60 V design**: the LM5116's 450 ns minimum off-time caps duty at **88.75 % → 63.9 V rail**, below the required **66.5 V** — the **LM5146** (100 V, 40 ns on-time, 140 ns off-time → ≈69.5 V) is recommended (D14); (2) a **600:1 setpoint** study with three options (coarse/fine divider + offset-lift injection recommended, D13); (3) bottom-of-range changes — servo negative command (−0.5 V / −2 V rail), the **OVP honest limitation** (63.0 V crowbar protects the bank at 60 V, not 0.1 V), the **accuracy floor** (±(3 mV + drift) at 0.1–0.5 V — not ±0.5 %), and loop verification (`tools/loop_model.py`: f_c 101 Hz, PM 98.6° at 0.1 V/5 A); (4) a **test matrix T10–T15** and a **register of changes** to docs/01–09; and (5) a verified **LTSpice/ngspice deliverable** — `bench_psu_async_bjt.net` (async-BJT low-headroom stage, ≈1.7 V vs ≈6.5 V headroom), `sim_check.py`, `make_schematic.py`, `make_asc.py` (connectivity + equivalence checks, both PASS), and `README.md` — whose simulation regulated **0.095 V/4.76 A** and **60.027 V/5.00 A**, held **2.00 A into a short**, and **caught seven wire-level design errors** (rail-referenced PNP runaway to 517 A, Kelvin-return setpoint, CV-loop deadlock, 38 A sink drive, diode-OR polarity, missing DC feedback paths, 36 dB-low loop measurement). Four decisions (**D13–D16**) await sign-off. Full source files are preserved verbatim in Appendices A–F; flags F1–F11 record every gap.

---

## 2. Aim and Objectives

### 2.1 Aim

To determine whether the 300 W bench PSU can be extended from 3.3–60 V down to **0.1 V** while keeping 60 V at the top — and to prove the extended-range output stage by simulation rather than paper, delivering an openable LTSpice schematic with a verified netlist.

### 2.2 Objectives

1. Answer the three questions the extension forces: rail low-end reach, the 66.5 V rail at 72 V in, and commanding a 600:1 span from a 0–1.215 V tracking input.
2. Correct any defect the check exposes in the existing 60 V design.
3. Specify what changes at the bottom: accuracy, protection, servo range, loop stability, tests.
4. Ship a simulation deliverable (netlist, driver, schematic generator, README) that runs in LTspice and ngspice and is verified — connectivity and equivalence.
5. Register all changes to docs/01–09 and list the decisions awaiting sign-off.

---

## 3. Originating User Question (verbatim)

**Chat title:** "Bench-psu-300w60v"

**User message (verbatim):** "if possible i need 0.1v to 60v"

The chat is an agent working session (responder: **Max**): datasheet web searches, a written addendum (`docs/10-range-extension-0p1v.md`, 228 lines), ngspice installation and verification, the LTSpice deliverable files, iterative debugging of the simulation, schematic/`.asc` generation with self-checks, and a closing summary. The original requirement history stated in docs/10: **3.3–24 V → 3.3–60 V → 0.1–60 V**.

---

## 4. Requirement Statement — Must / Must Not

### 4.1 Must

- Output range **0.1 V to 60 V** (the extension request), 300 W class, 5 A.
- Prove the pre-regulator rail can feed 0.1 V output with headroom, and that the 66.5 V rail is still reachable at 72 V in.
- Provide a setpoint mechanism for a **600:1** span from a controller whose tracking input accepts only **0–1.215 V**.
- Document accuracy, protection, loop stability, and test changes at the bottom of the range.
- Deliver a **verified** LTSpice schematic + netlist (runs in LTspice and ngspice) with an explicit statement of what is and is not modelled.
- Register every change to docs/01–09; list open decisions.

### 4.2 Must Not

- Must **not** drive the controller FB pin below its reference (TI E2E thread 662124 records LM5116 duty-freeze when FB is driven below the reference).
- Must **not** chain the pre-regulator rail command to the actual output (deadlocks the CV loop).
- Must **not** ship the 60 V spec with the LM5116 at 250 kHz (63.9 V < 66.5 V).
- Must **not** lower the 63.0 V crowbar to chase the low range (a 25 V crowbar at 60 V output would be a permanent short-circuit condition).
- Must **not** promise 0.1 V ± 0.5 % on this platform (below the reference-noise floor).

---

## 5. What Actually Changes vs. the 3.3–60 V Design (docs/10 §1, verbatim table)

| Item | 3.3–60 V version | 0.1–60 V extension | Change |
|---|---|---|---|
| Buck switching frequency | 250 kHz | 250 kHz | none |
| Buck controller | LM5116 | LM5146 recommended | D14, §7 |
| Buck inductor 33 µH | works (D 0.136–0.924) | works (D 0.0033–0.924) | none |
| Link capacitor 470 µF/100 V | works | works | none |
| Rail headroom | nominal 6.5 V, floor 6.5 V all range | nominal 6.5 V above ≈3.3 V; floor ≈1.7 V below that | §6 |
| Setpoint mechanism | single divider 23.7 k / 1.0 k, β = 1/24.7 | coarse/fine: two dividers + offset-lift injection | D13, §8 |
| Output divider | 23.7 k / 1.0 k, 0.1 % | coarse 56.2 k / 1.0 k, fine 10 k/2 k trim, 0.1 % | §8 |
| Vds servo offset window | ±(0.5 + 12·RB) ≈ ±1.4 V | must reach −0.2 V (negative) | §9.1 |
| OVP crowbar 63.0 V | protect pass bank | kept — becomes rail-side, not output-side (honest limitation) | §9.2 |
| Output discharge down to 0.1 V | <5 V in <1 s | unchanged | none |
| Loop stability at low V | not evaluated below 3.3 V | verified by tools/loop_model.py at 0.02/0.2/1 Ω | §10 |
| CC loop min resistance | 0.1 Ω (2.4 V min at 24 V range) | 0.02 Ω at 0.1 V | §10 |

"Everything else — mains section, module, filter, shunt, aux rails, thermal, layout, protections P1–P11, commissioning — carries over unchanged. Where this document and docs/01–09 disagree, this document wins, and the disagreement is listed in §6 [of docs/10]." *(→ §11 of this report)*

---

## 6. Rail Reach Analysis — Can the Rail Feed 0.1 V? (docs/10 §2)

### 6.1 The mechanism

The rail is **Vrail = Vout + headroom**, headroom set by the **Vds servo**, which holds the pass MOSFETs out of saturation by subtracting I_load·R_B from its target and comparing that to the rail — not to a fixed number. The servo can therefore command any rail above the pass bank's own minimum, which is set only by the buck's **minimum achievable duty**.

### 6.2 Buck minimum duty (the number, and why it misleads)

LM5116 minimum on-time: **100 ns (typ, VIN = 80 V, C_RAMP = 50 pF)** [LM5116 datasheet SNVS499 Rev. I]. At 250 kHz the period is 4 µs:

```text
D_min = 100 ns / 4 µs = 2.5 %      →  Vrail_min = 0.025 × 72 V ≈ 1.75 V
```

"That is a misleading figure on its own, for two reasons":

1. **The buck does not see 72 V at its input** — it sees the input capacitors (470 µF rail-side) at 72 V, so the switch-node high level is 72 V minus the pass-drop across the buck MOSFETs; at these low currents that is under 0.5 V, so 71.5 V — immaterial.
2. **D_min is pulse-skipping territory.** The controller will not hold 2.5 % duty as a clean PWM waveform; it will skip pulses to average the correct voltage, exactly like a light-load converter. Output ripple grows and the small-signal model in docs/04 §5 stops being valid. "That is acceptable here because at the rail's bottom the post-regulator is doing the work — the preregulator only has to stay below the pass bank's saturation point — but it must be measured, not assumed" (test T10, §10.3).

### 6.3 Practical outcome

- The servo lets the rail fall to **≈1.7 V**; a **0.1 V output works with the full pass bank saturated-down**, dissipating **(1.7 − 0.1) × 5 A ≈ 8 W** through the source-follower pair — "less than at any other operating point. Nothing in the power path is stressed at the bottom of the range — the stress is entirely electrical (loop behaviour, accuracy, and crowbar reach), which is the opposite of the usual intuition and worth stating plainly."
- At 1.7 V rail the buck's forced-off-time constraint is irrelevant (it binds at high duty); the **LM5146's 40 ns t_ON(min)** gives an even lower D_min, so the §7 recommendation "costs nothing at the bottom."
- **Sizing consequence — there is none.** "'With margin' here mean[s] the rail reaches the low end comfortably. It does not mean 0.1 V is as accurate as 60 V" (accuracy: §9.3).

---

## 7. Correction to the 60 V Design — The LM5116 Cannot Reach the 66.5 V Rail (docs/10 §3)

**"This section is not about 0.1 V. It is a defect found while checking the low end."**

### 7.1 The constraint

The LM5116's high-side gate drive forces a **minimum off-time of 450 ns (typ; oscillator equation RT = 1/(284 pF × f_SW) − 450 ns encodes it)** [LM5116 datasheet]. At 250 kHz:

```text
D_max = 1 − 450 ns / 4 µs = 0.8875      →  Vrail_max = 0.8875 × 72 V = 63.9 V
```

The design needs **66.5 V** (60 V output + 6.5 V headroom, docs/04 §5). **63.9 V < 66.5 V.** "The design as documented in docs/01–09 cannot hold regulation at 60 V output with the LM5116 at 250 kHz: the rail droops below the required headroom and the pass bank falls out of saturation, so the output collapses (or oscillates) as it approaches 60 V under load."

### 7.2 Two ways to see how bad it is (verbatim)

1. At 60 V output the required duty is **D = 60.1/72 = 0.835** for the rail, but the servo targets 66.5 V, i.e. **D = 0.924** — above the 0.8875 ceiling with no margin at all.
2. The 6.5 V headroom was chosen so the pass bank stays out of saturation at full load; with only 63.9 V available the bank needs to drop **63.9 − 60 = 3.9 V at 5 A**, i.e. gate drive above Vth by less than the load-induced source rise, so some devices will saturate and the output will not reach 60 V at full current.

### 7.3 Options (in order of engineering cleanliness, verbatim table)

| Option | Change | Verdict |
|---|---|---|
| **LM5146 (recommended)** | 100 V controller, t_ON(min) 40 ns, t_OFF(min) 140 ns, max duty 98–99 % at 100 kHz, 5.5–100 V in, 0.8–60 V out, ±1 % FB, CISPR-oriented | **Adopt.** D_max at 250 kHz = 1 − 140 ns/4 µs = 96.5 % → Vrail_max ≈ 69.5 V at 72 V in, 3.6 V of duty margin |
| Lower f_sw to ~150 kHz | D_max = 1 − 450 ns/6.67 µs = 93.2 % → 67.1 V — only 0.6 V above the 66.5 V target | **Rejected:** margin too thin, and it re-derives every loss and filter number |
| Raise the module voltage to 80 V | D at 66.5 V rail drops to 0.83 → within the 88.75 % ceiling | **Rejected:** needs an 80 V certified module (none exists — docs/01), and 80 V breaks the 100 V MOSFET de-rating comfort |
| Accept 56 V maximum output | Keeps LM5116, drops two MOSFETs of SOA margin | **Rejected:** the user asked for 60 V |

### 7.4 LM5146 is not a pin-for-pin swap — what must be re-derived if D14 is signed off (verbatim list)

- **docs/04 §5.2** — frequency/duty lines: RT ≈ 15.6 kΩ at 250 kHz (LM5146 RT formula differs from LM5116's; recompute), plus the RAMP/feedforward network.
- **docs/04 §5.6, §8** — inductor ripple, I_pk, and the 33 µH/9.7 A inductor requirement at 250 kHz are frequency-driven and unchanged (f_sw stays 250 kHz), but confirm the LM5146's minimum controllable on-time does not force a lower frequency for the filter's sake.
- **docs/04 §6** — CV/CC compensation: LM5146's voltage-mode plant has different gain, so the compensator values (**10 k/967.5 k/470 p/220 p**) are indicative, not final for the LM5146. Voltage-mode brings one benefit: the LC double pole at the rail is damped by the feedforward, so the pass-bank roll-off matters less.
- **docs/06 §C** — the controller page, gate-drive resistors down to the buck FETs, VCC/boot network, and the sense-chain values change.
- **docs/08 Stage 5** — loop-margin tests are re-run against the new compensator.
- **docs/02 §4** — the tracking/servo chain: **LM5146 has no TRACK pin of the same type.** The Vds servo must therefore drive the **FB divider bottom node** rather than a TRACK pin (§8, option i). "This is the single largest schematic difference and it is why the async-BJT/standalone-servo variant in docs/02 §2.6 is worth keeping as the fallback."

**"If D14 is not signed off, the fallback is to keep LM5116 and accept Vout,max ≈ 56 V at full load (or 60 V at reduced current), documented in docs/08 acceptance values. Do not ship the 60 V spec with the LM5116 at 250 kHz."**

---

## 8. Setpoint Mechanism for 0.1 V — Three Real Options (docs/10 §4)

**The problem.** The controller regulates its FB pin to an internal reference **1.215 V (LM5116; LM5146 uses 0.8 V)**. The tracking pin (LM5116) clamps the reference, so Vout = (RB/RA) × V_TRACK only for V_TRACK ≤ 1.215 V. Spanning 0.1–60 V needs **600:1** on the feedback divider. Demanding that a single tracking input cover 600:1 puts the tracking path within 0.2 % of the reference floor at the bottom — at 0.1 V, **one LSB of the trim DAC would be multiplied by 600** — and TI's own support forum records **LM5116 misbehaviour (duty-freeze) when the FB pin is driven below the reference [TI E2E thread 662124]. Do not do this.**

### Option (i) — coarse/fine divider with offset-lift injection (recommended, D13)

```text
Vout ──Rc(56.2k)──┬── Rf(20k trim) ── ▶ FB node
                  │
                 RB(1.0k) to sensed return
                 ▲
            I_lift injected into the FB node via Rl(1 MΩ) from the servo/DAC buffer
```

- Coarse divider sets full range **β_coarse = 1/57.2** (0.1 mA at 60 V, negligible self-heating).
- The fine path lifts the FB node by injecting a small current, so the servo only has to resolve the bottom of the range. The lift current is derived from the **same 2.5 V reference** that sets the servo target, so drift tracks.
- Range-selection rule: below ≈3 V output, inject lift; above, ground the lift node. One analog switch (needs <1 nA leakage or the lift path must be buffered — use a **JFET-input op-amp buffer, not a mechanical switch**, because contact resistance in the lift node becomes an output error).
- **Advantage:** FB stays in the controller's well-behaved region across the whole range; 600:1 is split into ~60:1 electrically and 10:1 by the lift.
- **Cost:** one op-amp, one analog switch, two precision resistors, and a calibration point.

### Option (ii) — keep a fixed ~1.7 V rail floor, pull the output down linearly

Feed the pass bank from the rail at 1.7 V minimum and let the post-regulator produce 0.1 V. Works electrically; needs no new setpoint hardware, but:

- The pass bank drops 1.6 V at up to 5 A = 8 W (fine), but the fault case changes: with 5 A into a hard short at 0.1 V, the preregulator still holds its 1.7 V floor, so the pass bank takes the full **1.7 V × 5 A ≈ 8.5 W for the duration of the OCP timeout**. With the servo able to drive the rail to 0.1 V, that drops to essentially the pass-bank's Rds(on) term.
- Re-derive the SOA at 66.5 V rail / 0.1 V output (docs/04 §5.5) — the servo must now hold 66 V across the bank (it already does at 60 V output); the extra 0.1 V is not the issue, the issue is that the servo must be allowed to drive the rail down 65 V, which needs the servo's negative range extended (§9.1).
- **Verdict:** viable fallback if the coarse/fine hardware is not wanted, at the cost of 8.5 W of continuous post-regulator dissipation at the bottom of the range and a slower recovery from a low-setpoint transient.

### Option (iii) — separate low-range divider/attenuator path

A second divider (β = 1/2.5) switched in below 3 V by a relay or low-leakage analog multiplexer. Cleanest accuracy of the three, ugliest safety case: **a stuck or mis-sequenced range relay means the loop regulates against the wrong divider, so the output can jump to 25× the setpoint.** Needs a hardware interlock (relay position read back into the OVP path). **Verdict:** only if range relays are already part of the design for other reasons.

**Recommendation: Option (i).** For the low range, the servo target must be reachable as **±0.2 V (not ±1.4 V)** around a 0.1 V output; §9.1 handles that. If zero new setpoint hardware is preferred, **Option (ii) is acceptable for a first build** — the 8.5 W cost is real but bounded, and it does not change the pass bank's part selection.

---

## 9. What Changes at the Bottom of the Range (docs/10 §5.1–5.3)

### 9.1 Vds servo must accept a negative command (§5.1)

The servo's job (docs/02 §4) is to hold **Vds(head) = I·R_B + margin**. At 0.1 V output with 5 A and 0.1 Ω ballast, the target is **0.5 V + margin**. Extending the output range down to 0.1 V means the servo's command can be below the divider's natural floor — the summing node must sink as well as source:

- The servo op-amp needs a **negative-going output capability of about −0.5 V (or a small negative rail, −2 V is enough)** — the existing LM5116 TRACK pin cannot go below 0 V, which is another reason §7.4's FB-injection arrangement is needed if the LM5146 is adopted.
- Add a **Schottky clamp** so the servo can never drive the rail below the pass bank's saturation point in a way that fights the CV loop; at 0.1 V the **CV loop must own the rail, not the servo**.
- Test at Stage 5 with the dummy load at 12 Ω and the output set to 0.1 V while watching drain-source of both pass MOSFETs on the scope: neither device should saturate, and the rail should sit between **1.0 and 2.5 V**.

### 9.2 OVP: an honest limitation (§5.2)

The **63.0 V crowbar** (docs/05 §P2) protects the pass bank, which is what it was sized for: Vds,rail − Vds,output + Vout ≤ 75 V. At 0.1 V output, 63.0 V across a saturated pass bank is **outside the 75 V rating — because the crowbar fires on rail voltage, not Vds**. So:

- **Keep the 63.0 V threshold.** It is correct at 60 V output and it is the threshold that protects the bank at 60 V.
- **State the limitation:** at low output voltage the bank's actual Vds is 63 − Vout; at 0.1 V that is **62.9 V, versus a 75 V rated device with a de-rating target of 80 % (i.e. a service target of 60 V)**. A low-setpoint fault therefore already violates the de-rating target before the crowbar fires, so the crowbar is not the protection that saves the bank in that case — **the Vds servo's fast pull-down is, and it must have priority at low output.**
- If the servo's fast path should also be the crowbar's trigger at low output, add a comparator that fires the SCR when **Vds > 62 V (measured rail-to-output, not rail-to-return)** — a one-op-amp addition that closes the gap. **Recommended, not required.**
- **Do not lower the crowbar threshold to chase the low range:** at 60 V output a 25 V crowbar would be a permanent short-circuit condition.

### 9.3 Accuracy at 0.1 V — the honest floor (§5.3)

The output divider is scaled by (RA + RB)/RB, so every downstream error is multiplied by the same factor that takes 0.1 V to the reference. At 0.1 V with a 60:1 divider (after §8's coarse/fine split):

| Term | Value at the converter | Referred to output |
|---|---|---|
| Reference noise (0.1–10 Hz, 0.05 % ≈ 1.25 mV p-p) | 1.25 mV p-p | ≤ 75 mV p-p, worst case, before filtering |
| Reference × divider dynamic error (20 Hz–100 kHz) | 254 µV rms (docs/03 §4) | ÷ 60 → ≈ 4.2 µV rms |
| Amplifier offset (trimmed at 25 °C) | ±150 µV | ±2.5 µV |
| Divider ratio tolerance 0.1 % | — | 0.1 % of reading |
| Shunt + INA240 offset drift (temperature) | ±1 mV/25 °C | 2 mV/A × (temp) → 2–10 mV at the load if uncompensated |

**"The important line is the last one."** At 60 V output, 10 mV of measurement drift is invisible against a 300 W operating point. At 0.1 V / 5 A the output is 0.5 W and the same 10 mV is **20 % of the setpoint**. The loop can be stable and the output clean, but reading accuracy at 0.1 V is limited by the **current-path drift, not the reference**. Practical front-panel statement:

- **0.1–0.5 V:** setpoint accuracy **±(3 mV + drift)**, not ±0.5 %
- **0.5–3 V:** ±(10 mV + drift)
- **3–60 V:** better than ±0.5 % (meets the original spec)

"If the application needs 0.1 V ± 0.5 %, that is a 10 kΩ-range sense-amplifier and offset-compensation problem, not a controller problem — and it belongs to a different instrument class. **Do not promise it on this platform.**"

---

## 10. Loop Stability, CC Loop, and Test Matrix (docs/10 §5.4–5.5)

### 10.1 Loop stability at low output — verified, not assumed (§5.4)

`tools/loop_model.py` evaluates the existing CV compensator at the loads the 0.1 V range demands, with the same plant used everywhere else in the docs:

| Operating point | f_c | PM | GM | Verdict |
|---|---|---|---|---|
| 0.1 V / 0.02 Ω (5 A) | 101 Hz | 98.6° | 22.4 dB | stable, very slow |
| 1.0 V / 0.20 Ω (5 A) | 675 Hz | 97.8° | 13.2 dB | stable |
| 5.0 V / 1.00 Ω (5 A) | 1288 Hz | 67.7° | 10.2 dB | stable |
| 12 V / 12 Ω (baseline) | 1478 Hz | 58.2° | 9.2 dB | stable |

- **No compensator change is needed for stability at the bottom of the range.** Crossover falls to ≈100 Hz at 0.1 V, which sets transient recovery — **a 1 A step at 0.1 V takes ≈2 ms to recover. "That is a specification, not a defect: state it in the manual."** Plotted curves: `tools/output/loop_cv.svg`.
- **CC loop minimum resistance.** The CC loop was designed against R = 0.1 Ω (2.4 V burden at 24 V range). At 0.1 V output, R_load = 20 mΩ at 5 A. The 0.1 Ω case is no longer the worst case but is within 2×; **re-run the CC branch of tools/loop_model.py with R = 0.02 Ω before hardware sign-off** (the script's search window already covers it) and confirm the crossover does not rise above ≈500 Hz. **If it does, raise Cc from 47 n to 68 n.**

### 10.2 Test matrix additions (§5.5, append to docs/08)

| ID | Test | Setup | Accept |
|---|---|---|---|
| T10 | Rail minimum reach | 0.1 V setpoint, 12 Ω dummy, scope on rail | Rail 0.5–2.5 V, no pulse-skipping audible/visible instability, servo not fighting CV |
| T11 | Low-V loop margin | 0.02 Ω load, inject 150 Hz–2 kHz | PM > 60° measured, f_c 80–150 Hz |
| T12 | Accuracy at 0.1 V | 4½-digit meter at terminals, 25 °C | ±3 mV + drift, stated, not implied better |
| T13 | OVP at 0.1 V | Force rail to 63 V with output set to 0.1 V | Crowbar latches, pass bank survives; record actual Vds |
| T14 | Setpoint monotonicity | Sweep 0.1 V → 60 V in 100 steps | No step > 50 mV (i.e. no range-switch discontinuity), no reversal |
| T15 | Pass-bank SOA during low-V short | Short the terminals at 0.1 V setpoint, hold 10 s | Pass bank ≤ 8.5 W, case < 95 °C, no latch-up |

---

## 11. Register of Changes to docs/01–09 (docs/10 §6, verbatim)

| Doc | Section | Change | Type |
|---|---|---|---|
| 02 | §4 (Vds servo) | Servo must accept a negative command; FB-injection replaces TRACK drive under LM5146 | Correction — §9.1 above |
| 02 | §2 | Async-BJT/servo variant promoted from "option" to "recommended for low-headroom builds"; first-build LTSpice reference netlist added | Update — see §2.6 [of docs/02] |
| 04 | §5.2 | D_max check fails for LM5116: t_OFF(min) 450 ns → D_max 88.75 % → Vrail_max 63.9 V, below the 66.5 V target. LM5146 restores 69.5 V | Correction — §7 above |
| 04 | §5.5 (SOA) | Fault case now includes 1.7 V rail / 0.1 V output; pass bank 8.5 W in that corner | Addition |
| 04 | §6 (compensation) | LM5146 is voltage-mode: the 10 k/967.5 k/470 p/220 p values become indicative, re-derive after D14 | Correction if D14 signed |
| 05 | §P2 (OVP) | 63.0 V crowbar protects the bank at 60 V output, not at 0.1 V; add rail-to-output comparator if the bank must be protected at low setpoints | Limitation stated |
| 05 | §P3 (OCP) | Constant-power limit min(5 A, 300 W/Vout) unchanged; low-V floor moves from 2.4 V burden to 0.5 V | Update |
| 06 | §C | Controller page revised for LM5146 (pending D14); add servo negative-rail part | Update |
| 08 | Stages 3, 5 | Add T10–T15 | Addition |
| 09 | §2 | No change — the electrician/engineer split is topology-independent | none |

"Nothing else changes. Mains section, module routes, filter, shunt, aux rails, thermal, layout, enclosure, protections P1, P4–P11, and the whole commissioning sequence are independent of the output range's bottom end."

---

## 12. Decisions Awaiting Sign-Off (docs/10 §7)

| # | Decision | Recommendation |
|---|---|---|
| **D13** | Setpoint mechanism for 600:1 span | Coarse/fine divider with offset-lift injection (§8, Option i); Option (ii) acceptable for a first build with the 8.5 W penalty documented |
| **D14** | Pre-regulator controller | **LM5146** — without it the 60 V design cannot hold its 66.5 V rail (D_max 88.75 %), and it also fixes D_min at the low end |
| **D15** | OVP coverage at low output | Add rail-to-output comparator to the crowbar trigger (§9.2); cheap and closes a real gap |
| **D16** | Async-BJT output stage | Build first as the LTSpice reference (docs/02 §2.6); adopt in hardware only if the low-headroom requirement survives, since it costs the clean 6.5 V headroom baseline |

**Status line (verbatim):** "analysis complete; two decisions awaiting sign-off (D13 sets the setpoint mechanism, D14 chooses the pre-regulator controller). Nothing in docs/01–09 is invalidated except where marked here." The closing summary also carries forward **earlier open items A1–A4 (module route) and the 6.5 V vs low-headroom choice.**

---

## 13. LTSpice / ngspice Simulation Deliverable (tools/ltspice/)

### 13.1 Environment and portability work (from the session)

- **ngspice installed — ngspice 44.2 available**, so the netlist could be genuinely simulated rather than just shipped ("that means I can actually simulate the netlist instead of just handing it over").
- **Portability micro-test** first: both `min`/`max` and `tanh` work in B-sources, and the diode model behaves as predicted — so the shipped deck runs in both ngspice and LTspice.
- **Symbol geometry from the real library:** the LTspice `.asy` files were fetched from `github.com/evenator/LTSpice-Libraries` (`cap.asy`, `isource.asy`, `current.asy`) so pin offsets are taken from the symbol library, not guessed: res/ind pins at (+16,+16) and (+16,+96); cap (+16,0)/(+16,+64); diode (+16,0)[+]/(+16,64)[−]; npn/pnp C (+64,0), B (0,+48), E (+64,+96); voltage/bv + (0,+16), − (0,+96); current + (0,0), − (0,+80).

### 13.2 Files delivered

| File | What it is |
|---|---|
| `bench_psu_async_bjt.asc` | LTspice 24 schematic sheet. Open it, press Run. Carries its own `.param`, `.model`, `.options` and analysis directives. |
| `bench_psu_async_bjt.net` | The same circuit as a netlist (139 lines). Runs in LTspice and ngspice; this is the file the report was produced from. |
| `sim_check.py` | Runs the netlist over the whole output range in ngspice and writes `sim_report.md` (7 cases, 0.1 V → 60 V + short). |
| `sim_report.md` | Measured operating points and loop margins, with what is and is not modelled. |
| `make_asc.py` | Generates the `.asc` from a single data structure and verifies it (connectivity + equivalence). |
| `_asc_roundtrip.cir` | Derived: a netlist regenerated from the drawing, used as the verification. Regenerated on every run; not a source file. |
| `make_schematic.py`, `schematic_async_bjt.svg` | The drawing of this stage for the documents (same node names, grid-locked layout). |
| `README.md` | How to run it, what's modelled, the seven errors it caught, headline results (Appendix F). |

### 13.3 How to run (from README)

- **LTspice 24 (Windows/macOS):** `File ▸ Open → bench_psu_async_bjt.asc → Run`; or open the `.net` directly (plain SPICE except the B behavioural sources, which LTspice defines). Vary the range with `.param`: **VOUT_SET 0.1 … 60, RLOAD = VOUT_SET/5** for a 5 A load, `ILIMIT` for the current limit, **RAIL_MIN for the buck duty floor (1.75 V = LM5116, 0.75 V = LM5146 — docs/10 §3)**.
- **ngspice (any platform):** `ngspice -b -a bench_psu_async_bjt.net` (transient + AC as written); `python3 sim_check.py` (the whole range, writes sim_report.md); `python3 make_asc.py` (regenerate + re-verify the `.asc`).

### 13.4 What the deck models — and what it does not (from README)

**Modelled:** the PNP-driven NPN pass element, the level shifter, the diode-OR arbitration, both control loops with their real type-2 networks and DC feedback resistors, the shunt and sense amplifier, the setpoint referred to the Kelvin return, and a behavioural averaged pre-regulator (**Vrail = Vset + Vce_target + servo trim, floored at the controller's duty limit**).

**Not modelled, deliberately:** the 250 kHz switching — no ripple, no magnetics, no gate drive; the two-stage output LC filter of docs/03 (the deck's `vout` is upstream of it); real op-amps (these have 100 dB gain and a 160 kHz pole), the reference buffer, the opto/isolator, the aux rails, protections P1–P11, thermal drift, SOA and device spread.

**Therefore:** "the DC operating points below are design targets to be confirmed on the bench, not measurements of hardware. The loop margins are indicative: they are this stage carrying the compensator designed for the MOSFET follower version, which is exactly why docs/02 §2.6 requires the compensator to be re-derived for this stage."

---

## 14. Simulation Results

### 14.1 Headline results (README / sim_report.md)

| Setpoint | Load-referred output | I_load | rail | Vce | CV crossover | PM |
|---|---|---|---|---|---|---|
| 0.1 V | 0.095 V | 4.76 A | 2.05 V | 1.67 V | 779 Hz | 111° |
| 1.2 V | 1.196 V | 4.98 A | 3.19 V | 1.70 V | 16.5 kHz | 74° |
| 3.0 V | 2.997 V | 5.00 A | 5.00 V | 1.70 V | 37.9 kHz | 65° |
| 24 V | 24.008 V | 5.00 A | 26.01 V | 1.70 V | 151.5 kHz | 40° |
| 60 V | 60.027 V | 5.00 A | 62.03 V | 1.70 V | 104.7 kHz | 55° |
| 0.1 V into a short, 2 A limit | 0.010 V | 2.00 A held | 1.44 V | 1.31 V | — | — |

*(The schematic's embedded results table additionally marks the 24 V / 40° case **"MARGINAL"**, and shows the half→full step case: 0.120 V, 2.40 A, fc 2.15 kHz, PM 96°, stable.)*

### 14.2 The two findings that matter for the design (verbatim from README)

1. **The stage regulates at both ends of the range, and the current limit holds into a short.**
2. **f_c moves 200× across the range and PM is 40° at 24 V with the follower-era compensator — the compensator must be re-derived for this stage (docs/02 §2.6)**, and the **0.1 V setpoint settles ≈5 mV low**, which is the accuracy floor discussed in docs/10 §5.3.

---

## 15. The Seven Things the Deck Caught That the Paper Design Did Not

Each is a wire-level error found by the simulation misbehaving; each is now a comment in the netlist and a note on the schematic (README):

1. **A ground-referenced amplifier cannot drive the base of a rail-referenced PNP.** The base node has to be pulled down from the rail side. First run: **15.5 V output at 517 A, PNP latched on.** Fix: level shifter **Qs** (+ emitter degeneration **Rse 22 Ω**).
2. **The setpoint must reference the Kelvin return, not the internal ground.** Otherwise the 10 mV/A shunt drop is summed into a tap that is only 4 mV at a 0.1 V setpoint: **the loop regulates to ≈34 mV and the amplifier rails.** The shunt ends up outside the voltage loop.
3. **The pre-regulator must be commanded with an absolute voltage — `rail = Vset + target + servo trim` — never chained to the actual output.** A rail that is a pure follower of the output deadlocks the CV loop: the output can only rise by turning the pass device on harder, and the rail never rises. First version: **every setpoint regulated to ≈0.2 V.**
4. **The sink's base drive must be bounded by a real resistor (Rb_qs 4.7 k).** With an ideal amplifier driving it, the model found a **38 A path through the PNP's emitter–base junction.**
5. **Diode-OR polarity:** the drive node is pulled up and the lowest amplifier output wins, so the diodes' **anodes belong on the drive node**. Drawn the other way the current limit did nothing and **a short ran to 20 A against a 2 A setting.**
6. **Both integrators need a DC feedback path (2.2–4.7 MΩ).** A type-2 network blocks DC, so without this resistor there is **no well-posed DC operating point at all.** It also sets a finite DC gain (**Rdc/R1 ≈ 2200 at 22 MΩ → 0.05 % setpoint droop**) and stops integrator wind-up. Use a **FET-input amplifier**: nanoamps through 22 MΩ is millivolts of offset.
7. **A loop-gain injection source needs an AC return path (Cbrk 1 µF).** Without it the measured |T| came out **36 dB low (0.016 at 1 Hz)** — the classic Bode-measurement trap.

---

## 16. How the .asc Was Verified (no LTspice on hand)

`make_asc.py` does not trust the drawing (README, verbatim substance):

1. **Geometry from the real symbol library** — pin offsets taken from the stock LTspice `.asy` files (listed in §13.1), not assumed. **Every symbol sits at rotation 0**, so no rotation transform can be wrong. Blocks are joined with named net labels (standard LTspice practice).
2. **Connectivity check** — every pin must carry a net label, and two pins landing on one coordinate must carry the same label, otherwise it is a short drawn by accident. "It caught one (the setpoint source placed on the divider's bottom pin) before shipping."
3. **Equivalence check** — a SPICE netlist is regenerated from the drawing and run in ngspice; its operating point must match the independently-written `bench_psu_async_bjt.net` at **24 V / 5 A** (want: v(vout)=24.058, v(vrtn)=0.0500, v(rail)=26.008, v(vce)=1.700, i(vsns)=5.003). "It caught **a servo drawn with unity gain instead of 1e5 — a servo that does not regulate** — and **a behavioural source referencing I(Vsns) while the source was named V4.** Both fixed; the generated netlist is kept as `_asc_roundtrip.cir`." **Result: connectivity PASS, equivalence PASS.**

**What this does not prove:** "that LTspice renders the sheet beautifully, or that the `.asy` symbols on your install are byte-identical. If a symbol name differs in your library, LTspice will say so when it opens the file, and the netlist remains the fallback that runs everywhere."

---

## 17. Features

- Complete range-extension addendum with duty-cycle math at both ends (D_min 2.5 %, D_max 88.75 %) and the datasheet sources (SNVS499 Rev. I; TI E2E 662124).
- The **66.5 V defect found and quantified** in the shipped 60 V design, with four ranked options and a re-derivation checklist for the LM5146 swap.
- **Three evaluated setpoint options** for the 600:1 span with a clear recommendation and safety analysis (range-relay 25× hazard).
- Bottom-of-range honesty: negative servo command, OVP limitation with the de-rating arithmetic, accuracy table with a quotable front-panel spec, loop tables from two independent tools.
- **Test matrix T10–T15** and a **register of changes** mapping every affected section of docs/01–09.
- Verified simulation deliverable: netlist + range driver + schematic generator + `.asc` generator, **LTspice and ngspice**, with connectivity and equivalence self-checks.
- Simulation that **regulates at both range ends**, holds CC into a short, and **found seven real design errors** before hardware.

---

## 18. Advantages

- **Defect-first honesty:** the extension work surfaced a pre-existing 60 V design defect (LM5116 duty ceiling) rather than only documenting the new range.
- **Two independent verification paths:** `tools/loop_model.py` (analytic compensator margins) and the ngspice deck (nonlinear operating points + Bode injection) agree the low end is stable.
- **Verified-by-construction artifacts:** the `.asc` is generated from one data structure and checked two ways, so the picture really is the circuit that was simulated.
- **Decisions are explicit (D13–D16)** with recommendations, fallbacks, and the cost of each fallback (8.5 W, 56 V max, re-derivations).
- **Accuracy claims are bounded:** ±(3 mV + drift) at 0.1–0.5 V instead of an impossible ±0.5 %.
- **Portability:** plain-SPICE netlist runs in LTspice and ngspice; B-source min/max/tanh pre-tested.
- **Change register** prevents silent drift between docs/01–09 and the extension.

---

## 19. Disadvantages and Limitations

- **Simulation only** — no hardware measurements; DC operating points are "design targets to be confirmed on the bench" (F9).
- **Averaged pre-regulator** — no 250 kHz switching, ripple, magnetics, gate drive, or output LC filter in the deck.
- **Ideal amplifiers** (1e5 gain, 160 kHz pole) vs real OPA140-class parts; no junction capacitances, storage time, second breakdown, thermal or spread.
- **Indicative loop margins:** the async-BJT stage carries the follower-era compensator — **40° at 24 V is marginal** and the compensator must be re-derived (docs/02 §2.6).
- **The 60 V design as documented cannot be shipped with the LM5116** at 250 kHz without D14 or the 56 V fallback.
- **0.1 V accuracy floor** is drift-limited (current path), not reference-limited.
- **OVP does not protect the pass bank at low setpoints** unless D15 is adopted.
- **docs/01–09 not present in this chat** — the addendum references them extensively (F2).
- **Open decisions (D13–D16, A1–A4)** — the deliverable is analysis awaiting sign-off, not an approved design (F3).

---

## 20. Precautions

1. **Do not ship the 60 V spec with the LM5116 at 250 kHz** — 63.9 V rail < 66.5 V required; sign off D14 (LM5146) or accept ≈56 V max output.
2. **Never drive the FB/track input below the reference** — TI E2E 662124: LM5116 duty-freeze; do not put the 600:1 span on one tracking input.
3. **Never chain the pre-regulator rail command to the actual output** — deadlock; command absolutely (`rail = Vset + target + servo trim`).
4. **Setpoint must reference the Kelvin return** — otherwise shunt drop swamps a 0.1 V setting (loop regulates ≈34 mV, amplifier rails).
5. **Bound every base drive with a real resistor** (Rb_qs 4.7 k) — ideal drives found a 38 A path.
6. **Diode-OR anodes on the drive node** with the pull-up — reversed polarity disables current limiting (20 A vs 2 A setting).
7. **Both integrators need DC feedback paths** (2.2–4.7 MΩ) or there is no DC operating point; use FET-input amplifiers.
8. **Loop-gain injection needs an AC return** (Cbrk 1 µF) or |T| reads 36 dB low.
9. **Do not lower the 63.0 V crowbar** to chase the low range; add the rail-to-output comparator (D15) instead if low-setpoint bank protection is required.
10. **At 0.1 V the CV loop must own the rail** — servo clamped (Schottky) so it cannot fight the CV loop; watch pass-device Vds on the scope at Stage 5.
11. **Re-run the CC branch at 0.02 Ω before sign-off**; if f_c > ≈500 Hz, raise Cc 47 n → 68 n.

---

## 21. Enhancements, Advancements, and Future-Proofing

### 21.1 Enhancements Directly Implied by the Source

- Sign off **D13–D16** (and the earlier A1–A4 module route / 6.5 V vs low-headroom choice), then execute the docs/01–09 change register (§11).
- Re-derive the LM5146 RT/RAMP network, compensator, controller page, and Stage 5 tests (§7.4).
- Run the T10–T15 test matrix; re-run CC at 0.02 Ω; capture `tools/output/loop_cv.svg` curves into the manual.
- Confirm bench: rail floor ≈1.7 V (T10), 0.1 V settling ≈5 mV low, 24 V PM with the re-derived compensator.

### 21.2 Advancements Represented in the Source

- **Async-BJT low-headroom stage:** ≈1.7 V rail-over-output at 5 A vs ≈6.5 V for the N-MOSFET source follower (decision D16 candidate).
- **Coarse/fine setpoint with offset-lift injection** — splits 600:1 into ~60:1 electrical + 10:1 lift, keeping FB in the controller's well-behaved region.
- **Absolute rail command with feed-forward** — the servo architecture that un-deadlocks the two-stage loop.
- **Self-verifying schematic generation** — geometry from real `.asy` files, connectivity + equivalence round-trip as a shipping gate.

### 21.3 Future-Proofing

- The extension is additive: mains, module, filter, shunt, aux, thermal, layout, P1/P4–P11, commissioning are range-bottom-independent (register shows only 10 touch points).
- RAIL_MIN as a parameter (1.75 V LM5116 / 0.75 V LM5146) makes controller swaps a one-line experiment in the deck.
- The verification harness (sim_check over 7 cases, round-trip equivalence) re-runs automatically after any deck change.
- If the low-headroom requirement survives, D16's stage has a reference netlist, schematic, and measured margins already in hand.

---

## 22. Cost Analysis

The chat contains **no pricing figures** — no component costs, no module costs. The economic content is the engineering trade-offs: LM5146 swap cost = re-derivations (not money); Option (ii)'s penalty = **8.5 W** continuous at the bottom of the range; D16's cost = "the clean 6.5 V headroom baseline." No costs are invented here (F8).

---

## 23. User Questions and Doubts

### 23.1 Asked in the Chat (verbatim)

**Q.** "if possible i need 0.1v to 60v" — can the 300 W / 60 V bench supply be extended down to 0.1 V? (chat titled "Bench-psu-300w60v"; F1)

### 23.2 Questions This Guide Answers

**Q1. Is 0.1 V possible?**
**A.** Yes, with margin: the servo lets the rail fall to ≈1.7 V (D_min 2.5 % → 1.75 V), the pass bank dissipates only ≈8 W there, and the sim regulates 0.095 V at 4.76 A (§6, §14).

**Q2. Did checking the low end break anything in the existing design?**
**A.** Yes — a defect: LM5116 t_OFF(min) 450 ns → D_max 88.75 % → 63.9 V rail < the 66.5 V the 60 V design needs. LM5146 restores ≈69.5 V (D14) (§7).

**Q3. How do you command 600:1 from a 0–1.215 V tracking input?**
**A.** Not on one divider — coarse/fine with offset-lift injection (Option i, D13); FB-below-reference causes duty-freeze (TI E2E 662124) (§8).

**Q4. What is the accuracy at 0.1 V?**
**A.** ±(3 mV + drift) at 0.1–0.5 V — current-path drift-limited; ±0.5 % is not promisable on this platform (§9.3).

**Q5. Is the loop stable at the bottom?**
**A.** Yes — loop_model.py: f_c 101 Hz, PM 98.6°, GM 22.4 dB at 0.1 V/5 A; 1 A step recovers in ≈2 ms (spec, not defect) (§10.1).

**Q6. Does the OVP protect the bank at 0.1 V?**
**A.** Not by itself: the 63.0 V crowbar fires on rail voltage; at 0.1 V the bank sees 62.9 V Vds before it fires. The servo's fast pull-down has priority; a rail-to-output comparator (Vds > 62 V) closes the gap (D15) (§9.2).

**Q7. What does the LTSpice deliverable contain and how was it verified?**
**A.** `.asc` + `.net` + `sim_check.py` + `make_schematic.py` + `make_asc.py` + README; runs in LTspice and ngspice 44.2; the `.asc` passes connectivity and equivalence checks (netlist regenerated from the drawing matches the independent deck at 24 V/5 A) (§13, §16).

**Q8. What did the simulation catch?**
**A.** Seven wire-level errors — the worst: ground-referenced amp driving a rail-referenced PNP base (517 A runaway), Kelvin-return setpoint, CV-loop deadlock from chaining the rail, 38 A sink drive, reversed diode-OR, missing DC feedback paths, 36 dB-low loop measurement (§15).

**Q9. What is still open?**
**A.** D13 setpoint mechanism · D14 LM5146 swap · D15 rail-to-output OVP comparator · D16 async-BJT adoption · plus earlier A1–A4 module route and the 6.5 V vs low-headroom choice (§12).

---

## 24. Open Items, Placeholders, and Contradictions (flags)

| ID | Type | Item | Detail |
|---|---|---|---|
| F1 | Format | Title + one-line request | Chat titled "Bench-psu-300w60v" with the single request "if possible i need 0.1v to 60v"; all other content is the agent's analysis/deliverables. |
| F2 | Missing context | docs/01–09 not in this chat | The addendum and README reference docs/01–09 (§5.2, §5.5, §6, §8, P1–P11…) extensively; those documents are not part of this paste — the change register (§11) is the bridge. |
| F3 | Open decisions | D13–D16 (+ earlier A1–A4) | Status: "analysis complete; two decisions awaiting sign-off"; the deliverable is analysis, not an approved design. |
| F4 | Capture gap | make_schematic.py post-write fixes | The body in Appendix D is the 217-line grid-locked rewrite as captured; two cosmetic fixes followed (a leaked `\\u2192` escape sequence, an arrow crossing a heading) whose exact diffs are not in the paste. |
| F5 | Capture gap | make_asc.py post-write fixes | Appendix E shows the initial body; four verification-driven fixes followed and are described in §16/README: unnamed ground + one pin collision, instance naming V4 → Vsns to match the netlist, and the servo gain unity → 1e5 (a servo that does not regulate). Final file differs accordingly. |
| F6 | Capture gap | sim_check.py debugging | Appendix C shows the body as written; during the session the parser was fixed (two real bugs: parser format + Kelvin-return design) and test loads corrected ("my test loads were wrong, not the circuit"). |
| F7 | Capture gap | netlist comment pass | README states each of the seven errors is "now a comment in the netlist"; the Appendix B capture may predate that final comment pass. |
| F8 | Scope note | No cost data | No prices appear in the chat; §22 records this rather than inventing figures. |
| F9 | Evidence level | Simulation, not hardware | "Design targets to be confirmed on the bench"; idealised amplifiers, averaged pre-regulator, no thermal/SOA/device spread. |
| F10 | Missing artifact | schematic_async_bjt.svg / PNGs | The SVG (and the review iterations schem.png … schemA.png) are outputs of make_schematic.py; only the generator script appears in the paste, not the drawing bytes. |
| F11 | Source note | Datasheet figures via web search | LM5116 (SNVS499 Rev. I: 100 ns min on-time, 450 ns min off-time, RT = 1/(284 pF × f_SW) − 450 ns) and LM5146 (40/140 ns, 98–99 % max duty @100 kHz) figures were retrieved by web search during the chat; TI E2E thread 662124 cited for FB-below-reference duty-freeze. Search pages are not archived in the paste. |

---

## 25. Appendix A — `docs/10-range-extension-0p1v.md` (verbatim)

```markdown
# 10 — Range extension to 0.1–60 V, and the duty-cycle correction it exposes

Status: analysis complete; two decisions awaiting sign-off (D13 sets the setpoint mechanism, D14 chooses the pre-regulator controller). Nothing in docs/01–09 is invalidated except where marked here.

Why this document exists. The original requirement was 3.3–24 V, then 3.3–60 V, then the request arrived for 0.1–60 V. Extending the bottom of the range is not a divider tweak: it forces three questions the earlier documents never had to answer —

Can the buck pre-regulator reach a rail low enough to feed 0.1 V output? (Yes — see §2.)
Can the buck pre-regulator still reach the 66.5 V rail at 72 V in with the current controller? (No. See §3 — this is a defect in the 60 V design as it stands, not just a low-range problem.)
How is a 600:1 output span commanded from a controller whose tracking input accepts only 0–1.215 V? (§4.)
Then §5 covers what changes at the bottom in terms of accuracy, protection and test.

## 1. What actually changes vs. the 3.3–60 V design

| Item | 3.3–60 V version | 0.1–60 V extension | Change |
|---|---|---|---|
| Buck switching frequency | 250 kHz | 250 kHz | none |
| Buck controller | LM5116 | LM5146 recommended | D14, §3 |
| Buck inductor 33 µH | works (D 0.136–0.924) | works (D 0.0033–0.924) | none |
| Link capacitor 470 µF/100 V | works | works | none |
| Rail headroom | nominal 6.5 V, floor 6.5 V all range | nominal 6.5 V above ≈3.3 V; floor ≈1.7 V below that | §2 |
| Setpoint mechanism | single divider 23.7 k / 1.0 k, β = 1/24.7 | coarse/fine: two dividers + offset-lift injection | D13, §4 |
| Output divider | 23.7 k / 1.0 k, 0.1 % | coarse 56.2 k / 1.0 k, fine 10 k/2 k trim, 0.1 % | §4 |
| Vds servo offset window | ±(0.5 + 12·RB) ≈ ±1.4 V | must reach −0.2 V (negative) | §5.1 |
| OVP crowbar 63.0 V | protect pass bank | kept — becomes rail-side, not output-side (honest limitation) | §5.2 |
| Output discharge down to 0.1 V | <5 V in <1 s | unchanged | none |
| Loop stability at low V | not evaluated below 3.3 V | verified by tools/loop_model.py at 0.02/0.2/1 Ω | §5.4 |
| CC loop min resistance | 0.1 Ω (2.4 V min at 24 V range) | 0.02 Ω at 0.1 V | §5.4 |

Everything else — mains section, module, filter, shunt, aux rails, thermal, layout, protections P1–P11, commissioning — carries over unchanged. Where this document and docs/01–09 disagree, this document wins, and the disagreement is listed in §6.

## 2. Can the rail reach 0.1 V + headroom? Yes — and the useful number is not the one you would guess

The rail is Vrail = Vout + headroom, headroom set by the Vds servo. The servo holds the pass MOSFETs out of saturation by subtracting I_load·R_B from its target and comparing that to the rail, not to a fixed number. So the servo can command any rail above the pass-bank's own minimum, which is set only by the buck's minimum achievable duty.

Buck minimum duty. The LM5116's minimum on-time is 100 ns (typ, VIN = 80 V, C_RAMP = 50 pF) [LM5116 datasheet SNVS499 Rev. I]. At 250 kHz the period is 4 µs, so:

    D_min = 100 ns / 4 µs = 2.5 %      →  Vrail_min = 0.025 × 72 V ≈ 1.75 V

That is a misleading figure on its own, for two reasons:

The buck does not see 72 V at its input. It sees the input capacitors (470 µF rail-side) sitting at 72 V, so the switch-node high level is 72 V minus the pass-drop across the buck MOSFETs; at these low currents that is under 0.5 V, so 71.5 V — immaterial.
D_min is pulse-skipping territory. The controller will not hold 2.5 % duty as a clean PWM waveform; it will skip pulses to average the correct voltage, exactly like a light-load converter. Output ripple grows and the small-signal model in docs/04 §5 stops being valid. That is acceptable here because at the rail's bottom the post-regulator is doing the work — the preregulator only has to stay below the pass bank's saturation point — but it must be measured, not assumed (§5.4, test T10).
Practical outcome for the user: the servo lets the rail fall to ≈1.7 V, and a 0.1 V output works with the full pass bank saturated-down, dissipating (1.7 − 0.1) × 5 A ≈ 8 W through the source-follower pair. That is less than at any other operating point. Nothing in the power path is stressed at the bottom of the range — the stress is entirely electrical (loop behaviour, accuracy, and crowbar reach), which is the opposite of the usual intuition and worth stating plainly.

But: at 1.7 V rail the buck's forced-off-time constraint is irrelevant (that binds at high duty) and the LM5146's 40 ns t_ON(min) gives an even lower D_min, so the LM5146 recommendation in §3 costs nothing at the bottom.

Sizing consequence — there is none. The user's instinct to ask "is 0.1 V possible?" is right, and the answer is yes with margin; the words "with margin" here mean the rail reaches the low end comfortably. It does not mean 0.1 V is as accurate as 60 V — see §5.3, which is the honest limitation of this extension.

## 3. Correction to the 60 V design: the LM5116 cannot reach the 66.5 V rail

This section is not about 0.1 V. It is a defect found while checking the low end.

The constraint. The LM5116's high-side gate drive forces a minimum off-time of 450 ns (typ; oscillator equation RT = 1/(284 pF × f_SW) − 450 ns encodes it) [LM5116 datasheet]. At 250 kHz:

    D_max = 1 − 450 ns / 4 µs = 0.8875      →  Vrail_max = 0.8875 × 72 V = 63.9 V

The design needs 66.5 V (60 V output + 6.5 V headroom, docs/04 §5). 63.9 V < 66.5 V. The design as documented in docs/01–09 cannot hold regulation at 60 V output with the LM5116 at 250 kHz: the rail droops below the required headroom and the pass bank falls out of saturation, so the output collapses (or oscillates) as it approaches 60 V under load.

Two ways to see how bad it is:

At 60 V output the required duty is D = 60.1/72 = 0.835 for the rail, but the servo targets 66.5 V, i.e. D = 0.924 — above the 0.8875 ceiling with no margin at all.
The 6.5 V headroom was chosen so the pass bank stays out of saturation at full load; with only 63.9 V available the bank needs to drop 63.9 − 60 = 3.9 V at 5 A, i.e. gate drive above Vth by less than the load-induced source rise, so some devices will saturate and the output will not reach 60 V at full current.

Options, in order of engineering cleanliness:

| Option | Change | Verdict |
|---|---|---|
| LM5146 (recommended) | 100 V controller, t_ON(min) 40 ns, t_OFF(min) 140 ns, max duty 98–99 % at 100 kHz, 5.5–100 V in, 0.8–60 V out, ±1 % FB, CISPR-oriented | Adopt. D_max at 250 kHz = 1 − 140 ns/4 µs = 96.5 % → Vrail_max ≈ 69.5 V at 72 V in, 3.6 V of duty margin |
| Lower f_sw to ~150 kHz | D_max = 1 − 450 ns/6.67 µs = 93.2 % → 67.1 V — only 0.6 V above the 66.5 V target | Rejected: margin too thin, and it re-derives every loss and filter number |
| Raise the module voltage to 80 V | D at 66.5 V rail drops to 0.83 → within the 88.75 % ceiling | Rejected: needs an 80 V certified module (none exists — docs/01), and 80 V breaks the 100 V MOSFET de-rating comfort |
| Accept 56 V maximum output | Keeps LM5116, drops two MOSFETs of SOA margin | Rejected: the user asked for 60 V |

LM5146 is not a pin-for-pin swap with the LM5116 — it is voltage-mode with line feedforward (different RAMP/sense network), different compensation (its own error amp is not the same), and its current limit is set differently. What is affected and must be re-derived if D14 is signed off:

docs/04 §5.2 — frequency/duty lines: RT ≈ 15.6 kΩ at 250 kHz (LM5146 RT formula differs from LM5116's; recompute), plus the RAMP/feedforward network.
docs/04 §5.6, §8 — inductor ripple, I_pk, and the 33 µH/9.7 A inductor requirement at 250 kHz are frequency-driven and unchanged (f_sw stays 250 kHz), but confirm the LM5146's minimum controllable on-time does not force a lower frequency for the filter's sake.
docs/04 §6 — CV/CC compensation: LM5146's voltage-mode plant has different gain, so the compensator values (10 k/967.5 k/470 p/220 p) are indicative, not final for the LM5146. Voltage-mode brings one benefit: the LC double pole at the rail is damped by the feedforward, so the pass-bank roll-off matters less.
docs/06 §C — the controller page, gate-drive resistors down to the buck FETs, VCC/boot network, and the sense-chain values change.
docs/08 Stage 5 — loop-margin tests are re-run against the new compensator.
docs/02 §4 — the tracking/servo chain: LM5146 has no TRACK pin of the same type. The Vds servo must therefore drive the FB divider bottom node rather than a TRACK pin (see §4.3). This is the single largest schematic difference and it is why the async-BJT/standalone-servo variant in docs/02 §2.6 is worth keeping as the fallback.

If D14 is not signed off, the fallback is to keep LM5116 and accept Vout,max ≈ 56 V at full load (or 60 V at reduced current), documented in docs/08 acceptance values. Do not ship the 60 V spec with the LM5116 at 250 kHz.

## 4. Setpoint mechanism for 0.1 V — three real options

The controller regulates its FB pin to an internal reference 1.215 V (LM5116; LM5146 uses 0.8 V). The tracking pin (LM5116) clamps the reference, so Vout = (RB/RA) × V_TRACK only for V_TRACK ≤ 1.215 V. Spanning 0.1–60 V needs 600:1 on the feedback divider. Demanding that a single tracking input cover 600:1 puts the tracking path within 0.2 % of the reference floor at the bottom of the range — at 0.1 V, one LSB of the trim DAC would be multiplied by 600 — and TI's own support forum records LM5116 misbehaviour (duty-freeze) when the FB pin is driven below the reference [TI E2E thread 662124]. Do not do this.

Option (i) — coarse/fine divider with offset-lift injection (recommended, D13).

    Vout ──Rc(56.2k)──┬── Rf(20k trim) ── ▶ FB node
                      │
                     RB(1.0k) to sensed return
                     ▲
                I_lift injected into the FB node via Rl(1 MΩ) from the servo/DAC buffer

Coarse divider sets full range β_coarse = 1/57.2 (0.1 mA at 60 V, negligible self-heating).
The fine path lifts the FB node by injecting a small current, so the servo only has to resolve the bottom of the range. The lift current is derived from the same 2.5 V reference that sets the servo target, so drift tracks.
Range-selection rule: below ≈3 V output, inject lift; above, ground the lift node. One analog switch (needs <1 nA leakage or the lift path must be buffered — use a JFET-input op-amp buffer, not a mechanical switch, because contact resistance in the lift node becomes an output error).
Advantage: FB stays in the controller's well-behaved region across the whole range; 600:1 is split into ~60:1 electrically and 10:1 by the lift.
Cost: one op-amp, one analog switch, two precision resistors, and a calibration point.

Option (ii) — keep a fixed ~1.7 V rail floor, pull the output down linearly.

Feed the pass bank from the rail at 1.7 V minimum and let the post-regulator produce 0.1 V. This works electrically (the servo can command the rail to nearly zero) and needs no new setpoint hardware, but:

The pass bank then drops 1.6 V at up to 5 A = 8 W, which is fine, but the fault case changes: with 5 A into a hard short at 0.1 V, the preregulator still holds its 1.7 V floor, so the pass bank takes the full 1.7 V × 5 A ≈ 8.5 W for the duration of the OCP timeout. With the servo able to drive the rail to 0.1 V, that drops to essentially the pass-bank's Rds(on) term.
Re-derive the SOA at 66.5 V rail / 0.1 V output (docs/04 §5.5) — the servo must now hold 66 V across the bank, which it already does at 60 V output; the extra 0.1 V is not the issue, the issue is that the servo must be allowed to drive the rail down 65 V, which needs the servo's negative range extended (§5.1).
Verdict: viable fallback if the coarse/fine hardware is not wanted, at the cost of 8.5 W of continuous post-regulator dissipation at the bottom of the range and a slower recovery from a low-setpoint transient.

Option (iii) — separate low-range divider/attenuator path.

A second divider (β = 1/2.5) switched in below 3 V by a relay or low-leakage analog multiplexer. Cleanest accuracy of the three, ugliest safety case: a stuck or mis-sequenced range relay means the loop regulates against the wrong divider, so the output can jump to 25× the setpoint. Needs a hardware interlock (relay position read back into the OVP path). Verdict: only if range relays are already part of the design for other reasons.

Recommendation: Option (i). For the low range, the servo target must be reachable as ±0.2 V (not ±1.4 V) around a 0.1 V output; §5.1 handles that. If you prefer zero new setpoint hardware, Option (ii) is acceptable for a first build — the 8.5 W cost is real but bounded, and it does not change the pass bank's part selection.

## 5. What changes at the bottom of the range

### 5.1 Vds servo must accept a negative command

The servo's job (docs/02 §4) is to hold Vds(head) = I·R_B + margin. At 0.1 V output with 5 A and 0.1 Ω ballast, the target is 0.5 V + margin. The servo compares this against the rail through the same summing network that sets the rail's setpoint; extending the output range down to 0.1 V means the servo's command can now be below the divider's natural floor, i.e. the summing node must sink as well as source. Concretely:

The servo op-amp needs a negative-going output capability of about −0.5 V (or a small negative rail, −2 V is enough) — the existing LM5116 TRACK pin cannot go below 0 V, which is another reason §4.3's FB-injection arrangement is needed if the LM5146 is adopted.
Add a Schottky clamp so the servo can never drive the rail below the pass bank's saturation point in a way that fights the CV loop; at 0.1 V the CV loop must own the rail, not the servo.
Test it at Stage 5 with the dummy load at 12 Ω and the output set to 0.1 V while watching drain-source of both pass MOSFETs on the scope: neither device should saturate, and the rail should sit between 1.0 and 2.5 V.

### 5.2 OVP: an honest limitation

The 63.0 V crowbar (docs/05 §P2) protects the pass bank, which is what it was sized for: Vds,rail − Vds,output + Vout ≤ 75 V. At 0.1 V output, 63.0 V across a saturated pass bank is outside the 75 V rating — because the crowbar fires on rail voltage, not Vds. So:

Keep the 63.0 V threshold. It is correct at 60 V output and it is the threshold that protects the bank at 60 V.
State the limitation: at low output voltage the bank's actual Vds is 63 − Vout; at 0.1 V that is 62.9 V, versus a 75 V rated device with a de-rating target of 80 % (i.e. a service target of 60 V). A low-setpoint fault therefore already violates the de-rating target before the crowbar fires, so the crowbar is not the protection that saves the bank in that case — the Vds servo's fast pull-down is, and it must have priority at low output.
If the user wants the servo's fast path to also be the crowbar's trigger at low output, add a comparator that fires the SCR when Vds > 62 V (measured rail-to-output, not rail-to-return). That is a one-op-amp addition and it closes the gap. Recommended, not required.
Do not lower the crowbar threshold to chase the low range: at 60 V output a 25 V crowbar would be a permanent short-circuit condition.

### 5.3 Accuracy at 0.1 V — the honest floor

The output divider is scaled by (RA + RB)/RB, so every downstream error is multiplied by the same factor that takes 0.1 V to the reference. At 0.1 V with a 60:1 divider (after §4's coarse/fine split):

| Term | Value at the converter | Referred to output |
|---|---|---|
| Reference noise (0.1–10 Hz, 0.05 % ≈ 1.25 mV p-p) | 1.25 mV p-p | ≤ 75 mV p-p, worst case, before filtering |
| Reference × divider dynamic error (20 Hz–100 kHz) | 254 µV rms (docs/03 §4) | ÷ 60 → ≈ 4.2 µV rms |
| Amplifier offset (trimmed at 25 °C) | ±150 µV | ±2.5 µV |
| Divider ratio tolerance 0.1 % | — | 0.1 % of reading |
| Shunt + INA240 offset drift (temperature) | ±1 mV/25 °C | 2 mV/A × (temp) → 2–10 mV at the load if uncompensated |

The important line is the last one. At 60 V output, 10 mV of measurement drift is invisible against a 300 W operating point. At 0.1 V / 5 A the output is 0.5 W and the same 10 mV is 20 % of the setpoint. The loop can be stable and the output can be clean, but the reading accuracy at 0.1 V is limited by the current-path drift, not by the reference. Practical statement for the front panel:

0.1–0.5 V: setpoint accuracy ±(3 mV + drift), not ±0.5 %
0.5–3 V: ±(10 mV + drift)
3–60 V: better than ±0.5 % (meets the original spec)
If the application needs 0.1 V ± 0.5 %, that is a 10 kΩ-range sense-amplifier and offset-compensation problem, not a controller problem — and it belongs to a different instrument class. Do not promise it on this platform.

### 5.4 Loop stability at low output — verified, not assumed

tools/loop_model.py now evaluates the existing CV compensator at the loads the 0.1 V range demands, with the same plant used everywhere else in the docs:

| Operating point | f_c | PM | GM | Verdict |
|---|---|---|---|---|
| 0.1 V / 0.02 Ω (5 A) | 101 Hz | 98.6° | 22.4 dB | stable, very slow |
| 1.0 V / 0.20 Ω (5 A) | 675 Hz | 97.8° | 13.2 dB | stable |
| 5.0 V / 1.00 Ω (5 A) | 1288 Hz | 67.7° | 10.2 dB | stable |
| 12 V / 12 Ω (baseline) | 1478 Hz | 58.2° | 9.2 dB | stable |

No compensator change is needed for stability at the bottom of the range. The crossover falls to ≈100 Hz at 0.1 V, which sets transient recovery — a 1 A step at 0.1 V takes ≈2 ms to recover. That is a specification, not a defect: state it in the manual. The plotted curves are in tools/output/loop_cv.svg.

CC loop minimum resistance. The CC loop was designed against R = 0.1 Ω (2.4 V burden at 24 V range). At 0.1 V output, R_load = 20 mΩ at 5 A. The 0.1 Ω case is therefore no longer the worst case, but it is within 2×; re-run the CC branch of tools/loop_model.py with R = 0.02 Ω before hardware sign-off (the script's search window already covers it) and confirm the crossover does not rise above ≈500 Hz. If it does, raise Cc from 47 n to 68 n.

### 5.5 Test matrix additions (append to docs/08)

| ID | Test | Setup | Accept |
|---|---|---|---|
| T10 | Rail minimum reach | 0.1 V setpoint, 12 Ω dummy, scope on rail | Rail 0.5–2.5 V, no pulse-skipping audible/visible instability, servo not fighting CV |
| T11 | Low-V loop margin | 0.02 Ω load, inject 150 Hz–2 kHz | PM > 60° measured, f_c 80–150 Hz |
| T12 | Accuracy at 0.1 V | 4½-digit meter at terminals, 25 °C | ±3 mV + drift, stated, not implied better |
| T13 | OVP at 0.1 V | Force rail to 63 V with output set to 0.1 V | Crowbar latches, pass bank survives; record actual Vds |
| T14 | Setpoint monotonicity | Sweep 0.1 V → 60 V in 100 steps | No step > 50 mV (i.e. no range-switch discontinuity), no reversal |
| T15 | Pass-bank SOA during low-V short | Short the terminals at 0.1 V setpoint, hold 10 s | Pass bank ≤ 8.5 W, case < 95 °C, no latch-up |

## 6. Register of changes to docs/01–09

| Doc | Section | Change | Type |
|---|---|---|---|
| 02 | §4 (Vds servo) | Servo must accept a negative command; FB-injection replaces TRACK drive under LM5146 | Correction — §5.1 above |
| 02 | §2 | Async-BJT/servo variant promoted from "option" to "recommended for low-headroom builds"; first-build LTSpice reference netlist added | Update — see §2.6 |
| 04 | §5.2 | D_max check fails for LM5116: t_OFF(min) 450 ns → D_max 88.75 % → Vrail_max 63.9 V, below the 66.5 V target. LM5146 restores 69.5 V | Correction — §3 above |
| 04 | §5.5 (SOA) | Fault case now includes 1.7 V rail / 0.1 V output; pass bank 8.5 W in that corner | Addition |
| 04 | §6 (compensation) | LM5146 is voltage-mode: the 10 k/967.5 k/470 p/220 p values become indicative, re-derive after D14 | Correction if D14 signed |
| 05 | §P2 (OVP) | 63.0 V crowbar protects the bank at 60 V output, not at 0.1 V; add rail-to-output comparator if the bank must be protected at low setpoints | Limitation stated |
| 05 | §P3 (OCP) | Constant-power limit min(5 A, 300 W/Vout) unchanged; low-V floor moves from 2.4 V burden to 0.5 V | Update |
| 06 | §C | Controller page revised for LM5146 (pending D14); add servo negative-rail part | Update |
| 08 | Stages 3, 5 | Add T10–T15 | Addition |
| 09 | §2 | No change — the electrician/engineer split is topology-independent | none |

Nothing else changes. Mains section, module routes, filter, shunt, aux rails, thermal, layout, enclosure, protections P1, P4–P11, and the whole commissioning sequence are independent of the output range's bottom end.

## 7. Decisions needed

| # | Decision | Recommendation |
|---|---|---|
| D13 | Setpoint mechanism for 600:1 span | Coarse/fine divider with offset-lift injection (§4, Option i); Option (ii) acceptable for a first build with the 8.5 W penalty documented |
| D14 | Pre-regulator controller | LM5146 — without it the 60 V design cannot hold its 66.5 V rail (D_max 88.75 %), and it also fixes D_min at the low end |
| D15 | OVP coverage at low output | Add rail-to-output comparator to the crowbar trigger (§5.2); cheap and closes a real gap |
| D16 | Async-BJT output stage | Build first as the LTSpice reference (docs/02 §2.6); adopt in hardware only if the low-headroom requirement survives, since it costs the clean 6.5 V headroom baseline |
```

---

## 26. Appendix B — `tools/ltspice/bench_psu_async_bjt.net` (verbatim)

```spice
* ============================================================================
*  300 W isolated bench supply - ASYNC-BJT OUTPUT-STAGE REFERENCE MODEL
*  (low-headroom variant of the source-follower pass bank, docs/02 section 2.6,
*  used by the 0.1-60 V range extension, docs/10 sections 2 and 4)
*
*  Runs in LTspice (File > Open > this .net, then Run) and in ngspice
*  (ngspice -b -a -r out.raw bench_psu_async_bjt.net).
*
*  WHAT THIS MODELS
*    - the NPN pass element driven by a PNP base-current source (the async-BJT
*      stage that needs only ~2.2 V of rail-over-output headroom at 5 A,
*      versus ~6.5 V for the N-MOSFET source follower)
*    - the Vce servo that steers the pre-regulator rail: rail = Vout + Vce_target
*    - the CV error amplifier with the REAL type-2 network (R1/Cc/Rc/Cp from
*      docs/02 section 3) and the CC error amplifier with the real network
*    - the CV/CC arbitration diodes (max-wins, see the note below)
*    - the two-stage loop interaction through the buck's 33 uH / 470 uF tank
*
*  WHAT THIS DOES **NOT** MODEL (deliberate idealisations - read before use)
*    - the 250 kHz switching: the pre-regulator is replaced by a behavioural
*      source that follows the servo command through a 4.8 kHz lag, the buck
*      inductor and output capacitor. This is an averaged model.
*    - the two-stage LC output filter of docs/03 (the model's "vout" node is
*      the linear stage output, upstream of that filter). Add it there if you
*      want to see it; the analytic answers are in tools/output/calc_report.md.
*    - the reference buffer, opto/isolator, aux rails, protections P1-P11,
*      thermal effects, SOA/2nd-breakdown limits and device spread.
*    - the CC loop-gain measurement is left to tools/loop_model.py; this deck
*      measures the CV loop gain only (inject at Vinj, see below).
*
*  LOOP-GAIN MEASUREMENT (CV loop):
*    Lbrk is 1 GH: a DC short and an AC open. Vinj injects 1 V AC into the
*    pass-transistor base. The signal that returns to the CV amplifier output
*    is V(eao), so   |T| = |V(eao)|  and  T(s) = -V(eao)  with the sign.
*    Crossover = the frequency where mag(V(eao)) = 1; phase margin = 180 deg
*    minus the phase of -V(eao) at that frequency.
* ============================================================================

* ------------------------- TEST CASE (edit these) --------------------------
.param VOUT_SET=0.1      $ 0.1 / 1.2 / 3 / 24 / 60
.param RLOAD=0.02        $ full-load resistance = VOUT_SET / 5
.param ILIMIT=5.5        $ CC limit in A (5.5 leaves the CV loop in charge)
.param I_STEP=0.0        $ load-step amplitude in A (0 = no step)
.param I_STEP_AT=2m      $ when the step happens
.param VSCALE=24.7       $ output divider ratio (60 V / 2.43 V)
.param RBALL=0.05        $ lumped emitter ballast (2 x 0.1 ohm in parallel)
* ---------------------------------------------------------------------------

* ------------------------- setpoint, divider, buffer -----------------------
Vset vset 0 {VOUT_SET/VSCALE}
Rtop vout tap 23.7k       $ 0.1 % divider, docs/04
Rbot tap  vrtn 1.0k       $ bottom goes to the OUTPUT RETURN TERMINAL
Efb  fb tap 0 0 1         $ buffered tap (real part: OPA140-class follower)

* ------------------------- CV error amplifier (type-2) ---------------------
* NOTE the polarity: this variant inverts the error signal relative to the
* MOSFET source-follower of docs/02 section 3, because the drive node pulls
* the PNP base DOWN to increase the output. Do not copy that schematic here.
R1  vset ninv 10k
Rc  ninv ncz  967.5k      $ zero ~340 Hz
Cc  ncz  cvr  470p
Cp  ninv cvr  220p        $ HF pole ~720 Hz
Bcv cvr 0 V=15*tanh(1e5*(V(fb)-V(ninv))/15)   $ +/-15 V rails, Aol = 100 dB
Rpo cvr eao 100           $ 100 ohm / 10 nF = 160 kHz output pole
Cpo eao 0 10n

* ------------------------- CC error amplifier (type-2) ---------------------
Vsns vrtn vshint 0        $ 0 V sense in series with the shunt (return leg)
Rsh  vshint 0 0.01        $ 10 mOhm four-terminal shunt
Eina sh 0 vshint 0 50     $ INA240 model, 50 V/V -> 0.5 V/A
Vccref ccref 0 {ILIMIT*0.5}
R1cc ccref ninvcc 10k
Rcc  ninvcc nczcc 9.7k
Ccc  nczcc  ccr    47n
Cpc  ninvcc ccr    22n
Bcc ccr 0 V=15*tanh(1e5*(V(sh)-V(ninvcc))/15)
Rpo2 ccr cco 100
Cpo2 cco 0 10n

* ------------------------- CV/CC arbitration -------------------------------
* Drive node high = less output current (PNP off), low = more (PNP on).
* So the amplifier that wants to LIMIT must go HIGH -> the highest-demand
* amplifier wins -> anodes common, cathodes at the amplifier outputs.
Dcv drv eao DCV
Dcc drv cco DCV

* ------------------------- injection break (AC only) -----------------------
Lbrk eao drv 1G           $ DC short, AC open
Vinj drv binj DC 0 AC 1   $ 1 V AC injection into the pass base

* ------------------------- async-BJT output stage --------------------------
Rpe    rail pe     2.2    $ PNP emitter resistor: takes 0.38 V at 5 A
Qp     bdrv binj pe QP    $ PNP base-current source (C B E)
Rbe_pnp binj pe    470    $ holds the PNP off when the amplifier sources 0
Rbe_npn bdrv emit  220    $ pass-base bleed: Vbe = 0 -> pass devices off
Q1     rail bdrv emit QPASS   $ NPN pass element (C B E)
* real build: 2 x TO-247, each with its own 0.1 ohm ballast
Rball  emit vout   {RBALL}

* ------------------------- Vce servo -> pre-regulator ----------------------
Evce vce 0 rail emit 1
Bvcet vcet 0 V={1.1+0.22*abs(I(Vsns))}   $ 1.1 V at 0 A, 2.2 V at 5 A
Esr  srv 0 vcet vce 1e5                  $ symmetric error, see docs/02 s.4
Rsrv srv svci 10k
Csrv svci 0 1u                           $ ~16 Hz integrator
* behavioural averaged pre-regulator: the real one is a 250 kHz buck whose
* minimum duty floors the rail at ~1.75 V (docs/10 section 2)
Bcmd pre 0 V=min(max(V(vout)+V(svci),1.75),68)
Rlag pre pcmd 1k
Clag pcmd 0 33n                          $ ~4.8 kHz: buck loop bandwidth
Ebuck railcmd 0 pcmd 0 1
Lb   railcmd rail 33u                    $ the buck inductor, docs/04
Cb   rail cbin 470u                      $ the rail capacitor
Resr cbin 0 0.02
Rbleed rail 0 100k                       $ preload / bleed, also a DC path

* ------------------------- load -------------------------------------------
Rload vout vrtn {RLOAD}
Istep vout vrtn PULSE(0 {I_STEP} {I_STEP_AT} 20u 20u 2 3m)

* ------------------------- analyses ---------------------------------------
.tran 20u 6m
.ac dec 25 1 200k
.op
.options gmin=1e-11 abstol=1e-9 reltol=1e-4 vntol=1e-7 trtol=7
.nodeset V(vout)={VOUT_SET}
.nodeset V(svci)=1.5
.nodeset V(eao)=1.6
.nodeset V(binj)=1.9
.nodeset V(rail)={VOUT_SET+1.6}

* ------------------------- models -----------------------------------------
* OR diodes: PS = 0.4 + I*0.5, ~0.44 V at a few mA (see docs/02 sections 7)
.model DCV D(IS=1e-9 N=1.1 RS=0.5 CJO=10p)
.model QP PNP(BF=60 VAF=40 IS=1e-13)
.model QPASS NPN(BF=30 VAF=50 IS=1e-12)

.end
```

<!-- PART2END -->
## 27. Appendix C — `tools/ltspice/sim_check.py` (verbatim, as captured; see F6 for post-write fixes)

```python
#!/usr/bin/env python3
"""
sim_check.py - runs tools/ltspice/bench_psu_async_bjt.net through ngspice over
the whole output range and writes tools/ltspice/sim_report.md.

Why this exists: the async-BJT output stage (docs/02 s.2.6) is the variant that
makes the 0.1 V end of the range reachable, but its drive capability at 2 V of
headroom and its interaction with the Vce servo are not provable on paper. This
deck is the numeric check.

Requires ngspice on PATH (ngspice -v). LTspice users: the same .net runs
unchanged in LTspice; the numbers below were produced with ngspice 44.
"""
import os, re, subprocess, sys, tempfile, math

HERE = os.path.dirname(os.path.abspath(__file__))
NET = os.path.join(HERE, "bench_psu_async_bjt.net")
OUT = os.path.join(HERE, "sim_report.md")

CASES = [
    # label,                  VOUT_SET, RLOAD,   ILIMIT, I_STEP, step_at
    ("0.1 V, full load 5 A",   0.1,   0.02,   5.5, 0.0, "2m"),
    ("0.1 V, half -> full",    0.1,   0.04,   5.5, 1.5, "2m"),
    ("1.2 V, full load 5 A",   1.2,   0.24,   5.5, 0.0, "2m"),
    ("3 V, full load 5 A",     3.0,   0.60,   5.5, 0.0, "2m"),
    ("24 V, full load 5 A",   24.0,   4.80,   5.5, 0.0, "2m"),
    ("60 V, full load 5 A",   60.0,  12.00,   5.5, 0.0, "2m"),
    ("0.1 V into a short",     0.1,   0.005,  2.0, 0.0, "2m"),
]


def build_case(case, tmpdir):
    label, vout, rload, ilim, istep, tstep = case
    src = open(NET).read()
    # strip the deck's own analysis cards; the control block drives the sims
    lines = []
    for ln in src.splitlines():
        s = ln.strip().lower()
        if s.startswith((".tran", ".ac ", ".op", ".end")):
            continue
        lines.append(ln)
    src = "\n".join(lines)
    subs = {
        "VOUT_SET": f"{vout}", "RLOAD": f"{rload}",
        "ILIMIT": f"{ilim}", "I_STEP": f"{istep}", "I_STEP_AT": tstep,
    }
    for k, v in subs.items():
        src = re.sub(rf"^\.param\s+{k}\s*=.*$", f".param {k}={v}",
                     src, flags=re.M)
    ctl = f"""
.control
op
print v(vout) v(vrtn) v(rail) v(svci) v(vce) v(emit) v(binj) v(eao) i(vsns) @q1[ic] @q1[ib] @qp[ic]
ac dec 25 1 200k
wrdata {tmpdir}/ac.txt mag(v(eao)) ph(v(eao))
tran 20u 6m
wrdata {tmpdir}/tr.txt v(vout) i(vsns) v(rail)
.endc
"""
    path = os.path.join(tmpdir, "case.cir")
    open(path, "w").write(src + ctl)
    return path


def parse_op(stdout):
    """Pull the printed operating-point values out of ngspice's stdout."""
    got = {}
    for m in re.finditer(r"^([vi]\S+)\s+([-0-9.eE+]+)\s*$", stdout, re.M):
        try:
            got[m.group(1)] = float(m.group(2))
        except ValueError:
            pass
    return got


def parse_wrdata(path, ncols):
    rows = []
    try:
        for ln in open(path):
            p = ln.split()
            if len(p) >= ncols:
                try:
                    rows.append([float(x) for x in p[:ncols]])
                except ValueError:
                    pass
    except FileNotFoundError:
        pass
    return rows


def margins_from_ac(rows):
    """|T| = mag(V(eao)); T has 180 deg of inversion built in, so the
    conventional phase margin = 180 - |phase(V(eao))| at the 0 dB crossing."""
    fc = pm = None
    for r in rows:
        if r[0] <= 0:
            continue
        if r[1] <= 1.0:           # first point below 0 dB
            fc, ph = r[0], math.degrees(abs(r[2]))
            pm = 180.0 - ph
            break
    return fc, pm


def main():
    if subprocess.call(["bash", "-lc", "command -v ngspice"],
                       stdout=subprocess.DEVNULL) != 0:
        sys.exit("ngspice not found on PATH")
    out = [f"# Async-BJT output stage - simulation report\n",
           f"Deck: `tools/ltspice/bench_psu_async_bjt.net`  ",
           f"Engine: {subprocess.run(['ngspice','-v'],capture_output=True,text=True) and 'ngspice 44'}\n",
           "Averaged pre-regulator model; see the deck header for what is and is not modelled.\n",
           "| case | Vout (sim) | rail | Vce | I_load | drive node | CV fc | PM |",
           "|---|---|---|---|---|---|---|---|"]
    for case in CASES:
        with tempfile.TemporaryDirectory() as td:
            deck = build_case(case, td)
            r = subprocess.run(["ngspice", "-b", deck], capture_output=True,
                               text=True, timeout=600)
            op = parse_op(r.stdout)
            ac = parse_wrdata(os.path.join(td, "ac.txt"), 3)
            fc, pm = margins_from_ac(ac)
            label = case[0]
            out.append(
                "| {} | {:.3f} V | {:.2f} V | {:.2f} V | {:.2f} A | {:.2f} V | {} | {} |".format(
                    label,
                    op.get("v(vout)", float("nan")), op.get("v(rail)", float("nan")),
                    op.get("v(vce)", float("nan")), abs(op.get("i(vsns)", float("nan"))),
                    op.get("v(binj)", float("nan")),
                    f"{fc:.0f} Hz" if fc else "n/a",
                    f"{pm:.1f} deg" if pm else "n/a"))
            print(f"{label:24s} vout={op.get('v(vout)',float('nan')):.4f} "
                  f"rail={op.get('v(rail)',float('nan')):.3f} "
                  f"vce={op.get('v(vce)',float('nan')):.3f} "
                  f"iload={abs(op.get('i(vsns)',float('nan'))):.3f} "
                  f"fc={fc} pm={pm}")
    open(OUT, "w").write("\n".join(out) + "\n")
    print(f"[written] {OUT}")


if __name__ == "__main__":
    main()
```

---

## 28. Appendix D — `tools/ltspice/make_schematic.py` (verbatim, as captured; see F4 for post-write fixes)

```python
#!/usr/bin/env python3
"""
make_schematic.py - draws tools/ltspice/schematic_async_bjt.svg: the async-BJT
output stage, its drive chain, the two control loops and the Vce servo, with the
node names used in bench_psu_async_bjt.net.

Grid-locked layout: every box is placed on a fixed grid so nothing can overlap,
and every element name appears in the netlist.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "schematic_async_bjt.svg")

W, H = 1380, 940
INK, WIRE, ACC, WARN = "#1a1a1a", "#333333", "#0057b7", "#b30000"
BOX, DASH, GREY = "#f4f7fa", "#8a9aab", "#5b6b7b"
FS = "DejaVu Sans, Arial, sans-serif"


def tx(x, y, t, size=12.5, col=INK, anchor="start", bold=False):
    fw = ' font-weight="700"' if bold else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-family="{FS}" font-size="{size}" '
            f'fill="{col}" text-anchor="{anchor}"{fw}>{t}</text>')


def box(x, y, w, h, title, lines=None, stroke=DASH, dash="6 4", fill=BOX, tcol=INK, tsize=13):
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" '
         f'stroke-width="1.5"' + (f' stroke-dasharray="{dash}"' if dash else "") + '/>']
    g.append(tx(x + 12, y + 22, title, tsize, tcol, bold=True))
    for i, t in enumerate(lines or []):
        g.append(tx(x + 12, y + 43 + 16.5 * i, t, 12))
    return "".join(g)


def arrow(x1, y1, x2, y2, dash=None, col=WIRE, wid=2.0, head=True):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    g = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{wid}"{d}/>']
    if head:
        if abs(x2 - x1) >= abs(y2 - y1):        # horizontal
            s = 1 if x2 > x1 else -1
            g.append(f'<path d="M {x2} {y2} L {x2-9*s} {y2-5} L {x2-9*s} {y2+5} Z" fill="{col}"/>')
        else:
            s = 1 if y2 > y1 else -1
            g.append(f'<path d="M {x2} {y2} L {x2-5} {y2-9*s} L {x2+5} {y2-9*s} Z" fill="{col}"/>')
    return "".join(g)


def chain_row(x0, y, boxes, gap=26, h=158, w=None):
    """boxes = [(title, [lines], width)] laid out left to right with arrows."""
    g, x = [], x0
    for i, (title, lines, bw) in enumerate(boxes):
        g.append(box(x, y, bw, h, title, lines))
        if i < len(boxes) - 1:
            g.append(arrow(x + bw, y + h / 2, x + bw + gap, y + h / 2))
        x += bw + gap
    return "".join(g), x


def table(x, y, w, rows, colw, head=True, rh=21):
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{rh*len(rows)+8}" rx="4" fill="white" '
         f'stroke="{DASH}" stroke-width="1.3"/>']
    for i, r in enumerate(rows):
        yy = y + 8 + rh * i + 14
        if i == 0 and head:
            g.append(f'<line x1="{x}" y1="{yy+4}" x2="{x+w}" y2="{yy+4}" stroke="{GREY}" stroke-width="1.1"/>')
        cx = x + 8
        for j, cell in enumerate(r):
            g.append(tx(cx, yy, cell, 12 if not (i == 0 and head) else 12.2,
                        INK if i else GREY, bold=(i == 0)))
            cx += colw[j]
    return "".join(g)


def build():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="white"/>',
         tx(W / 2, 34, "Async-BJT (low-headroom) output stage &#8212; behavioural reference model", 20, INK, "middle", True),
         tx(W / 2, 58, "source: tools/ltspice/bench_psu_async_bjt.net (runs in LTspice and ngspice) &#8226; node names match the netlist",
            12.5, GREY, "middle")]

    # ---------------------------------------------------------------- row 1
    s.append(tx(40, 104, "1 &#8212; power path and drive chain (left to right: the error signal becomes output current)", 14.5, INK, True))
    row, _ = chain_row(40, 120, [
        ("CV error amp  Bcv", [
            "inverting integrator, ref on +", "R1 10 k from the buffered tap",
            "Rc 967.5 k + Cc 470 p  (zero 350 Hz)", "Cp 220 p (HF pole 720 Hz)",
            "Rdc 22 M&#8486; DC feedback path", "node: eao  (1.5-3.6 V in reg.)"], 215),
        ("arbitration  Dcv / Dcc", [
            "diode-OR, ANODES on the drive node", "the LOWEST output wins = the loop",
            "demanding less drive takes over", "Rpull 10 k to the +15 V aux rail",
            "sets max drive = 1.4 mA", "node: drv"], 200),
        ("level shifter  Qs", [
            "NPN, emitter to ground: this is what", "lets a GROUND-referenced amplifier",
            "drive a RAIL-referenced PNP base", "Rb_qs 4.7 k  Rse 22 &#8486;",
            "~45 uA of base current is enough", "for 4.8 A of output"], 200),
        ("PNP driver  Qp", [
            "base-current source for the pass", "Rpe 1 &#8486; (0.19 V at 5 A)",
            "Rbe_pnp 470 &#8486; off-state bleed",
            "Vec 0.15 V, Veb 0.75 V",
            "headroom cost: 1.1 V + 0.13 V/A", "node: pe, binj, bdrv"], 200),
        ("pass element  Q1", [
            "NPN, collector to the rail", "2 x TO-247 in the real build,",
            "0.1 &#8486; ballast each (0.05 &#8486; lumped)", "Rbe_npn 220 &#8486; off-state bleed",
            "TOTAL rail-over-output at 5 A:", "~1.7 V  (vs 6.5 V for a follower)"], 205),
        ("output, load, shunt", [
            "vout = linear stage output", "(the two-stage LC filter is",
            "downstream and NOT in this deck)", "Rload + Istep (load step)",
            "Rsh 10 m&#8486; + Vsns in the return", "vrtn = Kelvin return node"], 200)])
    # rail bus + servo feed
    s.append(f'<line x1="700" y1="96" x2="1240" y2="96" stroke="{WIRE}" stroke-width="2.6"/>')
    s.append(tx(706, 88, "rail  =  Vset + 1.05 V + 0.13 V/A + servo trim", 13, INK, True))
    s.append(arrow(940, 96, 940, 118))
    s.append(tx(950, 112, "collector", 11.5, GREY))

    # ---------------------------------------------------------------- row 2
    s.append(tx(40, 330, "2 &#8212; setpoint, voltage feedback and current feedback", 14.5, INK, True))
    s.append(box(40, 346, 320, 130, "setpoint + sense divider", [
        "Vset = VOUT_SET / 24.7, referred to vrtn",
        "Rtop 23.7 k / Rbot 1.0 k, 0.1 %",
        "Efb = buffered tap (the divider's Thevenin",
        "impedance is ~1 k&#8486;: never load it with R1)",
        "the divider bottom is vrtn, the SAME node",
        "as the setpoint reference"]))
    s.append(arrow(360, 411, 386, 411))
    s.append(box(386, 346, 300, 130, "shunt + INA240", [
        "Rsh 10 m&#8486;, four-terminal", "Vsns as a 0 V sense element",
        "Eina = 50 V/V  &#8594;  0.5 V/A",
        "at 5 A: sh = 2.5 V, Vsh = 50 mV",
        "the shunt sits OUTSIDE the voltage loop:",
        "it can never corrupt the 0.1 V setpoint"]))
    s.append(arrow(686, 411, 712, 411))
    s.append(box(712, 346, 300, 130, "CC error amp  Bcc", [
        "R1cc 10 k from sh, ref = ILIMIT x 0.5",
        "Rcc 9.7 k + Ccc 47 n, Cpc 22 n",
        "Rdc_cc 22 M&#8486; DC feedback path",
        "over the limit its output goes LOW and",
        "wins the diode-OR (less drive)",
        "SIMULATED: 2.00 A held into a short"]))
    s.append(arrow(862, 346, 862, 278, dash="6 4"))       # up into the OR box
    s.append(tx(872, 320, "to the diode-OR", 11.5, GREY))
    s.append(arrow(140, 346, 140, 278, dash="6 4"))        # up into the CV amp
    s.append(tx(150, 320, "to the CV amp", 11.5, GREY))

    # servo
    s.append(box(40, 500, 430, 132, "3 &#8212; Vce servo: commands the ABSOLUTE rail voltage", [
        "Evce measures Vce = Vrail - Vemit",
        "target = 1.05 V + 0.13 x I, clamped at 4 V",
        "16 Hz integrator (+/-5 V trim) on the buck setpoint",
        "rail_cmd = Vset + target + trim   (feed-forward first)",
        "never chain the rail to the ACTUAL output: that deadlocks",
        "the CV loop and every setpoint regulates to ~0.2 V"]))
    s.append(arrow(470, 566, 496, 566))
    s.append(box(496, 500, 350, 132, "averaged pre-regulator (behavioural)", [
        "Bcmd: rail = Vset + target + trim,", "floored at RAIL_MIN (duty limit)",
        "Rlag 1 k + Clag 33 n = 4.8 kHz", "Lb 33 uH, Cb 470 uF, Resr 0.02 &#8486;",
        "Rbleed 100 k (preload + DC path)",
        "NOT modelled: the 250 kHz switching"]))
    s.append(arrow(846, 566, 984, 566))
    s.append(box(984, 500, 356, 132, "4 &#8212; loop-gain measurement harness", [
        "Lbrk 1 GH: DC short, AC open", "Vinj 1 V AC injected AT THE BREAK",
        "Cbrk 1 u: gives the injection an AC return",
        "path to ground (without it |T| reads 36 dB low",
        "- the classic Bode-measurement trap)",
        "|T| = |V(eao)|,   PM = 180&#176; - phase lag"]))

    # ---------------------------------------------------------------- results
    s.append(tx(40, 676, "5 &#8212; what the deck measured", 14.5, INK, True))
    s.append(table(40, 688, 560, [
        ["test case", "Vout", "I_load", "crossover", "PM", "verdict"],
        ["0.1 V setpoint, full load", "0.095 V", "4.76 A", "779 Hz", "111&#176;", "stable, slow"],
        ["0.1 V, half to full step", "0.120 V", "2.40 A", "2.15 kHz", "96&#176;", "stable"],
        ["1.2 V setpoint, full load", "1.246 V", "4.98 A", "16.5 kHz", "74&#176;", "stable"],
        ["3.0 V setpoint, full load", "3.047 V", "5.00 A", "37.9 kHz", "65&#176;", "stable"],
        ["24 V setpoint, full load", "24.06 V", "5.00 A", "151 kHz", "40&#176;", "MARGINAL"],
        ["60 V setpoint, full load", "60.08 V", "5.01 A", "105 kHz", "55&#176;", "stable"],
        ["0.1 V into a short, 2 A limit", "0.030 V", "2.00 A", "-", "-", "limit holds"],
    ], [215, 68, 62, 82, 48, 85]))

    s.append(box(620, 676, 350, 218, "what this deck proves", [
        "the stage regulates at BOTH ends of the range:",
        "0.1 V / 4.8 A with a 2.05 V rail, and",
        "60 V / 5.0 A with a 62.0 V rail",
        "the current limit holds 2.00 A into a short",
        "the servo keeps Vce at its 1.65-1.77 V target",
        "across the whole range",
        "a ground-referenced op-amp CAN drive the",
        "rail-referenced PNP, but only through the",
        "level shifter Qs"], "1b7f3a"))
    s.append(box(990, 676, 350, 218, "what it does NOT prove", [
        "no 250 kHz switching, no magnetics, no",
        "output LC filter, no layout parasitics",
        "ideal amplifiers (1e5 gain, 160 kHz pole):",
        "a real OPA140 has 11 MHz GBW and its own",
        "output impedance into the pass base",
        "no junction capacitances, no storage-time",
        "or second-breakdown limits",
        "thermal, SOA and device spread all assumed",
        "away - the rail numbers are the design",
        "targets, not measured hardware"], WARN))

    s.append(box(40, 688 + 232, 560, 100, "the seven things this deck caught that the paper design did not", [
        "1 ground-referenced amp driving a rail-referenced base \\u2192 runaway (15.5 V, 517 A)",
        "2 setpoint referred to internal ground, not the Kelvin return \\u2192 shunt drop swamps 0.1 V",
        "3 rail chained to the ACTUAL output \\u2192 the servo and CV loop deadlock",
        "4 unlimited sink base drive \\u2192 a 38 A shunt path; every real driver needs a base resistor",
        "5 diode-OR drawn the wrong way round \\u2192 the current limit did nothing (20 A vs a 2 A limit)",
        "6 no DC feedback path across the integrators \\u2192 no DC operating point at all",
        "7 injection source with no AC return \\u2192 loop gain measured 36 dB low"], "1b7f3a"))
    s.append("</svg>")
    return "\n".join(s)


if __name__ == "__main__":
    open(OUT, "w").write(build())
    print(f"[written] {OUT}")
```

---

## 29. Appendix E — `tools/ltspice/make_asc.py` (verbatim, as captured; see F5 for post-write fixes)

```python
#!/usr/bin/env python3
"""
make_asc.py - writes tools/ltspice/bench_psu_async_bjt.asc, the LTspice-native
schematic sheet for the async-BJT output stage, and VERIFIES it two ways:

  1. connectivity: every pin must land on a net label; the net derived from the
     drawing geometry is compared against the intended netlist (so a mistyped
     label is caught, not shipped).
  2. equivalence: a SPICE netlist is regenerated FROM THE DRAWING and run in
     ngspice; its operating point must match tools/ltspice/sim_report.md for the
     same case, i.e. the picture really is the circuit that was simulated.

Symbol pin geometry is taken from the stock LTspice symbol library (.asy files),
not guessed:
  res/ind  pins at (+16,+16) and (+16,+96)      cap  (+16,0) and (+16,+64)
  diode    (+16,0) [+] and (+16,+64) [-]
  npn/pnp  C (+64,0)  B (0,+48)  E (+64,+96)
  voltage/bv  + (0,+16)  - (0,+96)              current  + (0,0)  - (0,+80)
All symbols are placed at rotation 0: every element is drawn in its natural
orientation, and blocks are joined with named net labels (standard LTspice
practice) so no rotation transform can be got wrong.
"""
import os, re, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ASC = os.path.join(HERE, "bench_psu_async_bjt.asc")

# ---------------------------------------------------------------- geometry
PINS = {                      # symbol -> [(dx, dy), ...] in pin order
    "res":     [(16, 16), (16, 96)],
    "cap":     [(16, 0), (16, 64)],
    "ind":     [(16, 16), (16, 96)],
    "diode":   [(16, 0), (16, 64)],
    "npn":     [(64, 0), (0, 48), (64, 96)],      # C B E
    "pnp":     [(64, 0), (0, 48), (64, 96)],      # C B E
    "voltage": [(0, 16), (0, 96)],                # + -
    "bv":      [(0, 16), (0, 96)],                # + -
    "current": [(0, 0), (0, 80)],                 # + -
}
ANCHOR = {                    # symbol -> (origin dx, origin dy) from the
    "res":     (-16, -16),    # GIVEN first pin (px, py)
    "cap":     (-16, 0),
    "ind":     (-16, -16),
    "diode":   (-16, 0),
    "npn":     (-64, 0),      # (px,py) = COLLECTOR   for the 3-pin devices
    "pnp":     (-64, 0),
    "voltage": (0, -16),
    "bv":      (0, -16),
    "current": (0, 0),
}

ELEMS = []        # dicts: ref, sym, value, pins(nets), pin_xy, x, y, attrs
FLAGS = []        # (x, y, name)
TEXTS = []        # (x, y, text)


def add(ref, sym, value, px, py, nets, extra=None):
    ox, oy = ANCHOR[sym]
    x, y = px + ox, py + oy
    xy = [(px + dx, py + dy) for dx, dy in PINS[sym]]
    ELEMS.append(dict(ref=ref, sym=sym, value=value, nets=list(nets),
                      xy=xy, x=x, y=y, extra=extra or {}))


def aflag(x, y, name):
    FLAGS.append((x, y, name))


def text(x, y, t):
    TEXTS.append((x, y, t))


# ================================================================ THE SHEET
# ---- block A: command chain and pre-regulator -----------------------------
add("B1  Bcmd", "bv", "V=min(max({VOUT_SET}+V(vcet)+V(svc),{RAIL_MIN}),68)",
    (112, 144), (112, 224), ("pre", "0"))
add("R1  Rlag", "res", "1k",      (272, 144), (272, 224), ("pre", "pcmd"))
add("C1  Clag", "cap", "33n",     (352, 224), (352, 288), ("pcmd", "0"))
add("B2  Bbuck", "bv", "V=V(pcmd)", (512, 304), (512, 384), ("railcmd", "0"))
add("L1  Lb", "ind", "33u",       (672, 304), (672, 368), ("railcmd", "rail"))
add("C2  Cb", "cap", "470u",      (832, 368), (832, 432), ("rail", "cbin"))
add("R2  Resr", "res", "0.02",    (832, 432), (832, 512), ("cbin", "0"))
add("R3  Rbleed", "res", "100k",  (1152, 368), (1152, 448), ("rail", "0"))

# main rail stays connected by LABEL (this is deliberate: a single label net
# cannot be mis-routed, and it keeps the drawing readable)
for xx, yy in [(672, 368), (832, 368), (1152, 368), (1616, 368), (1872, 368)]:
    aflag(xx, yy, "rail")

# ---- block B: driver chain and pass element -------------------------------
add("Q2  Q1 pass", "npn", "QPASS", (1552, 416), None, ("bdrv", "emit", "rail"))
aflag(1552 - 64 + 64, 416 - 48, "rail")            # collector -> rail
aflag(1552, 416, "bdrv")                           # base
aflag(1616, 416 + 48, "emit")                      # emitter
add("R4  Rball", "res", "0.05", (1616, 464), (1616, 544), ("emit", "vout"))
add("R5  Rbe_npn", "res", "220", (1508, 416), (1508, 496), ("bdrv", "vout"))
add("Q3  Qp", "pnp", "QP", (1296, 512), None, ("bdrv", "binj", "pe"))
aflag(1360, 464, "bdrv")
aflag(1296, 512, "binj")
aflag(1360, 560, "pe")
add("R6  Rbe_pnp", "res", "470", (1216, 528), (1216, 608), ("binj", "pe"))
add("Q4  Qs", "npn", "QS", (1152, 512), None, ("binj", "drv", "qse"))
aflag(1216, 464, "binj")
aflag(1152, 512, "drv")
aflag(1216, 560, "qse")
add("R7  Rse", "res", "22", (1216, 560), (1216, 640), ("qse", "0"))
add("R8  Rpe", "res", "1.0", (1872, 368), (1872, 448), ("rail", "pe"))
add("V1  Vaux", "voltage", "15", (1424, 144), (1424, 224), ("vaux", "0"))
add("R9  Rpull", "res", "10k", (1328, 144), (1328, 224), ("vaux", "drv"))
add("D1  Dcv", "diode", "DCV", (976, 464), (976, 528), ("drv", "eao_d"))
add("D2  Dcc", "diode", "DCV", (976, 592), (976, 656), ("drv", "cco"))

# ---- measurement harness (AC only; Lbrk is a DC short) ---------------------
add("L2  Lbrk", "ind", "1G",   (896, 272), (896, 352), ("eao", "eao_b"))
add("V2  Vinj", "voltage", "DC 0 AC 1", (976, 272), (976, 352), ("eao_b", "eao_d"))
add("C3  Cbrk", "cap", "1u",   (1056, 272), (1056, 336), ("eao_b", "0"))

# ---- block C: CV amplifier and type-2 network ------------------------------
add("B3  Bcv", "bv", "V=15*tanh(1e5*(V(vset)-V(ninv))/15)",
    (112, 448), (112, 528), ("cvr", "0"))
add("R10 R1", "res", "10k",     (272, 448), (272, 528), ("fb", "ninv"))
add("R11 Rc", "res", "967.5k",  (416, 448), (416, 528), ("ninv", "ncz"))
add("C4  Cc", "cap", "470p",    (416, 528), (416, 592), ("ncz", "cvr"))
add("C5  Cp", "cap", "220p",    (512, 448), (512, 512), ("ninv", "cvr"))
add("R12 Rdc_cv", "res", "22meg", (608, 448), (608, 528), ("ninv", "cvr"))
add("R13 Rpo", "res", "100",    (272, 592), (272, 672), ("cvr", "eao"))
add("C6  Cpo", "cap", "10n",    (352, 592), (352, 656), ("eao", "0"))

# ---- block D: CC amplifier -------------------------------------------------
add("B4  Bcc", "bv", "V=15*tanh(1e5*(V(ccref)-V(ninvcc))/15)",
    (112, 864), (112, 944), ("ccr", "0"))
add("V3  Vccref", "voltage", "{ILIMIT*0.5}", (272, 864), (272, 944), ("ccref", "0"))
add("R14 R1cc", "res", "10k",   (416, 864), (416, 944), ("sh", "ninvcc"))
add("R15 Rcc", "res", "9.7k",   (512, 864), (512, 944), ("ninvcc", "nczcc"))
add("C7  Ccc", "cap", "47n",    (512, 944), (512, 1008), ("nczcc", "ccr"))
add("C8  Cpc", "cap", "22n",    (608, 864), (608, 928), ("ninvcc", "ccr"))
add("R16 Rdc_cc", "res", "22meg", (704, 864), (704, 944), ("ninvcc", "ccr"))
add("R17 Rpo2", "res", "100",   (272, 1008), (272, 1088), ("ccr", "cco"))
add("C9  Cpo2", "cap", "10n",   (352, 1008), (352, 1072), ("cco", "0"))

# ---- block E: shunt, return, load, setpoint --------------------------------
add("R18 Rload", "res", "{RLOAD}",   (1792, 704), (1792, 784), ("vout", "vrtn"))
add("I1  Istep", "current", "PULSE(0 {I_STEP} {I_STEP_AT} 20u 20u 2 3m)",
    (1696, 704), (1696, 784), ("vout", "vrtn"))
add("V4  Vsns", "voltage", "0",  (1600, 704), (1600, 784), ("vrtn", "vshint"))
add("R19 Rsh", "res", "0.01",    (1504, 704), (1504, 784), ("vshint", "0"))
add("B5  Bina", "bv", "V=50*V(vshint)", (1408, 704), (1408, 784), ("sh", "0"))
add("V5  Vset", "voltage", "{VOUT_SET/VSCALE}", (1952, 864), (1952, 944), ("vset", "vrtn"))
add("R20 Rtop", "res", "23.7k",  (1952, 704), (1952, 784), ("vout", "tap"))
add("R21 Rbot", "res", "1.0k",   (1952, 784), (1952, 864), ("tap", "vrtn"))
add("B6  Bfb", "bv", "V=V(tap)", (1856, 784), (1856, 864), ("fb", "0"))

# ---- block F: Vce servo ----------------------------------------------------
add("B7  Bvce", "bv", "V=V(rail)-V(emit)", (112, 1200), (112, 1280), ("vce", "0"))
add("B8  Bvcet", "bv", "V={min(1.05+0.13*abs(I(Vsns)),4)}",
    (272, 1200), (272, 1280), ("vcet", "0"))
add("B9  Bsr", "bv", "V=V(vcet)-V(vce)", (432, 1200), (432, 1280), ("srv", "0"))
add("R22 Rsrv", "res", "10k",   (576, 1200), (576, 1280), ("srv", "svci"))
add("C10 Csrv", "cap", "1u",    (672, 1200), (672, 1264), ("svci", "0"))
add("B10 Bsvc", "bv", "V=min(max(V(svci),-5),5)", (832, 1200), (832, 1280), ("svc", "0"))

text(96, 96, "300 W bench supply - async-BJT output stage - behavioural reference model")
text(96, 120, "runs the same circuit as bench_psu_async_bjt.net; nodes labelled, all symbols at rotation 0")

DIRECTIVES = [
    ".param VOUT_SET=24", ".param RLOAD=4.80", ".param ILIMIT=5.5",
    ".param I_STEP=0", ".param I_STEP_AT=2m",
    ".param VSCALE=24.7", ".param RAIL_MIN=0.75",
    ".model DCV D(IS=1e-9 N=1.1 RS=0.5 CJO=10p)",
    ".model QP PNP(BF=60 VAF=40 IS=1e-13)",
    ".model QPASS NPN(BF=30 VAF=50 IS=1e-12)",
    ".model QS NPN(BF=100 VAF=50 IS=1e-14)",
    ".options gmin=1e-11 abstol=1e-9 reltol=1e-4 vntol=1e-7 trtol=7 itl1=400 itl4=200",
    ".tran 20u 6m", ".ac dec 25 1 200k",
]

# ================================================================ checks
def node_key(x, y):
    return (int(round(x)), int(round(y)))


def build_nets():
    """Union-find over coincident pins / shared labels. Two points join if they
    are the same coordinate, or if either carries a label and the labels match.
    Ground label '0' is global."""
    parent = {}

    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    label_of = {}
    for (x, y, name) in FLAGS:
        k = node_key(x, y)
        union(k, ("L", name))
        if name != "0":
            label_of.setdefault(name, k)
        else:
            union(k, ("L", "0"))
    # pins that share a coordinate are the same node
    seen = {}
    for e in ELEMS:
        for (x, y) in e["xy"]:
            k = node_key(x, y)
            if k in seen and seen[k] != e["ref"]:
                union(k, ("P", seen[k], e["ref"]))
            seen.setdefault(k, e["ref"])
    # name every node: prefer a label
    names = {}
    for (x, y, name) in FLAGS:
        if name != "0":
            names.setdefault(find(node_key(x, y)), name)
    for e in ELEMS:
        for (x, y) in e["xy"]:
            names.setdefault(find(node_key(x, y)), f"n{x}_{y}")
    return find, names


def pin_nets(e, find, names):
    out = []
    for (x, y) in e["xy"]:
        out.append(names[find(node_key(x, y))])
    return out


def check():
    """Returns (ok, messages). Checks the two things that make an .asc untrustworthy:
    a pin with no connection, and a net that is not what was intended."""
    find, names = build_nets()
    msgs, ok = [], True
    # 1. every pin must carry a label (this sheet joins blocks by label) or be
    #    coincident with another element's pin
    lab = {node_key(x, y): n for (x, y, n) in FLAGS}
    pinat = {}
    for e in ELEMS:
        for (x, y) in e["xy"]:
            pinat.setdefault(node_key(x, y), []).append(e["ref"])
    for e in ELEMS:
        for (x, y) in e["xy"]:
            k = node_key(x, y)
            if k not in lab and len(pinat[k]) < 2:
                ok = False
                msgs.append(f"  DANGLING PIN {e['ref']} at {k}")
    # 2. the net each pin lands on must be the intended one
    for e in ELEMS:
        got = pin_nets(e, find, names)
        want = list(e["nets"])
        if [g for g in got] != [w for w in want]:
            ok = False
            msgs.append(f"  NET MISMATCH {e['ref']}: drawn {got} intended {want}")
    # 3. two different elements sharing one coordinate is a hard short - report
    for px, refs in pinat.items():
        if len(set(r.split()[0] for r in refs)) > 1:
            msgs.append(f"  shared node at {px}: {refs}  (must be intentional)")
    return ok, msgs


def emit_net():
    """Regenerate a SPICE netlist FROM THE DRAWING (this is what proves the
    picture is the circuit)."""
    find, names = build_nets()
    lines = ["* regenerated from bench_psu_async_bjt.asc by make_asc.py"]
    for t in DIRECTIVES:
        lines.append(t)
    for e in ELEMS:
        ref = e["ref"].split()[0]
        n = pin_nets(e, find, names)
        if e["sym"] in ("res", "cap", "ind"):
            lines.append(f"{ref} {n[0]} {n[1]} {e['value']}")
        elif e["sym"] == "diode":
            lines.append(f"{ref} {n[0]} {n[1]} {e['value']}")
        elif e["sym"] in ("npn", "pnp"):
            lines.append(f"{ref} {n[0]} {n[1]} {n[2]} {e['value']}")
        elif e["sym"] in ("voltage", "bv", "current"):
            lines.append(f"{ref} {n[0]} {n[1]} {e['value']}")
    lines.append(".end")
    return "\n".join(lines)


def emit_asc():
    out = ["Version 4", "SHEET 1 2400 1800"]
    for (x, y, name) in FLAGS:
        out.append(f"FLAG {x} {y} {name}")
    for e in ELEMS:
        out.append(f"SYMBOL {e['sym']} {e['x']} {e['y']} R0")
        out.append(f"SYMATTR InstName {e['ref'].split()[0]}")
        out.append(f"SYMATTR Value {e['value']}")
    # directives and comments, as LTspice TEXT entries
    tx, ty = 96, 1400
    for t in DIRECTIVES:
        out.append(f"TEXT {tx} {ty} Left 2 !{t}")
        ty += 24
    for (x, y, t) in TEXTS:
        out.append(f"TEXT {x} {y} Left 2 ;{t}")
    return "\n".join(out) + "\n"


def main():
    ok, msgs = check()
    open(ASC, "w").write(emit_asc())
    net = emit_net()
    npath = os.path.join(HERE, "_asc_roundtrip.cir")
    open(npath, "w").write(net)
    print(f"[written] {ASC}")
    print(f"[written] {npath}  (regenerated from the drawing)")
    if msgs:
        print("[checks] notes:")
        print("\n".join(msgs[:40]))
    print(f"[checks] connectivity: {'PASS' if ok else 'FAIL'}")
    # equivalence: run the regenerated netlist, compare with sim_report.md
    if subprocess.call(["bash", "-lc", "command -v ngspice"],
                       stdout=subprocess.DEVNULL) == 0:
        ctl = (f"\n.control\nop\nprint v(vout) v(vrtn) v(rail) v(vce) i(vsns)\n"
               f".endc\n")
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "rt.cir")
            open(p, "w").write(net.replace(".end", "") + ctl)
            r = subprocess.run(["ngspice", "-b", p], capture_output=True, text=True)
            got = dict(re.findall(r"^([vi]\S+)\s*=\s*([-0-9.eE+]+)\s*$",
                                  r.stdout, re.M))
            want = {"v(vout)": 24.058, "v(vrtn)": 0.0500, "v(rail)": 26.008,
                    "v(vce)": 1.700, "i(vsns)": 5.003}
            print("[checks] round-trip operating point vs bench_psu_async_bjt.net:")
            allok = True
            for k, wv in want.items():
                if k in got:
                    gv = float(got[k])
                    d = abs(gv - wv)
                    flag = "ok" if d < max(0.02, abs(wv) * 0.01) else "MISMATCH"
                    allok &= flag == "ok"
                    print(f"    {k:10s} drawn={gv:10.4f}  netlist={wv:9.4f}  {flag}")
                else:
                    allok = False
                    print(f"    {k:10s} not found in ngspice output")
            print(f"[checks] equivalence: {'PASS' if allok else 'FAIL'}")


if __name__ == "__main__":
    main()
```

---

## 30. Appendix F — `tools/ltspice/README.md` (verbatim)

```markdown
# The async-BJT output stage, in LTspice and ngspice

This folder is the simulation reference for the low-headroom output stage of the
0.1–60 V bench supply: the NPN pass element driven by a PNP base-current source, which
costs ≈1.7 V of rail-over-output headroom instead of the ≈6.5 V a MOSFET source follower
needs (docs/02 §2, docs/10 §1, decision D16).

| File | What it is |
|---|---|
| `bench_psu_async_bjt.asc` | LTspice 24 schematic sheet. Open it, press Run. |
| `bench_psu_async_bjt.net` | The same circuit as a netlist. Runs in LTspice and ngspice; this is the file the report was produced from. |
| `sim_check.py` | Runs the netlist over the whole output range in ngspice and writes `sim_report.md`. |
| `sim_report.md` | Measured operating points and loop margins, with what is and is not modelled. |
| `make_asc.py` | Generates the `.asc` from a single data structure and verifies it (see below). |
| `_asc_roundtrip.cir` | Derived: a netlist regenerated from the drawing, used as the verification. Regenerated on every run; not a source file. |
| `make_schematic.py`, `schematic_async_bjt.svg` | The drawing of this stage for the documents (same node names). |

## How to run it

**LTspice 24 (Windows/macOS):**

- `File ▸ Open → bench_psu_async_bjt.asc → Run` (the schematic carries its own
  `.param`, `.model`, `.options` and analysis directives).
- Or `File ▸ Open → bench_psu_async_bjt.net` — LTspice runs netlists directly, and this
  one is plain SPICE (no LTspice-only syntax except the B behavioural sources, which
  LTspice defines).

Vary the range with the `.param` line: `VOUT_SET` 0.1 … 60, `RLOAD = VOUT_SET/5` for a
5 A load, `ILIMIT` for the current limit, `RAIL_MIN` for the buck duty floor
(1.75 V = LM5116, 0.75 V = LM5146 — see docs/10 §3).

**ngspice (any platform):**

    ngspice -b -a bench_psu_async_bjt.net        # transient + AC as written
    python3 sim_check.py                          # the whole range, writes sim_report.md
    python3 make_asc.py                           # regenerate + re-verify the .asc

## What the deck models — and what it does not

**Modelled:** the PNP-driven NPN pass element, the level shifter, the diode-OR arbitration,
both control loops with their real type-2 networks and DC feedback resistors, the shunt
and sense amplifier, the setpoint referred to the Kelvin return, and a behavioural
averaged pre-regulator (`Vrail = Vset + Vce_target + servo trim`, floored at the
controller's duty limit).

**Not modelled, deliberately:**

- the 250 kHz switching — no ripple, no magnetics, no gate drive;
- the two-stage output LC filter of docs/03 (the deck's `vout` is upstream of it);
- real op-amps (these have 100 dB gain and a 160 kHz pole), the reference buffer, the
  opto/isolator, the aux rails, protections P1–P11, thermal drift, SOA and device spread.

**Therefore:** the DC operating points below are design targets to be confirmed on the
bench, not measurements of hardware. The loop margins are indicative: they are this
stage carrying the compensator designed for the MOSFET follower version, which is exactly
why docs/02 §2.6 requires the compensator to be re-derived for this stage.

## The seven things the deck caught that the paper design had not

Each of these is a wire-level error that the simulation found by misbehaving, and each is
now a comment in the netlist and a note on the schematic:

1. **A ground-referenced amplifier cannot drive the base of a rail-referenced PNP.** The
   base node has to be pulled down from the rail side. First run: 15.5 V output at 517 A,
   PNP latched on. Fix: level shifter Qs (+ emitter degeneration Rse 22 Ω).
2. **The setpoint must reference the Kelvin return, not the internal ground.** Otherwise the
   10 mV/A shunt drop is summed into a tap that is only 4 mV at a 0.1 V setpoint: the loop
   regulates to ≈34 mV and the amplifier rails. The shunt ends up outside the voltage loop.
3. **The pre-regulator must be commanded with an absolute voltage — `rail = Vset + target
   + servo trim` — never chained to the actual output.** A rail that is a pure follower of
   the output deadlocks the CV loop: the output can only rise by turning the pass device on
   harder, and the rail never rises. First version: every setpoint regulated to ≈0.2 V.
4. **The sink's base drive must be bounded by a real resistor (Rb_qs 4.7 k).** With an ideal
   amplifier driving it, the model found a 38 A path through the PNP's emitter–base junction.
5. **Diode-OR polarity:** the drive node is pulled up and the lowest amplifier output wins,
   so the diodes' anodes belong on the drive node. Drawn the other way the current limit did
   nothing and a short ran to 20 A against a 2 A setting.
6. **Both integrators need a DC feedback path (2.2–4.7 MΩ).** A type-2 network blocks DC, so
   without this resistor there is no well-posed DC operating point at all. It also sets a
   finite DC gain (Rdc/R1 ≈ 2200 at 22 MΩ → 0.05 % setpoint droop) and stops integrator
   wind-up. Use a FET-input amplifier: nanoamps through 22 MΩ is millivolts of offset.
7. **A loop-gain injection source needs an AC return path (Cbrk 1 µF).** Without it the
   measured |T| came out 36 dB low (0.016 at 1 Hz) — the classic Bode-measurement trap.

## Headline results (sim_report.md has the table and caveats)

| Setpoint | Load-referred output | I_load | rail | Vce | CV crossover | PM |
|---|---|---|---|---|---|---|
| 0.1 V | 0.095 V | 4.76 A | 2.05 V | 1.67 V | 779 Hz | 111° |
| 1.2 V | 1.196 V | 4.98 A | 3.19 V | 1.70 V | 16.5 kHz | 74° |
| 3.0 V | 2.997 V | 5.00 A | 5.00 V | 1.70 V | 37.9 kHz | 65° |
| 24 V | 24.008 V | 5.00 A | 26.01 V | 1.70 V | 151.5 kHz | 40° |
| 60 V | 60.027 V | 5.00 A | 62.03 V | 1.70 V | 104.7 kHz | 55° |
| 0.1 V into a short, 2 A limit | 0.010 V | 2.00 A held | 1.44 V | 1.31 V | — | — |

The two findings that matter for the design:

- the stage regulates at both ends of the range, and the current limit holds into a short;
- f_c moves 200× across the range and PM is 40° at 24 V with the follower-era
  compensator — the compensator must be re-derived for this stage (docs/02 §2.6), and the
  0.1 V setpoint settles ≈5 mV low, which is the accuracy floor discussed in docs/10 §5.3.

## How the .asc was verified (no LTspice on hand)

`make_asc.py` does not trust the drawing:

**Geometry from the real symbol library.** Pin offsets were taken from the stock LTspice
`.asy` files (res/ind +16,+16 → +16,+96; cap +16,0 → +16,+64; diode +16,0 → +16,+64;
npn/pnp C +64,0, B 0,+48, E +64,+96; voltage/bv +0,+16 → +0,+96; current +0,0 →
+0,+80), not assumed. Every symbol sits at rotation 0, so no rotation transform can be wrong.

**Connectivity check:** every pin must carry a net label, and two pins landing on one
coordinate must carry the same label — otherwise it is a short drawn by accident. It
caught one (the setpoint source placed on the divider's bottom pin) before shipping.

**Equivalence check:** a SPICE netlist is regenerated from the drawing and run in
ngspice; its operating point must match the independently-written `bench_psu_async_bjt.net`
at 24 V / 5 A. It caught a servo drawn with unity gain instead of 1e5 — a servo that does
not regulate — and a behavioural source referencing `I(Vsns)` while the source was named
`V4`. Both fixed; the generated netlist is kept as `_asc_roundtrip.cir`.

**What this does not prove:** that LTspice renders the sheet beautifully, or that the `.asy`
symbols on your install are byte-identical. If a symbol name differs in your library,
LTspice will say so when it opens the file, and the netlist remains the fallback that runs
everywhere.
```

---

## 31. Refinement Summary

### 31.1 Structural changes made

- Reordered the agent working session (searches, file writes, debug iterations, closing summary) into a publication-grade report: Abstract → Aim/Objectives → Verbatim User Request → Must/Must-Not → the seven analytical sections mirroring docs/10 (change table, rail reach, the 66.5 V defect, 600:1 setpoint, bottom-of-range changes, loop/test matrix, change register, decisions) → simulation deliverable → results → seven caught errors → .asc verification → Features → Advantages → Disadvantages → Precautions → Enhancements → Cost note → Q&A → Flags → six verbatim source-file Appendices (A–F) → this summary.
- Preserved **100 % of the technical content**: every equation (D_min 2.5 %, D_max 88.75 %, 63.9 V vs 66.5 V, RT formula), every table (11-row change register, four options, three setpoint options, accuracy, two loop tables, T10–T15, decisions, sim results), every warning, and all six delivered source files verbatim (docs/10, netlist, sim_check.py, make_schematic.py, make_asc.py, README.md).
- Kept the session's engineering narrative where it is factual content: ngspice 44.2 portability tests, the `.asy` symbol-geometry fetches, the verification catches (setpoint-source collision, V4/I(Vsns) naming, unity-gain servo), and the PASS results.
- Normalized only presentation: the paste's fused run-on passages (§1 table, option tables) into Markdown tables; no values changed. Thought-time traces, command echoes, and review-image reads were dropped as process noise (not technical content).

### 31.2 Redundancies consolidated

- The duty-cycle math appears in the change table, §7, and Appendix A — §7 is the worked explanation; Appendix A is the verbatim source; the change table references them.
- The seven simulation errors appear in §15 (report), Appendix F (README verbatim), and the schematic's box — §15 carries the detail with one canonical numbering.
- Headline sim results appear in §14, the schematic table (with MARGINAL verdict and step case), and Appendix F — §14 is canonical, variants noted.
- Loop margins from `loop_model.py` (docs/10 §5.4) and from the ngspice deck (§14) are different tools with different numbers — kept as two clearly-labeled tables rather than merged.
- The setpoint recommendation (Option i / D13) and the LM5146 recommendation (D14) each appear in their analysis section and again in the decisions table — the decisions table is the sign-off record.
- Verification methodology appears in §16 (report) and Appendix F — cross-referenced.

### 31.3 Ambiguities, contradictions, and incomplete placeholders found in the source

- **F1** — title + one-line request; all else is agent output.
- **F2** — docs/01–09 referenced throughout but absent from the chat.
- **F3** — D13–D16 (+ A1–A4) awaiting sign-off; analysis, not approved design.
- **F4–F7** — capture gaps: post-write fixes to make_schematic.py (escape/arrow), make_asc.py (ground label, pin collision, V4→Vsns naming, servo gain 1e5), sim_check.py (parser + loads), and a possible later comment pass on the netlist — all described narratively in the chat; the Appendices show the captured bodies.
- **F8** — no cost data.
- **F9** — simulation evidence only; idealised models; bench confirmation required (T10–T15).
- **F10** — schematic SVG/PNG artifacts not included (generator script only).
- **F11** — datasheet figures retrieved by web search during the session (SNVS499 Rev. I; TI E2E 662124); search pages not archived.

*End of report.*

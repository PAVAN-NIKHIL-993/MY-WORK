# ESC Throttle Generator — 555 Timer Master Pin-Out Connection Table — Project Report

**Document type:** Publication-grade technical report refined from a complete chat
**Domain:** 555 timer · ESC/PWM throttle control (1.0–2.0 ms @ 50 Hz) · brushless power wiring · node verification
**Source:** User-pasted chat — "Esc" (responder: Max)
**Refined:** 2026-12-07

---

## 1. Abstract

This report presents the **complete master pin-out connection table — every pin of every component** — for a **555 timer ESC throttle-generator circuit**: an NE555-style timer producing an **active-HIGH PWM pulse of 1.0–2.0 ms at 50 Hz** into an ESC's servo signal wire, powered from the **ESC's internal BEC (+5 V)** for the logic and a **12 V battery** (thick wires only) for the motor. All **34 connection rows** are reconstructed from the paste's fused table (Flag F2) covering the 555 (Pins 1–8), **R1 10 kΩ potentiometer** (rheostat-wired throttle), **R3 15 kΩ** (sets ~1.04 ms minimum pulse), **R2 270 kΩ** (sets ~18.7 ms LOW → 50 Hz), **D1 1N4148** (charge bypass / discharge isolation), **C1 100 nF** (timing ramp), **C2 10 nF** (CTRL bypass), the ESC's thin servo wires (SIG/+5 V BEC/GND), thick power wires (+12 V/GND), three motor phases, the 12 V battery, and the brushless motor. The **five-node verification checklist** (+5 V rail, Node A discharge junction, Node B timing junction, GND bus, isolated +12 V rail) and the **charge/discharge current-flow paths** are preserved verbatim; key warnings — **"5V ONLY — never 12V!"** at Pin 8, **"12V ONLY, do NOT connect to 555"** at the thick red wire, and the **mandatory common ground** — are carried into Precautions. Ten flags (F1–F10) record the paste artifacts and missing content (no schematic, no value derivations, no BEC budget, no costs).

---

## 2. Aim and Objectives

### 2.1 Aim

To document **every pin of every component** of the ESC throttle-generator circuit as a single authoritative connection table, verified against a node checklist and current-flow summary, so the circuit can be built and debugged pin-for-pin.

### 2.2 Objectives

1. Reconstruct the 34-row master pin-out table with all connects-to lists and notes intact.
2. Summarize the five electrical nodes as a verification checklist.
3. State the charge/discharge current-flow phases with the diode's role.
4. Consolidate component list, timing parameters, and safety rules (5 V vs 12 V domains).

---

## 3. Originating User Question (verbatim)

**Chat title:** "Esc"

The chat is a single technical answer (responder: **Max**) with no separate question text beyond the title (Flag F1). It opens with the heading **"Complete Master Pin-Out Connection Table — Every Pin of Every Component"**, followed by the **"Electrical Node Summary (Verification Checklist)"** and the **"Current Flow Summary"**.

---

## 4. Requirement Statement — Must / Must Not

### 4.1 Must

- Cover **every pin of every component**: 555 (8 pins), R1 (3 pins), R3 (2 legs), D1 (anode/cathode), R2 (2 legs), C1/C2 (+/−), ESC thin (3 wires), ESC thick (2 wires), ESC motor (3 phases), battery (±), motor (3 wires) — 34 rows.
- Signal spec: **Active-HIGH PWM, 1.0–2.0 ms @ 50 Hz** from 555 Pin 3 to the ESC's white/orange wire.
- Power split: **logic on the ESC BEC +5 V**; **motor on 12 V thick wires only**.
- Provide a **node verification checklist** (+5 V, Node A, Node B, GND, +12 V) and **current-flow phases**.
- Preserve all timing figures: ~1.04 ms minimum pulse, ~18.7 ms LOW, ⅓/⅔ VCC thresholds.

### 4.2 Must Not

- Must **not** put 12 V on the 555 (**"5V ONLY — never 12V!"**, Pin 8).
- Must **not** feed the ESC thick red wire from anything but the battery (**"12V ONLY, do NOT connect to 555"**).
- Must **not** connect R2 or D1 to Pin 1 (explicit note on row 1).
- Must **not** separate the grounds — the ESC signal requires a **shared GND** with the 555 ("MUST share ground with 555 or signal won't work").

---

## 5. System Overview

| Domain | Elements | Rail |
|---|---|---|
| **Signal generation (logic)** | 555 timer + R1/R2/R3/D1/C1/C2 → PWM to ESC thin white/orange | **+5 V from ESC BEC** (thin red), common GND |
| **Motor power** | 12 V battery → ESC thick red/black → 3-phase output → brushless motor | **+12 V isolated** from the 555 circuit |
| **Interface** | ESC servo connector (SIG, +5 V BEC, GND) | BEC powers the 555; signal is 50 Hz throttle |

The 555 runs as a modified astable whose **charge path** (through R1 wiper → R3 → D1) sets the 1–2 ms HIGH time and whose **discharge path** (through R2 into Pin 7) sets the ~18.7 ms LOW time — together a 20 ms frame (50 Hz) with throttle-shaped pulse width.

---

## 6. Complete Master Pin-Out Connection Table (34 rows, reconstructed)

*(The paste fused the column header with row numbers — e.g., "…Notes / Purpose1555 Timer IC", "…never 12V!9R1" — reconstructed into proper rows; all cell contents unchanged — Flag F2; stray bold markers normalized — Flag F3.)*

| # | Component | Pin / Leg | Pin Name / Polarity | Connects To (Every Node) | Notes / Purpose |
|---|---|---|---|---|---|
| 1 | 555 Timer IC | Pin 1 | GND | Common GND bus → C1 (−), C2 (−), ESC thin Black wire, ESC thick Black wire, 12V Battery (−) | Chip ground reference. **Do NOT connect R2 or D1 here.** |
| 2 | 555 Timer IC | Pin 2 | TRIG (Trigger) | 555 Pin 6, C1 (+), R2 Leg 1, D1 Cathode (striped end) | Fires when voltage drops below ⅓ VCC. Tied to Pin 6. |
| 3 | 555 Timer IC | Pin 3 | OUT (Output) | ESC thin White / Orange signal wire | Active-HIGH PWM pulse, 1.0–2.0 ms @ 50 Hz. |
| 4 | 555 Timer IC | Pin 4 | RESET | 555 Pin 8, +5V Rail (ESC thin Red wire, R1 Pin 1) | Tied HIGH to keep timer always enabled. |
| 5 | 555 Timer IC | Pin 5 | CTRL (Control V) | C2 (+) positive leg → (C2 negative to GND) | Noise bypass on internal ⅔ VCC reference. |
| 6 | 555 Timer IC | Pin 6 | THRESH (Threshold) | 555 Pin 2, C1 (+), R2 Leg 1, D1 Cathode (striped end) | Resets when voltage exceeds ⅔ VCC. Tied to Pin 2. |
| 7 | 555 Timer IC | Pin 7 | DISCH (Discharge) | R2 Leg 2, D1 Anode (non-striped), R3 Leg 2 | Open-collector; sinks to GND internally during LOW phase. |
| 8 | 555 Timer IC | Pin 8 | VCC (+5V) | +5V Rail → ESC thin Red wire, 555 Pin 4, R1 Pin 1 | **5V ONLY — never 12V!** |
| 9 | R1 — 10kΩ Potentiometer | Pin 1 | CCW End Terminal | +5V Rail (ESC thin Red, 555 Pin 8, 555 Pin 4) | Fixed end — receives full +5V. |
| 10 | R1 — 10kΩ Potentiometer | Pin 2 | Wiper (middle) | R3 Leg 1 | Variable output — adjusts charge time (throttle control). |
| 11 | R1 — 10kΩ Potentiometer | Pin 3 | CW End Terminal | Tied to Pin 2 (Wiper) via short jumper | Converts pot to rheostat; prevents open-circuit if wiper lifts. |
| 12 | R3 — 15kΩ Resistor | Leg 1 | — | R1 Pin 2 (Wiper) | Receives variable voltage from pot. |
| 13 | R3 — 15kΩ Resistor | Leg 2 | — | Node A → 555 Pin 7, D1 Anode, R2 Leg 2 | Sets minimum pulse width (~1.04 ms). |
| 14 | D1 — 1N4148 Diode | Anode | Non-striped end | Node A → 555 Pin 7, R2 Leg 2, R3 Leg 2 | Forward-biased during charge — bypasses R2. |
| 15 | D1 — 1N4148 Diode | Cathode | Striped end (band) | Node B → 555 Pin 2, 555 Pin 6, C1 (+), R2 Leg 1 | Reverse-biased during discharge — isolates R2 from charge path. |
| 16 | R2 — 270kΩ Resistor | Leg 1 | — | Node B → 555 Pin 2, 555 Pin 6, C1 (+), D1 Cathode | Discharge path from C1. |
| 17 | R2 — 270kΩ Resistor | Leg 2 | — | Node A → 555 Pin 7, D1 Anode, R3 Leg 2 | Sets LOW time (~18.7 ms → 50 Hz). |
| 18 | C1 — 100nF Capacitor | Positive (+) | Longer leg / marked | Node B → 555 Pin 2, 555 Pin 6, R2 Leg 1, D1 Cathode | Main timing capacitor. |
| 19 | C1 — 100nF Capacitor | Negative (−) | Shorter leg / marked | Common GND bus → 555 Pin 1, C2 (−), ESC thin Black, Battery (−) | Ground reference for timing ramp. |
| 20 | C2 — 10nF Capacitor | Positive (+) | Longer leg / marked | 555 Pin 5 (CTRL) **only** | Decoupling / noise filter. |
| 21 | C2 — 10nF Capacitor | Negative (−) | Shorter leg / marked | Common GND bus → 555 Pin 1, C1 (−), ESC thin Black, Battery (−) | Ground reference for bypass. |
| 22 | ESC Servo Connector (thin wires) | White / Orange | SIG (Signal Input) | 555 Pin 3 (OUT) | Receives 50 Hz PWM throttle command. |
| 23 | ESC Servo Connector (thin wires) | Red | +5V (BEC Output) | +5V Rail → 555 Pin 8, 555 Pin 4, R1 Pin 1 | Supplies regulated 5 V from ESC's internal BEC. |
| 24 | ESC Servo Connector (thin wires) | Black / Brown | GND | Common GND bus → 555 Pin 1, C1 (−), C2 (−), Battery (−) | **MUST share ground with 555 or signal won't work.** |
| 25 | ESC Power Input (thick wires) | Thick Red | +12V Input | 12V Battery Positive (+) | **High current — 12V ONLY, do NOT connect to 555.** |
| 26 | ESC Power Input (thick wires) | Thick Black | GND / Return | 12V Battery Negative (−) + Common GND bus | Completes high-current return path. |
| 27 | ESC Motor Output (thick wires) | Phase A | — | Brushless Motor wire 1 | Order irrelevant — swap any two to reverse rotation. |
| 28 | ESC Motor Output (thick wires) | Phase B | — | Brushless Motor wire 2 | — |
| 29 | ESC Motor Output (thick wires) | Phase C | — | Brushless Motor wire 3 | — |
| 30 | 12V Battery / PSU | Positive (+) | — | ESC thick Red wire **only** | Main power source. |
| 31 | 12V Battery / PSU | Negative (−) | — | ESC thick Black wire + Common GND bus (555 Pin 1, C1 −, C2 −, ESC thin Black) | Single-point common ground. |
| 32 | Brushless Motor | Wire 1 | Phase A | ESC Phase A | — |
| 33 | Brushless Motor | Wire 2 | Phase B | ESC Phase B | — |
| 34 | Brushless Motor | Wire 3 | Phase C | ESC Phase C | — |

---

## 7. Electrical Node Summary (Verification Checklist, verbatim)

| Node | Voltage | All Pins/Legs at This Node |
|---|---|---|
| **+5V Rail** | 5 V DC | ESC thin Red • 555 Pin 8 • 555 Pin 4 • R1 Pin 1 |
| **Node A** (Discharge Junction) | 0–5 V switching | 555 Pin 7 • R2 Leg 2 • R3 Leg 2 • D1 Anode |
| **Node B** (Timing Junction) | 0–5 V ramp | 555 Pin 2 • 555 Pin 6 • C1 (+) • R2 Leg 1 • D1 Cathode |
| **GND Bus** | 0 V | 555 Pin 1 • C1 (−) • C2 (−) • ESC thin Black • ESC thick Black • Battery (−) |
| **+12V Rail** | 12 V DC | Battery (+) • ESC thick Red **(isolated from 555 circuit)** |

---

## 8. Current Flow Summary (verbatim)

**CHARGE phase (Output HIGH, 1–2 ms):**

```text
+5V → R1 (wiper) → R3 → D1 (forward) → C1 (+) → GND
```

**DISCHARGE phase (Output LOW, ~18.7 ms):**

```text
C1 (+) → R2 → 555 Pin 7 (internal switch to GND)
```

*(D1 is reverse-biased and blocks the charge resistors from affecting discharge time.)*

---

## 9. Apparatus / Component List

| Ref | Component | Value / Spec | Role |
|---|---|---|---|
| U1 | 555 Timer IC | 555-type (NE555/LM555 class) | PWM pulse generator, 1.0–2.0 ms @ 50 Hz |
| R1 | Potentiometer | 10 kΩ (3 terminals) | Throttle adjustment; wired as rheostat (CW jumpered to wiper) |
| R3 | Resistor | 15 kΩ | Charge path from wiper; sets minimum pulse width ~1.04 ms |
| R2 | Resistor | 270 kΩ | Discharge path; sets LOW time ~18.7 ms → 50 Hz |
| D1 | Diode | 1N4148 | Charge bypass of R2 / discharge isolation of charge path |
| C1 | Capacitor | 100 nF (polarized usage: + at Node B) | Main timing capacitor (0–5 V ramp) |
| C2 | Capacitor | 10 nF | CTRL (Pin 5) noise bypass |
| — | ESC | Servo-input brushless ESC with internal BEC (+5 V) | Signal + BEC power (thin), 12 V power (thick), 3-phase motor out |
| — | Battery / PSU | 12 V | Motor power only (thick red/black) |
| — | Brushless Motor | 3-wire | Phases A/B/C; any-two-swap reverses rotation |

---

## 10. Theory of Operation

1. **Throttle-shaped astable.** Pins 2 and 6 are tied (TRIG+THRESH on Node B with C1), Pin 4 tied HIGH, Pin 5 bypassed by C2 — a standard 555 timing core whose charge and discharge resistances are deliberately separated.
2. **Separate charge path (HIGH time).** Current flows `+5V → R1 wiper → R3 → D1 forward → C1 (+) → GND`; D1 bypasses R2 during charge, so the 1–2 ms HIGH window is set by R1+R3 (R3 fixing the ~1.04 ms floor).
3. **Separate discharge path (LOW time).** C1 discharges `C1 (+) → R2 → Pin 7 (internal open-collector switch to GND)`; D1 is reverse-biased and "blocks the charge resistors from affecting discharge time" — so R2 alone sets ~18.7 ms LOW.
4. **Frame rate.** HIGH (1–2 ms) + LOW (~18.7 ms) ≈ 20 ms → **50 Hz**, the standard servo/ESC throttle frame; pulse width carries the throttle command (1.0–2.0 ms active-HIGH).
5. **Thresholds.** Trigger fires below ⅓ VCC, threshold resets above ⅔ VCC; Node B is the 0–5 V ramp; Node A switches 0–5 V as Pin 7 sinks.
6. **Two isolated power domains.** The 555 runs entirely from the ESC BEC's +5 V; the 12 V battery feeds only the ESC's thick input. The domains meet only at the **single-point common ground** (and through the signal reference), which the source requires for the signal to work.
7. **Rheostat safety.** R1's CW end jumpered to the wiper converts the pot to a rheostat and "prevents open-circuit if wiper lifts."

---

## 11. Timing and Signal Parameters (as stated)

| Parameter | Value | Set by |
|---|---|---|
| Output pulse | Active-HIGH, 1.0–2.0 ms | R1 (throttle) + R3 floor |
| Frame rate | 50 Hz (~20 ms) | HIGH + LOW sum |
| Minimum pulse width | ~1.04 ms | R3 15 kΩ (row 13) |
| LOW time | ~18.7 ms → 50 Hz | R2 270 kΩ (row 17) |
| Trigger threshold | below ⅓ VCC | 555 internal |
| Reset threshold | above ⅔ VCC | 555 internal (CTRL bypassed by C2) |
| Node A / Node B swing | 0–5 V (switching / ramp) | +5 V rail domain |

---

## 12. 555 Pin Quick Reference (from rows 1–8)

| Pin | Name | Ties to | One-line note |
|---|---|---|---|
| 1 | GND | GND bus (C1 −, C2 −, ESC blacks, battery −) | Ground reference; no R2/D1 here |
| 2 | TRIG | Pin 6, C1 (+), R2 Leg 1, D1 cathode | Fires below ⅓ VCC |
| 3 | OUT | ESC thin white/orange | 1.0–2.0 ms @ 50 Hz active-HIGH |
| 4 | RESET | Pin 8 / +5 V rail | Tied HIGH, always enabled |
| 5 | CTRL | C2 (+) only (C2 − to GND) | Bypasses ⅔ VCC reference |
| 6 | THRESH | Pin 2 (same node as TRIG) | Resets above ⅔ VCC |
| 7 | DISCH | R2 Leg 2, D1 anode, R3 Leg 2 (Node A) | Open-collector sink in LOW phase |
| 8 | VCC | +5 V rail (ESC thin red, Pin 4, R1 Pin 1) | **5V ONLY — never 12V!** |

---

## 13. Features

- Single authoritative table: **34 rows covering every pin/leg of every component** with full connects-to lists.
- **Five-node verification checklist** with expected voltages for bench probing.
- **Charge/discharge current-flow paths** showing exactly how the diode splits timing duties.
- Clear **power-domain split**: BEC +5 V logic vs isolated +12 V motor rail.
- Built-in safety notes (5 V-only Pin 8, 12 V-only thick red, mandatory shared ground, single-point grounding).
- Rheostat-jitter protection on the throttle pot (CW jumper).
- Motor-phase flexibility (swap any two wires to reverse) documented.

---

## 14. Advantages

- **Pin-for-pin buildability** — every node lists all attached pins, so wiring can be checked in either direction (component → node or node → components).
- **Self-verifying** — the node checklist gives measurable voltages (5 V, 0 V, 0–5 V switching/ramp) for multimeter confirmation.
- **Two-domain safety by construction** — 12 V physically confined to thick wires; 555 sees only BEC 5 V.
- **Stable 50 Hz frame** with throttle range 1.0–2.0 ms — the ESC-standard servo format.
- **Diode-separated timing** keeps discharge (~18.7 ms) independent of the throttle resistors — frequency stays put while pulse width varies.
- **Common-ground discipline** stated explicitly — the classic failure mode ("signal won't work") is called out.
- **Reversible motor direction** needs no extra parts (swap two phases).

---

## 15. Disadvantages and Limitations

- **No schematic graphic** — the deliverable is tabular/netlist-style; no drawn circuit is provided (Flag F4).
- **No value derivations** — ~1.04 ms and ~18.7 ms are stated outcomes; the arithmetic behind R3/R2/C1 selection is not shown (Flag F5).
- **No BEC power budget** — the ESC's +5 V must supply the 555 and R1 chain, but BEC current capability is not specified (Flag F6).
- **Polarized C1 usage** — C1 is a 100 nF timing cap with defined +/− legs (electrolytic-style guidance); dielectric/tolerance not stated.
- **No BOM or costs** (Flag F7).
- **Upper throttle bound not derived** — how the pot reaches the 2.0 ms maximum is implied, not calculated (Flag F8).
- **555 output drive into ESC input** — input impedance/loading of the ESC signal pin is not discussed.

---

## 16. Precautions

1. **555 supply is +5 V only** — row 8: "**5V ONLY — never 12V!**" Never wire Pin 8 to the battery.
2. **Thick red wire is 12 V ONLY** — row 25: "do NOT connect to 555." The +12 V rail is "isolated from 555 circuit."
3. **Shared ground is mandatory** — row 24: "MUST share ground with 555 or signal won't work"; use the single-point common ground of row 31.
4. **Do NOT connect R2 or D1 to Pin 1** — explicit note on row 1; they belong to Node A/Node B.
5. **Observe diode polarity** — cathode = striped end to Node B; anode = non-striped to Node A (rows 14–15).
6. **Observe capacitor polarity** — C1 (+) to Node B, C2 (+) to Pin 5 only; negatives to the GND bus (rows 18–21).
7. **Jumper R1 CW end to wiper** — row 11: prevents an open circuit if the wiper lifts (throttle glitch protection).
8. **High-current path discipline** — battery and motor currents flow only through thick wires and the ESC; the thin servo wires carry signal + BEC 5 V only.
9. **Motor phase swapping is safe** — any two wires may be swapped to reverse rotation (row 27); order is otherwise irrelevant.

---

## 17. Enhancements, Advancements, and Future-Proofing

### 17.1 Enhancements Directly Implied by the Source

- **Add a schematic** alongside the table (Flag F4) and the R/C derivations for ~1.04 ms / ~18.7 ms (Flag F5).
- **State the BEC's +5 V rating** and confirm it covers the 555 + R1 chain (Flag F6).
- **Add a BOM with costs** (Flag F7) and the 2.0 ms full-throttle calculation (Flag F8).

### 17.2 Advancements Represented in the Source

- **Diode-steered dual timing paths** — independent HIGH/LOW networks in one 555 (charge via R3/D1, discharge via R2), the mechanism that keeps 50 Hz stable across the throttle range.
- **BEC-powered logic** — the ESC's own regulator runs the timer, eliminating a second logic supply.
- **Node-level verification methodology** — five named nodes with expected voltages as a debug checklist.
- **Rheostat fail-safe wiring** on the throttle pot.

### 17.3 Future-Proofing

- The +12 V rail is explicitly isolated, so a higher-voltage battery/ESC class can change without touching the 555 domain (only the thick-wire section).
- The node names (A, B, +5V, GND, +12V) give a stable reference for any later additions (e.g., a direction switch on another 555 output, filtering on SIG).
- The 1.0–2.0 ms @ 50 Hz contract with the ESC is the standard servo format — compatible with RC receivers or a microcontroller PWM if the 555 is ever replaced.

---

## 18. Cost Analysis

The chat contains **no pricing figures** — it documents wiring only (555, 10 kΩ pot, 15 kΩ, 270 kΩ, 1N4148, 100 nF, 10 nF, ESC, 12 V battery, brushless motor). No costs are invented here (Flag F7).

---

## 19. User Questions and Doubts

### 19.1 Asked in the Chat (verbatim)

**Q.** "Esc" — title-only request; the answer delivers the complete master pin-out connection table, node verification checklist, and current-flow summary (Flag F1).

### 19.2 Questions This Guide Answers

**Q1. What does each 555 pin connect to?**
**A.** See the 8-row quick reference (§12) and full table rows 1–8 — e.g., Pin 3 → ESC white/orange; Pin 7 → R2/D1 anode/R3 (Node A); Pins 2+6 tied to C1 (+) (Node B).

**Q2. Where does the 555 get its power?**
**A.** The ESC's BEC — thin red wire → +5 V rail → Pin 8, Pin 4, R1 Pin 1. Row 8: "5V ONLY — never 12V!"

**Q3. Where does 12 V go?**
**A.** Thick red only, from the battery (+); thick black returns to battery (−) and the common GND bus. "Do NOT connect to 555."

**Q4. What generates the throttle pulse?**
**A.** Charge: `+5V → R1 (wiper) → R3 → D1 (forward) → C1 (+) → GND` during the 1–2 ms HIGH; discharge: `C1 (+) → R2 → Pin 7` during ~18.7 ms LOW; D1 isolates the paths so R2 fixes the frame (50 Hz) while R1+R3 shape the pulse.

**Q5. What are the five verification nodes?**
**A.** +5V rail (5 V), Node A (0–5 V switching), Node B (0–5 V ramp), GND bus (0 V), +12V rail (12 V, isolated from the 555) — §7.

**Q6. Why is R1's third pin jumpered?**
**A.** CW end tied to the wiper converts the pot to a rheostat and prevents an open circuit if the wiper lifts (row 11).

**Q7. Which wire carries the signal?**
**A.** ESC thin white/orange ← 555 Pin 3 (50 Hz, 1.0–2.0 ms active-HIGH); the black/brown thin wire must share ground with the 555 (row 24).

**Q8. How do I reverse the motor?**
**A.** Swap any two of the three motor phase wires (row 27).

---

## 20. Open Items, Placeholders, and Contradictions (flags)

| ID | Type | Item | Detail |
|---|---|---|---|
| F1 | Format | Title-only request | The chat title is just "Esc"; the answer's content (pin-out tables) defines the report. |
| F2 | Paste artifact | Fused table header + row numbers | Header arrived as "…Notes / Purpose1555 Timer IC…" and rows merged ("…never 12V!9R1"); reconstructed into 34 clean rows, contents unchanged. |
| F3 | Paste artifact | Truncated bold markers | Bold spans cut across row boundaries (e.g., row 8's "**5V ONLY — never 12V!**"); bold re-applied within rows. |
| F4 | Missing content | No schematic diagram | Only tabular/netlist connections; no drawn circuit in the chat. |
| F5 | Missing content | No R/C derivations | ~1.04 ms (R3) and ~18.7 ms (R2 → 50 Hz) are stated as outcomes; the formulas/numbers behind them are absent. |
| F6 | Missing spec | BEC power budget | ESC internal BEC supplies the +5 V rail; its current rating vs the 555 load is not given. |
| F7 | Scope note | No cost data | No BOM prices appear in the chat; §18 records this rather than inventing figures. |
| F8 | Missing derivation | 2.0 ms upper bound | The 1.0–2.0 ms range is specified; how R1 full-scale reaches 2.0 ms is not calculated. |
| F9 | Note | C1 polarity guidance | C1 (100 nF) is given polarized leg guidance ("Longer leg / marked"); dielectric/tolerance unspecified — preserved as stated. |
| F10 | Note | 555 type unspecified | The IC is called "555 Timer IC" (bipolar/neither CMOS variant named); speed/power implications not discussed. |

---

## 21. Refinement Summary

### 21.1 Structural changes made

- Reordered the single-answer chat into a publication-grade report: Abstract → Aim/Objectives → Verbatim Title → Must/Must-Not → System Overview → reconstructed 34-row master table → node checklist → current-flow → component list → theory → timing parameters → 555 quick reference → Features → Advantages → Disadvantages → Precautions → Enhancements/Future-Proofing → Cost note → Q&A → Flags → this summary.
- **De-fused the paste's table** (F2): the header text and embedded row numbers ("…Purpose1…", "…12V!9R1") were split back into a proper six-column, 34-row table with no content changes; truncated bold (F3) re-scoped per row.
- Kept the node checklist and current-flow blocks verbatim (including the parenthetical diode note).
- Added labeled sections the source implied: Requirements, System Overview, Component List, Theory, Timing Parameters, 555 Quick Reference, Precautions, Q&A, Flags — all grounded in the pasted chat.

### 21.2 Redundancies consolidated

- The GND bus membership appears in rows 1, 19, 21, 24, 26, 31 and the node table — the §7 checklist is authoritative; rows cross-reference it.
- The +5 V rail membership (ESC thin red, Pin 8, Pin 4, R1 Pin 1) appears in rows 4, 8, 9, 23 — collected once in §7.
- Timing figures (1.0–2.0 ms, ~1.04 ms, ~18.7 ms, 50 Hz, ⅓/⅔ VCC) appear in the table, theory, and parameters — centralized in §11 with cross-references.
- The diode's dual role is described in rows 14–15, the current-flow note, and §10 — explained once in §10, referenced elsewhere.
- 555 pin data is given in rows 1–8 and again as the quick reference (§12) — the quick reference is a compact projection of the same rows.

### 21.3 Ambiguities, contradictions, and incomplete placeholders found in the source

- **F1** — title-only "Esc" request.
- **F2** — table header fused with row numbers by the paste.
- **F3** — bold markers truncated across rows.
- **F4** — no schematic graphic.
- **F5** — no derivations for the stated timing outcomes.
- **F6** — BEC +5 V current capability unstated.
- **F7** — no BOM/cost data.
- **F8** — 2.0 ms upper bound not derived.
- **F9** — C1 dielectric/tolerance unspecified despite polarity guidance.
- **F10** — 555 variant (bipolar vs CMOS) unspecified.

*End of report.*

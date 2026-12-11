# XL4015 / LM358 Buck Module — Constant Current (CC) Regulation Loop — Project Report

**Document type:** Publication-grade technical report refined from a complete chat
**Domain:** DC-DC buck converters · constant-current/constant-voltage (CC/CV) regulation · op-amp comparator control
**Source:** User-pasted chat — "buck" (responder: Max)
**Refined:** 2026-12-07

---

## 1. Abstract

This report presents the **exact circuit schematic and voltage values for the Constant Current (CC) regulation loop used on the XL4015 / LM358 buck module**. A **1.25 V reference rail** (from the XL4015 FB/Ref) is scaled by a fixed resistor **R_ref** to feed the high side of a **10 kΩ CC potentiometer**; the pot's wiper delivers the adjustable setpoint **V_set (0.00 V – 0.25 V)** to the **LM358 comparator's non-inverting input (Pin 3, +)**, while a **0.05 Ω shunt resistor** develops **V_sense (0.00 V – 0.25 V)** from the output current at the inverting input (Pin 2, −). The comparator output (Pin 1) passes through a **blocking diode** into the **XL4015 Feedback (FB) pin**: below the setpoint the diode blocks and the module stays in **Constant Voltage mode**; at or above the setpoint the output goes HIGH (> 1.25 V), the XL4015 sees FB > 1.25 V, immediately narrows its PWM, and forces the output voltage down until **V_sense exactly equals V_set** — a hard **0 A to 5 A current limit** (0.05 Ω × 5 A = 0.25 V), adjustable with the pot's brass screw. Every node voltage, equation, and control-state statement from the source is preserved; open items (unquantified R_ref, unspecified diode/LM358 supply, pot-range tension) are flagged in §17.

---

## 2. Aim and Objectives

### 2.1 Aim

To document **exactly** how the Constant Current regulation loop of the XL4015 / LM358 buck module works — the schematic, the voltage at every pin/node, the mathematical proof of the limits, and the comparator's control action — so the CC behavior is fully understood and verifiable.

### 2.2 Objectives

1. Present the exact CC-loop schematic (reference rail → pot → LM358 comparator → diode → XL4015 FB; shunt from output to GND).
2. Give the voltage value range at each pin/node with how it is created.
3. Prove the limits mathematically (V = I × R on the 0.05 Ω shunt; pot end-stop voltages).
4. Explain both control states: normal Constant Voltage operation and current-limit takeover.

---

## 3. Originating User Question (verbatim)

**Chat title:** "buck"

The chat is a single technical answer (responder: **Max**) with no separate question text beyond the title — it addresses the CC regulation loop of an XL4015 / LM358 buck module (Flag F1).

**Opening statement (verbatim):** "Here is the exact circuit schematic and voltage values for the Constant Current (CC) regulation loop used on this XL4015 / LM358 buck module."

---

## 4. Requirement Statement — Must / Must Not

### 4.1 Must

- The loop must sense output current across a **0.05 Ω shunt** (V = I × R).
- The setpoint must be adjustable from **0.00 V to 0.25 V** at the LM358 Pin 3 (+) via a **10 kΩ** CC pot (brass screw).
- The current limit must map to **0 A (0.00 V) … 5 A (0.25 V)**.
- The comparator output must reach the **XL4015 FB pin through a diode** so it can only *add* signal, never drag FB low.
- When the limit is reached, the XL4015 must reduce PWM until **V_sense exactly equals V_set**.

### 4.2 Must Not

- Must **not** interfere with regulation while below the setpoint — the blocking diode must prevent signal transmission when the LM358 output is LOW (0 V), leaving the XL4015 in **Constant Voltage Mode**.
- Must **not** exceed the documented 5 A maximum limit (0.25 V across 0.05 Ω).

---

## 5. System Architecture — Exact Schematic Diagram

### 5.1 Schematic (verbatim from the source)

```text
  1.25V Reference Rail (from XL4015 FB / Ref)
          │
          ├───[ Resistor R_ref ]─── (Limits max adjustment range)
          │
          ▼
   ┌─────────────┐
   │ High Pin (3)│  <--- High Voltage Side of Pot (~0.25V to 0.5V)
   │             │
   │  CC POT     │─── Wiper Pin (2) ───┐ (Adjustable V_ref: 0V to 0.25V)
   │  (10kΩ)     │                     │
   │             │                     │
   │ Low Pin  (1)│                     │
   └─────────────┘                     │
          │                            │
         GND                           │
                                       │
                                       ▼
                              ┌─────────────────┐
                              │  LM358 Op-Amp   │
                              │   (Comparator)  │
                              │                 │
    V_ref (Set Voltage) ─────>│   Pin 3 (+)     │
                              │                 │  Output (Pin 1)
                              │                 ├───────[ Diode ]─────> To XL4015
    V_sense (Shunt) ─────────>│   Pin 2 (-)     │                       FB Pin
                              └─────────────────┘
                                       ▲
                                       │
                                       │
  Output Current (I_out) ───> [ Shunt Resistor ] ───> GND
                               (R_shunt = 0.05Ω)
```

### 5.2 Block Roles

| Block | Role (from source) |
|---|---|
| 1.25 V Reference Rail | Source rail (from XL4015 FB / Ref) for the adjustment network |
| R_ref (fixed resistor) | Scales the rail down and **limits the maximum adjustment range** |
| CC POT (10 kΩ) | Adjustable divider: Pin 3 high (~0.25–0.50 V), Pin 1 to GND, Pin 2 wiper → setpoint 0–0.25 V, adjusted by brass screw |
| LM358 (comparator) | Compares V_set (Pin 3, +) against V_sense (Pin 2, −); output on Pin 1 |
| Blocking diode | One-way gate from Pin 1 to the XL4015 FB pin — blocks when output is LOW |
| Shunt resistor (0.05 Ω) | Converts output current into V_sense (V = I × R) |
| XL4015 | Buck regulator whose FB > 1.25 V triggers PWM narrowing (current limit) |

---

## 6. Apparatus

| Component | Specification (from source) | Function |
|---|---|---|
| Buck regulator | **XL4015** | Main power stage; FB pin receives CC correction through the diode |
| Reference | **1.25 V** rail (XL4015 FB/Ref) | Sets the adjustment chain's input |
| Fixed resistor | **R_ref** (value not given — Flag F4) | Scales reference; limits max adjustment range |
| Potentiometer | **CC POT, 10 kΩ** with **brass screw** | Sets V_set 0–0.25 V (0–5 A) |
| Op-amp | **LM358** used as comparator | Error detector (V_set vs V_sense) |
| Shunt resistor | **0.05 Ω** | Current-sense element (I_out → V_sense) |
| Diode | Type not specified (Flag F6) | Blocks Pin-1 LOW from affecting FB; passes HIGH into FB |

---

## 7. Pin Configuration and Exact Voltage Breakdown

### 7.1 Voltage Table (verbatim)

| Node / Location | Pin Connection | Voltage Value Range | How it is Created |
|---|---|---|---|
| High Side of Pot | Potentiometer Pin 3 | ~0.25V – 0.50V | Scaled down from the main 1.25V reference via a fixed resistor. |
| Low Side of Pot | Potentiometer Pin 1 | 0.00V (GND) | Connected to Circuit Ground. |
| Pot Wiper (Reference) | LM358 Pin 3 (+) | 0.00V to 0.25V | Variable voltage adjusted by turning the brass screw. |
| Current Sense Node | LM358 Pin 2 (-) | 0.00V to 0.25V | Generated across the 0.05Ω shunt resistor (V = I × R). |

### 7.2 Connection Map

| From | To |
|---|---|
| 1.25 V reference rail | R_ref → Pot Pin 3 (high side) |
| Pot Pin 1 | GND |
| Pot Pin 2 (wiper) | LM358 Pin 3 (+) — V_ref / set voltage |
| I_out through 0.05 Ω shunt to GND | LM358 Pin 2 (−) — V_sense |
| LM358 Pin 1 (output) | Diode → XL4015 FB pin |

---

## 8. Theory and Working Principle

1. **Current sensing:** the output current flows through the **0.05 Ω shunt** to ground, developing **V_sense = I × R** — a direct analog of the load current (0 A → 0.00 V, 5 A → 0.25 V).
2. **Setpoint generation:** the 1.25 V reference is scaled by **R_ref** onto the pot's high side; the wiper picks off **V_set between 0.00 V and 0.25 V** as the brass screw is turned (counter-clockwise = 0 A limit, clockwise = 5 A limit).
3. **Comparison:** the LM358 acts as a comparator — V_set on (+), V_sense on (−).
4. **Two-state control (source's control law):**
   - **V_sense < V_set — normal operation:** LM358 output (Pin 1) stays **LOW (0 V)**; the **blocking diode prevents signal transmission**; the XL4015 remains in **Constant Voltage Mode**.
   - **V_sense ≥ V_set — current limit reached:** Pin 1 goes **HIGH (> 1.25 V)**; current flows **through the diode directly into the XL4015 Feedback (FB) pin**; the XL4015 detects **FB > 1.25 V** and **immediately reduces its pulse width (PWM)**, forcing the output voltage down until **V_sense exactly equals V_set**.

---

## 9. Mathematical Proof of Voltages (verbatim, rendering normalized)

### 9.1 Current Sensing (V_sense)

- Board shunt resistor = **0.05 Ω**
- At 0 A output: `V_sense = 0 A × 0.05 Ω = 0.00 V`
- At 5 A output (Max Limit): `V_sense = 5 A × 0.05 Ω = 0.25 V`

### 9.2 Potentiometer Reference Voltage (V_set)

- Turning the pot fully **counter-clockwise** sets Pin 3 (+) to **0.00 V** (**0 A limit**).
- Turning the pot fully **clockwise** sets Pin 3 (+) to **0.25 V** (**5 A limit**).

*(The source's duplicated math-rendering fragments — e.g., "0.05 Ω 0.05Ω", "V sense ​ =0A×0.05Ω=0.00V" — were normalized to single plain equations; values unchanged — Flag F2.)*

---

## 10. Operating Modes (Comparator Control States)

| State | Condition | LM358 Pin 1 | Diode | XL4015 Behavior |
|---|---|---|---|---|
| **Constant Voltage (normal)** | V_sense < V_set | LOW (0 V) | Blocks signal transmission | Remains in Constant Voltage Mode |
| **Current Limit (CC)** | V_sense ≥ Vset | HIGH (> 1.25 V) | Passes current into FB pin | Detects FB > 1.25 V → immediately reduces PWM → output voltage forced down until V_sense = V_set |

**Closed-loop summary:** the loop holds `I_out × 0.05 Ω ≤ V_set` — i.e., `I_out ≤ V_set / 0.05`, giving **0 A to 5 A** as V_set sweeps 0.00 V → 0.25 V.

---

## 11. Features

- Exact, node-by-node voltage table for the whole CC network (pot pins, comparator inputs, shunt node).
- Mathematical proof tying the 0.05 Ω shunt and pot end-stops to the 0 A / 5 A limits.
- Diode-isolated correction path: CC engages only at the limit, otherwise CV mode is untouched.
- Simple two-terminal adjustment: brass screw on a 10 kΩ pot sets the full current range.
- Comparator-style LM358 use with both inputs in the 0–0.25 V band (ground-referenced sense).
- Documented XL4015 FB threshold behavior (FB > 1.25 V → PWM reduction).

---

## 12. Advantages

- **Precise, auditable limits** — the 5 A cap follows directly from V = I × R (5 × 0.05 = 0.25 V), matching the pot's wiper range.
- **Non-intrusive in CV mode** — the blocking diode keeps the CC branch silent until the setpoint is reached, so voltage regulation is unaffected.
- **Smooth, continuous adjustment** — 0–5 A via one screw (0.00–0.25 V across a 10 kΩ pot).
- **Fast takeover** — the source states the XL4015 "immediately" narrows PWM once FB > 1.25 V.
- **Minimal parts** — reference rail, one fixed resistor, pot, LM358, shunt, diode.
- **Ground-referenced sensing** — shunt to GND gives a simple 0–0.25 V sense window.

---

## 13. Disadvantages and Limitations

- **Hard 5 A ceiling** — the documented range stops at 5 A (0.25 V across 0.05 Ω); higher currents need a different shunt/setpoint (not covered in the source).
- **R_ref is unquantified** — the fixed resistor that "limits max adjustment range" has no value, so the high-side voltage (~0.25–0.50 V) is a range, not a number (Flags F3, F4).
- **Pot-range tension in the source** — the high side is quoted ~0.25–0.50 V while the wiper range is stated 0.00–0.25 V; a 0.50 V high side would allow a 0.50 V wiper (10 A) unless R_ref truly caps it — the reconciliation is not quantified (Flag F3).
- **LM358 supply rail not stated** — the "> 1.25 V" HIGH output implies a supply comfortably above 1.25 V, which the source does not give (Flag F5).
- **Diode unspecified** — type/part number and forward-drop effects on the FB injection are not documented (Flag F6).
- **Shunt rating unknown** — at the 5 A limit the 0.05 Ω shunt dissipates **1.25 W** (derived: I²R = 5² × 0.05); the source does not state the resistor's power rating or tolerance (Flag F7).
- **Single-loop design** — no thermal protection, current readout, or foldback behavior is described in the source.

---

## 14. Precautions

1. **Respect the 5 A maximum limit** — it is defined by 0.25 V across the 0.05 Ω shunt; do not assume headroom beyond it.
2. **Turn the brass screw to set current deliberately** — fully counter-clockwise = 0 A limit, fully clockwise = 5 A limit (source's end-stop definition).
3. **Keep the blocking diode in the Pin-1 → FB path** — without it, a LOW comparator output would drag the XL4015 FB node and disrupt CV regulation.
4. **Do not defeat the shunt-to-GND return** — V_sense depends on I_out flowing through 0.05 Ω to ground.
5. **Verify the LM358 supply can drive > 1.25 V** before relying on the current-limit state (source states HIGH > 1.25 V; rail unspecified — Flag F5).
6. **Size the shunt for the dissipation at limit** — derived 1.25 W at 5 A; use an appropriately rated part (source silent on rating — Flag F7).
7. **Confirm R_ref's value when building or modifying** — it bounds the high-side voltage and therefore the achievable wiper range (Flags F3, F4).

---

## 15. Enhancements, Advancements, and Future-Proofing

### 15.1 Enhancements Directly Implied by the Source

- **Quantify R_ref** and the LM358 supply rail so the "~0.25–0.50 V" high-side range and "> 1.25 V" HIGH level become exact numbers (Flags F3–F5).
- **Specify the diode** (type, forward drop) in the FB injection path (Flag F6).
- **Specify shunt rating/tolerance** (derived dissipation 1.25 W at 5 A) to make the 5 A limit reliable (Flag F7).
- **Add current readout** — V_sense is already a linear current signal (0.05 V/A); an amplifier/meter would display I_out directly (derived from the source's V = I × R relationship).

### 15.2 Advancements Represented in the Source

- CC/CV coexistence in one converter: a comparator + diode overlay on the existing FB node — no extra power stage.
- Proportional takeover: once FB > 1.25 V, PWM narrowing holds V_sense exactly at V_set (closed-loop current regulation, not a hard shutdown).

### 15.3 Future-Proofing

- The control law `I_out ≤ V_set / R_shunt` scales to other currents by changing the shunt and/or setpoint span — the architecture stays the same.
- The node-by-node voltage table (§7) is a reusable test plan: probe each listed node to validate any repaired or cloned board.
- Documented FB threshold behavior (1.25 V) is the stable reference for any future CC add-on on XL4015-family modules.

---

## 16. Cost Analysis

The chat contains **no pricing figures** — it documents one CC loop (XL4015, LM358, 10 kΩ pot, R_ref, 0.05 Ω shunt, diode) with no cost data. No costs are invented here (Flag F9).

---

## 17. User Questions and Doubts

### 17.1 Asked in the Chat (verbatim)

**Q.** "buck" — title-only request; the answer delivers the exact CC-loop schematic, voltage table, math proof, and control-state explanation for the XL4015 / LM358 module (Flag F1).

### 17.2 Questions This Guide Answers

**Q1. What is the CC loop made of?**
**A.** 1.25 V reference rail → R_ref → 10 kΩ CC pot → LM358 comparator inputs (set vs sense) → blocking diode → XL4015 FB; 0.05 Ω shunt from I_out to GND (§5).

**Q2. What is the voltage at each pin?**
**A.** Pot Pin 3 ≈ 0.25–0.50 V · Pin 1 = 0.00 V (GND) · Pin 2 wiper = 0.00–0.25 V → LM358 Pin 3 (+) · LM358 Pin 2 (−) = 0.00–0.25 V across the shunt (§7).

**Q3. Why is the limit 5 A?**
**A.** V_sense = I × R = 5 A × 0.05 Ω = 0.25 V, which equals the pot's maximum wiper voltage — so the ceiling is 5 A (§9).

**Q4. How do I set the current limit?**
**A.** Brass screw on the 10 kΩ CC pot: fully counter-clockwise → 0.00 V = 0 A limit; fully clockwise → 0.25 V = 5 A limit (§9.2).

**Q5. What happens below the setpoint?**
**A.** V_sense < V_set → LM358 Pin 1 stays LOW (0 V) → the blocking diode prevents signal transmission → XL4015 stays in Constant Voltage Mode (§8, §10).

**Q6. What happens at the limit?**
**A.** V_sense ≥ V_set → Pin 1 goes HIGH (> 1.25 V) → current flows through the diode into FB → XL4015 detects FB > 1.25 V → immediately reduces PWM → output voltage falls until V_sense exactly equals V_set (§8, §10).

**Q7. What does R_ref do?**
**A.** It scales the 1.25 V reference down to the pot's high side and "limits max adjustment range" — its value is not given (§5, Flag F4).

**Q8. Why is there a diode?**
**A.** It blocks the comparator's LOW output from affecting FB (preserving CV mode) and only conducts when Pin 1 goes HIGH to inject the CC correction (§8).

---

## 18. Open Items, Placeholders, and Contradictions (flags)

| ID | Type | Item | Detail |
|---|---|---|---|
| F1 | Format | Title-only question | The chat title is just "buck"; no separate question text — the answer's scope (CC loop of XL4015/LM358) defines the report. |
| F2 | Paste artifact | Duplicated math rendering | Source shows rendered-math fragments twice (e.g., "0.05 Ω 0.05Ω", "V sense ​ =0A×0.05Ω=0.00V", "V set ​"). Normalized to single plain equations; values unchanged. |
| F3 | Internal tension | Pot high side vs wiper range | High side stated "~0.25V – 0.50V" but wiper stated "0.00V to 0.25V" (5 A max). The R_ref note "Limits max adjustment range" appears intended to reconcile this but is not quantified. Preserved as given. |
| F4 | Missing value | R_ref | The fixed resistor's resistance is never given — only its role. |
| F5 | Missing value | LM358 supply rail | Output HIGH is stated as "> 1.25V"; the LM358 V+ supply needed to reach that is not specified. |
| F6 | Missing spec | Diode | No type, part number, or forward-drop data for the FB-path diode. |
| F7 | Missing spec | Shunt rating | 0.05 Ω value given; power rating and tolerance are not. **Derived:** at 5 A the shunt dissipates 1.25 W (I²R = 25 × 0.05). |
| F8 | Note | "brass screw" | The physical adjustment interface named in the source (potentiometer wiper) — preserved. |
| F9 | Scope note | No cost data | No prices appear in the chat; §16 records this rather than inventing figures. |
| F10 | Note | LM358 as "(Comparator)" | The source labels the LM358 explicitly as a comparator in the schematic — preserved (it is an op-amp used open-loop here). |

---

## 19. Refinement Summary

### 19.1 Structural changes made

- Reordered the single-answer chat into a publication-grade report: Abstract → Aim/Objectives → Verbatim Title → Must/Must-Not → Schematic Architecture → Apparatus → Pin Configuration & Voltage Table → Theory → Math Proof → Operating Modes → Features → Advantages → Disadvantages → Precautions → Enhancements/Future-Proofing → Cost note → Q&A → Flags → this summary.
- Kept the ASCII schematic **verbatim** in a code block (its layout is the content) and converted the voltage breakdown into a Markdown table plus a connection map for cross-format readability.
- Normalized the paste's duplicated KaTeX-style math fragments into single plain equations (Flag F2) without changing any value.
- Added labeled sections the source implied: **Requirements**, **Operating Modes** (the two-state control law as a table), **Precautions**, **Enhancements/Future-Proofing**, **Q&A**, **Flags** — all grounded in the pasted chat.

### 19.2 Redundancies consolidated

- The 0.05 Ω / 0 A / 5 A math appears in both the voltage table and the proof — the proof (§9) is authoritative, the table references it.
- The two control states appear in the source as prose bullets — consolidated into the state table (§10) with the prose retained in §8.
- Pot end-stop behavior (CCW/CW) is stated once in §9.2 and referenced from §4/§14 rather than repeated.
- The diode's dual role (block LOW / pass HIGH) is described once in §8 and cross-referenced in §5.2 and §14.

### 19.3 Ambiguities, contradictions, and incomplete placeholders found in the source

- **F1** — title-only "buck" request.
- **F2** — duplicated math-rendering artifacts in the paste.
- **F3** — pot high-side ~0.25–0.50 V versus wiper max 0.25 V (R_ref reconciliation unquantified).
- **F4** — R_ref value missing.
- **F5** — LM358 supply rail missing.
- **F6** — diode unspecified.
- **F7** — shunt power rating/tolerance missing (derived dissipation 1.25 W at 5 A).
- **F8** — "brass screw" physical detail preserved.
- **F9** — no cost data.
- **F10** — LM358 explicitly labeled "(Comparator)" in the source — preserved.

*End of report.*

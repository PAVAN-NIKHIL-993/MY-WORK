# EIA Component Standards — Complete Engineering Guide

**Document type:** Publication-grade technical guide refined from a complete chat
**Domain:** Electronic component standards · EIA/JEDEC · passive components · SMD packaging · power & voltage standards
**Source:** User-pasted chat — opening question: "mqtt, tcp ip , udp , webserver iot cloud explain all how to implement" followed by the full EIA Standards exposition (responder: Max)
**Refined:** 2026-12-07

---

## 1. Abstract

This report refines the pasted chat into a complete engineering reference on **EIA (Electronic Industries Alliance) component standards**. It covers the full standards architecture: the E-series preferred-number system for resistor and capacitor values (E6 through E192, with complete value tables), 4-band and 5-band resistor color codes, SMD marking codes (3-digit, 4-digit, EIA-96), capacitor marking/tolerance/voltage codes and polarity rules, SMD package standards (chip sizes, transistor and IC packages with the SOT-23 pin configuration), diode packages and the JEDEC/JIS/Pro Electron numbering systems, resistor power ratings with the 50% derating rule, logic and RS-232/422/485 voltage standards, plus complete quick-reference selection tables — with advantages, disadvantages, precautions, enhancements, future-proofing, the user's asked questions, and every ambiguity in the source flagged. The chat's opening question (MQTT/TCP-IP/UDP/WebServer/IoT Cloud implementation) is recorded verbatim as an **open, unanswered question** — the pasted content addresses EIA standards only (Flag F1).

---

## 2. Aim, Objectives, and Scope

### 2.1 Aim

To produce a single, complete, cross-format reference for **EIA component standards** — how component values, tolerances, packages, markings, power ratings, and voltage levels are standardized so that parts are universally compatible, consistent, interchangeable between manufacturers, and predictable in availability and design.

### 2.2 Objectives

1. Define EIA (Electronic Industries Alliance) and what its standards govern.
2. Document the E-series preferred-number system with complete value tables (E6, E12, E24, E48, E96) and the E192 tier.
3. Specify resistor color-code reading (4-band and 5-band) with worked examples and memory aids.
4. Specify SMD resistor marking codes (3-digit, 4-digit, EIA-96) with decode formulas.
5. Document capacitor value series, marking codes, tolerance/voltage letter codes, and polarity rules (electrolytic vs tantalum).
6. Document SMD package standards: chip sizes, transistor packages, IC packages, pin configurations, and pitch/hand-solderability limits.
7. Document diode packages (through-hole and SMD, including MELF) and the three numbering systems: JEDEC, JIS, Pro Electron.
8. Document resistor power ratings, the derating rule, and power-calculation procedure with worked examples.
9. Document standard logic voltage levels and EIA RS serial-communication standards.
10. Deliver quick-reference selection tables, the user's questions and doubts, advantages/disadvantages, precautions, enhancements, future-proofing, and flagged source issues.

### 2.3 Scope

**In scope (covered by the source chat):** resistor value series, color codes, SMD codes, capacitor standards, SMD packaging, diode/transistor naming, power ratings, logic/serial voltage standards, and selection guidance.

**Out of scope of the pasted content:** the opening question about implementing MQTT, TCP/IP, UDP, web servers, and IoT clouds — see §3 and Flag F1.

---

## 3. Originating User Question (Open)

**Asked in the chat (verbatim):**

> mqtt, tcp ip , udp , webserver iot cloud explain all how to implement

**Status:** This question appears at the head of the paste, but the content that follows (responder: **Max**) explains **EIA component standards**, not network/IoT-cloud implementation. The networking question is therefore **unanswered in this source** and is carried forward as an open item (Flag F1). No MQTT/TCP/IP/UDP/web-server material has been invented here per the no-invention rule.

---

## 4. Theory — What EIA Is and Why It Matters

### 4.1 Definition

- **EIA = Electronic Industries Alliance**
- Now part of: **JEDEC, TIA, and other standards bodies**

### 4.2 What EIA Standards Define

- Component values (resistors, capacitors)
- Package sizes (SMD footprints)
- Component naming (transistors, diodes)
- Tolerances and series

### 4.3 Why EIA Standards Matter

- ✓ Universal compatibility worldwide
- ✓ Consistent component values
- ✓ Interchangeable between manufacturers
- ✓ Predictable availability
- ✓ Easier circuit design

---

## 5. Resistor Value Series (E-Series)

### 5.1 The E-Series System

**E-Series = Preferred Number Series.** Each series divides a decade into equal log steps.

```text
Formula: Value = 10^(n/E)
where n = step number, E = series number
```

**Available Series:**

| Series | Tolerance | Values per decade |
|---|---|---|
| E6 | ±20% | 6 values |
| E12 | ±10% | 12 values |
| E24 | ±5% | 24 values |
| E48 | ±2% | 48 values |
| E96 | ±1% | 96 values |
| E192 | ±0.5% | 192 values |

### 5.2 E6 Series (±20% Tolerance)

Only 6 values per decade:

```text
1.0  1.5  2.2  3.3  4.7  6.8
```

Full range examples:

| Decade | Values |
|---|---|
| base | 1.0 · 1.5 · 2.2 · 3.3 · 4.7 · 6.8 |
| ×10 | 10 · 15 · 22 · 33 · 47 · 68 |
| ×100 | 100 · 150 · 220 · 330 · 470 · 680 |
| ×1k | 1k · 1.5k · 2.2k · 3.3k · 4.7k · 6.8k |
| ×10k | 10k · 15k · 22k · 33k · 47k · 68k |
| ×100k | 100k · 150k · 220k · 330k · 470k · 680k |
| ×1M | 1M · 1.5M · 2.2M · 3.3M · 4.7M · 6.8M |

**Why these numbers?** Each step × √10 (approx) = next value:

```text
1.0 × 1.47 = 1.47 ≈ 1.5
1.5 × 1.47 = 2.21 ≈ 2.2
2.2 × 1.47 = 3.23 ≈ 3.3
3.3 × 1.47 = 4.85 ≈ 4.7
4.7 × 1.47 = 6.91 ≈ 6.8
6.8 × 1.47 = 10.0 ✓ (next decade!)
```

*(See Flag F2 regarding the "× √10" wording versus the ×1.47 steps used.)*

### 5.3 E12 Series (±10% Tolerance)

12 values per decade:

```text
1.0  1.2  1.5  1.8  2.2  2.7
3.3  3.9  4.7  5.6  6.8  8.2
```

Full range:

| Decade | Values |
|---|---|
| base | 1.0 · 1.2 · 1.5 · 1.8 · 2.2 · 2.7 · 3.3 · 3.9 · 4.7 · 5.6 · 6.8 · 8.2 |
| ×10 | 10 · 12 · 15 · 18 · 22 · 27 · 33 · 39 · 47 · 56 · 68 · 82 |
| ×100 | 100 · 120 · 150 · 180 · 220 · 270 · 330 · 390 · 470 · 560 · 680 · 820 |
| ×1k | 1k · 1.2k · 1.5k · 1.8k · 2.2k · 2.7k · 3.3k · 3.9k · 4.7k · 5.6k · 6.8k · 8.2k |
| ×10k | 10k · 12k · 15k · 18k · 22k · 27k · 33k · 39k · 47k · 56k · 68k · 82k |
| ×100k | 100k · 120k · 150k · 180k · 220k · 270k · 330k · 390k · 470k · 560k · 680k · 820k |
| ×1M | 1M · 1.2M · 1.5M · 1.8M · 2.2M · 2.7M · 3.3M · 3.9M · 4.7M · 5.6M · 6.8M · 8.2M |

Most common series for:

- ✓ General hobby electronics
- ✓ Most resistor assortment kits
- ✓ Non-critical circuits
- ✓ Pull-up / pull-down resistors
- ✓ LED current limiting

### 5.4 E24 Series (±5% Tolerance)

24 values per decade:

```text
1.0  1.1  1.2  1.3  1.5  1.6
1.8  2.0  2.2  2.4  2.7  3.0
3.3  3.6  3.9  4.3  4.7  5.1
5.6  6.2  6.8  7.5  8.2  9.1
```

Full common range:

| Decade | Values |
|---|---|
| ×10 | 10 · 11 · 12 · 13 · 15 · 16 · 18 · 20 · 22 · 24 · 27 · 30 |
| ×100 | 33 · 36 · 39 · 43 · 47 · 51 · 56 · 62 · 68 · 75 · 82 · 90 |
| ×1k | 100 · 110 · 120 · 130 · 150 · 160 · 180 · 200 · 220 · 240 · 270 · 300 |
| ×10k | 330 · 360 · 390 · 430 · 470 · 510 · 560 · 620 · 680 · 750 · 820 · 910 |
| ×100k | 1k · 1.1k · 1.2k · 1.3k · 1.5k · 1.6k · 1.8k · 2.0k · 2.2k · 2.4k · 2.7k · 3.0k |
| ×1M | 3.3k · 3.6k · 3.9k · 4.3k · 4.7k · 5.1k · 5.6k · 6.2k · 6.8k · 7.5k · 8.2k · 9.1k |
| ×10M | 10k · 11k · 12k · 13k · 15k · 16k · 18k · 20k · 22k · 24k · 27k · 30k |
| ×100M | 33k · 36k · 39k · 43k · 47k · 51k · 56k · 62k · 68k · 75k · 82k · 91k |
| ×1G | 100k · 110k · 120k · 130k · 150k · 160k · 180k · 200k · 220k · 240k · 270k · 300k |
| ×10G | 330k · 360k · 390k · 430k · 470k · 510k · 560k · 620k · 680k · 750k · 820k · 910k |
| ×100G | 1M · 1.1M · 1.2M · 1.3M · 1.5M · 1.6M · 1.8M · 2.0M · 2.2M · 2.4M · 2.7M · 3.0M |

*(Source table ends at 3.0M — see Flag F3.)*

Most common series for:

- ✓ Standard resistor kits
- ✓ Audio circuits
- ✓ Amplifier design
- ✓ Most professional circuits

### 5.5 E48 Series (±2% Tolerance)

48 values per decade (precision resistors):

```text
1.00 1.05 1.10 1.15 1.21 1.27
1.33 1.40 1.47 1.54 1.62 1.69
1.78 1.87 1.96 2.05 2.15 2.26
2.37 2.49 2.61 2.74 2.87 3.01
3.16 3.32 3.48 3.65 3.83 4.02
4.22 4.42 4.64 4.87 5.11 5.36
5.62 5.90 6.19 6.49 6.81 7.15
7.50 7.87 8.25 8.66 9.09 9.53
```

Used for: precision instrumentation · measurement circuits · calibrated amplifiers.

### 5.6 E96 Series (±1% Tolerance)

96 values per decade (high precision):

```text
1.00 1.02 1.05 1.07 1.10 1.13
1.15 1.18 1.21 1.24 1.27 1.30
1.33 1.37 1.40 1.43 1.47 1.50
1.54 1.58 1.62 1.65 1.69 1.74
1.78 1.82 1.87 1.91 1.96 2.00
2.05 2.10 2.15 2.21 2.26 2.32
2.37 2.43 2.49 2.55 2.61 2.67
2.74 2.80 2.87 2.94 3.01 3.09
3.16 3.24 3.32 3.40 3.48 3.57
3.65 3.74 3.83 3.92 4.02 4.12
4.22 4.32 4.42 4.53 4.64 4.75
4.87 4.99 5.11 5.23 5.36 5.49
5.62 5.76 5.90 6.04 6.19 6.34
6.49 6.65 6.81 6.98 7.15 7.32
7.50 7.68 7.87 8.06 8.25 8.45
8.66 8.87 9.09 9.31 9.53 9.76
```

Used for: precision analog design · instrumentation · DAC/ADC reference networks · medical electronics.

### 5.7 E192 Tier (±0.5%)

Referenced in the series table and quick-reference (192 values per decade; used for calibration, medical, military work). The source does not tabulate E192 values (Flag F4).

---

## 6. Resistor Color Codes

### 6.1 4-Band Color Code

**Color Code Table:**

| Color | Digit | Multiplier | Tolerance |
|---|---|---|---|
| Black | 0 | ×1 | |
| Brown | 1 | ×10 | ±1% |
| Red | 2 | ×100 | ±2% |
| Orange | 3 | ×1,000 | |
| Yellow | 4 | ×10,000 | |
| Green | 5 | ×100,000 | ±0.5% |
| Blue | 6 | ×1,000,000 | ±0.25% |
| Violet | 7 | ×10M | ±0.1% |
| Gray | 8 | ×100M | ±0.05% |
| White | 9 | ×1B | |
| Gold | | ×0.1 | ±5% |
| Silver | | ×0.01 | ±10% |

**4-Band Reading:**

| Band 1 | Band 2 | Band 3 | Band 4 |
|---|---|---|---|
| Digit | Digit | Multiplier | Tolerance |

**Example:** Brown Black Red Gold = 1 0 ×100 ±5% = **1000 Ω = 1 kΩ ±5%**

**Memory Aid:** BB ROY of Great Britain Very Good Wife

```text
B  B  R  O  Y     G     B    V    G    W
0  1  2  3  4     5     6    7    8    9
```

**Common Values Quick Reference (4-band ±5%):**

| Value | Color Bands |
|---|---|
| 10 Ω | Brown Black Black Gold |
| 47 Ω | Yellow Violet Black Gold |
| 100 Ω | Brown Black Brown Gold |
| 220 Ω | Red Red Brown Gold |
| 330 Ω | Orange Orange Brown Gold |
| 470 Ω | Yellow Violet Brown Gold |
| 1 kΩ | Brown Black Red Gold |
| 2.2 kΩ | Red Red Red Gold |
| 4.7 kΩ | Yellow Violet Red Gold |
| 10 kΩ | Brown Black Orange Gold |
| 22 kΩ | Red Red Orange Gold |
| 47 kΩ | Yellow Violet Orange Gold |
| 100 kΩ | Brown Black Yellow Gold |
| 220 kΩ | Red Red Yellow Gold |
| 470 kΩ | Yellow Violet Yellow Gold |
| 1 MΩ | Brown Black Green Gold |

### 6.2 5-Band Color Code (Precision ±1%)

| Band 1 | Band 2 | Band 3 | Band 4 | Band 5 |
|---|---|---|---|---|
| Digit | Digit | Digit | Multiplier | Tolerance |

**Example 1:** Brown Black Black Brown Brown = 1 0 0 ×10 ±1% = **1000 Ω = 1 kΩ ±1%**
**Example 2:** Red Red Black Black Brown = 2 2 0 ×1 ±1% = **220 Ω ±1%**

### 6.3 SMD Resistor Codes

**3-Digit Code (±5%):**

| Code | Value |
|---|---|
| 100 | 10 × 10^0 = 10 Ω |
| 220 | 22 × 10^0 = 22 Ω |
| 471 | 47 × 10^1 = 470 Ω |
| 102 | 10 × 10^2 = 1 kΩ |
| 222 | 22 × 10^2 = 2.2 kΩ |
| 472 | 47 × 10^2 = 4.7 kΩ |
| 103 | 10 × 10^3 = 10 kΩ |
| 473 | 47 × 10^3 = 47 kΩ |
| 104 | 10 × 10^4 = 100 kΩ |
| 105 | 10 × 10^5 = 1 MΩ |
| 000 | 0 Ω (jumper) |

**Formula:** First 2 digits + 3rd digit zeros — e.g., `102 = 10 + 00 = 1000 Ω = 1 kΩ`.

**4-Digit Code (±1%):**

| Code | Value |
|---|---|
| 1000 | 100 × 10^0 = 100 Ω |
| 2200 | 220 × 10^0 = 220 Ω |
| 4701 | 470 × 10^1 = 4.7 kΩ |
| 1002 | 100 × 10^2 = 10 kΩ |
| 4702 | 470 × 10^2 = 47 kΩ |
| 1003 | 100 × 10^3 = 100 kΩ |

**EIA-96 Code (±1% SMD):**

| Part | Format | Example |
|---|---|---|
| 2 digits | E-Series # | 01 = 100 Ω |
| + letter | + multiplier | 01A = 100 × 1 = 100 Ω · 01B = 100 × 10 = 1 kΩ · 01C = 100 × 100 = 10 kΩ |

Letters: A = ×1 · B = ×10 · C = ×100 · D = ×1k · E = ×10k · F = ×100k · X = ×0.1 · Y = ×0.01

**EIA-96 Full Table (partial, as given):**

| Code | Value | Code | Value | Code | Value |
|---|---|---|---|---|---|
| 01 | 100 | 25 | 178 | 49 | 316 |
| 02 | 102 | 26 | 182 | 50 | 324 |
| 03 | 105 | 27 | 187 | 51 | 332 |
| 04 | 107 | 28 | 191 | 52 | 340 |
| 05 | 110 | 29 | 196 | 53 | 348 |
| 06 | 113 | 30 | 200 | 54 | 357 |
| 07 | 115 | 31 | 205 | 55 | 365 |
| 08 | 118 | 32 | 210 | 56 | 374 |
| 09 | 121 | 33 | 215 | 57 | 383 |
| 10 | 124 | 34 | 221 | 58 | 392 |
| 11 | 127 | 35 | 226 | 59 | 402 |
| 12 | 130 | 36 | 232 | 60 | 412 |
| 13 | 133 | 37 | 237 | 61 | 422 |
| 14 | 137 | 38 | 243 | 62 | 432 |
| 15 | 140 | 39 | 249 | 63 | 442 |
| 16 | 143 | 40 | 255 | 64 | 453 |
| 17 | 147 | 41 | 261 | 65 | 464 |
| 18 | 150 | 42 | 267 | 66 | 475 |
| 19 | 154 | 43 | 274 | 67 | 487 |
| 20 | 158 | 44 | 280 | 68 | 499 |
| 21 | 162 | 45 | 287 | 69 | 511 |
| 22 | 165 | 46 | 294 | 70 | 523 |
| 23 | 169 | 47 | 301 | ... | ... |
| 24 | 174 | 48 | 309 | 96 | 976 |

*(Table truncated with "..." in source — see Flag F4.)*

---

## 7. EIA Capacitor Standards

### 7.1 Capacitor Value Series

Capacitors also follow the E-Series:

- E6 for ±20% (common ceramic)
- E12 for ±10%
- E24 for ±5%

**Common Capacitor Values (E12):**

| Range | Values |
|---|---|
| pF | 1.0 · 1.2 · 1.5 · 1.8 · 2.2 · 2.7 · 3.3 · 3.9 · 4.7 · 5.6 · 6.8 · 8.2 · 10 · 12 · 15 · 18 · 22 · 27 · 33 · 39 · 47 · 56 · 68 · 82 · 100 · 120 · 150 · 180 · 220 · 270 · 330 · 390 · 470 · 560 · 680 · 820 · 1000 pF |
| nF | 1.0 · 1.2 · 1.5 · 1.8 · 2.2 · 2.7 · 3.3 · 3.9 · 4.7 · 5.6 · 6.8 · 8.2 · 10 · 12 · 15 · 18 · 22 · 27 · 33 · 39 · 47 · 56 · 68 · 82 · 100 nF |
| µF | 0.1 · 0.12 · 0.15 · 0.22 · 0.33 · 0.47 · 1.0 · 2.2 · 3.3 · 4.7 · 10 · 22 · 33 · 47 · 100 · 220 · 330 · 470 · 1000 µF |

### 7.2 Capacitor Marking Codes

**3-Digit Code (value in pF):**

| Code | Value |
|---|---|
| 100 | 10 pF |
| 220 | 22 pF |
| 470 | 47 pF |
| 101 | 100 pF |
| 102 | 1000 pF = 1 nF |
| 103 | 10000 pF = 10 nF |
| 104 | 100000 pF = 100 nF = 0.1 µF |
| 105 | 1000000 pF = 1 µF |
| 224 | 22 × 10^4 = 220 nF = 0.22 µF |
| 474 | 47 × 10^4 = 470 nF = 0.47 µF |

**Tolerance Codes (letter after number):**

| Code | Tolerance |
|---|---|
| B | ±0.1 pF |
| C | ±0.25 pF |
| D | ±0.5 pF |
| F | ±1% |
| G | ±2% |
| J | ±5% |
| K | ±10% |
| M | ±20% |
| Z | +80/-20% |

**Voltage Codes (letter):**

| Code | Voltage |
|---|---|
| e | 2.5 V |
| G | 4 V |
| J | 6.3 V |
| A | 10 V |
| C | 16 V |
| D | 20 V |
| E | 25 V |
| V | 35 V |
| H | 50 V |
| B | 100 V |
| F | 250 V |
| W | 450 V |

**Example marking: `104K50V` = 100 nF, ±10%, 50 V.**

### 7.3 Electrolytic Capacitor Markings

Directly printed (not coded):

- Value: 100 µF
- Voltage: 25 V (must be marked!)
- Polarity stripe: Negative side marked
- Temperature: 85 °C or 105 °C

**Polarity identification:**

| Type | Rule |
|---|---|
| Through-hole | Stripe on body = NEGATIVE lead · Longer lead = POSITIVE |
| SMD (tantalum) | Stripe/dot = POSITIVE (opposite!) · Mark on body = POSITIVE |

**⚠ TANTALUM POLARITY IS OPPOSITE!** Electrolytic stripe = NEG · Tantalum stripe = POS.

---

## 8. EIA SMD Package Standards

### 8.1 Resistor & Capacitor SMD Sizes

EIA size-code system: format **LLWW** (Length × Width in 0.01 inch).

| EIA Code | Metric | Size (mm) | Power Rating | Use |
|---|---|---|---|---|
| 0201 | 0603M | 0.6 × 0.3 | 1/20 W | Tiny! (wearable) |
| 0402 | 1005M | 1.0 × 0.5 | 1/16 W | Very small |
| 0603 | 1608M | 1.6 × 0.8 | 1/10 W | Small, common |
| 0805 | 2012M | 2.0 × 1.25 | 1/8 W | Hand solderable |
| 1206 | 3216M | 3.2 × 1.6 | 1/4 W | Easy to solder |
| 1210 | 3225M | 3.2 × 2.5 | 1/2 W | Medium power |
| 2010 | 5025M | 5.0 × 2.5 | 3/4 W | Power |
| 2512 | 6432M | 6.4 × 3.2 | 1 W | High power |

**Visual Size Comparison (illustrative):**

```text
                                    ┌──────────┐
0201 = grain of rice              →│░░│        │
0402 = small grain               →│░░░░│      │
0603 = sesame seed               →│░░░░░░│    │
0805 = match head                →│░░░░░░░░│  │
1206 = pencil tip                →│░░░░░░░░░░░░│
2512 = small pea                 →└──────────┘
```

**Solderable by hand:**

- ✓ 0805 — possible with care
- ✓ 1206 — easy with standard iron
- ✓ 2512 — very easy
- ✗ 0402 — difficult, need flux + tweezers
- ✗ 0201 — near impossible by hand

**Most common in kits:**

- ★ 0402 — most modern PCBs
- ★ 0603 — good balance of size/solderable
- ★ 0805 — easiest for beginners

### 8.2 SMD Transistor Packages

| Package | Size (mm) | Common Devices |
|---|---|---|
| SOT-23 | 3.0 × 1.75 | Small BJT, MOSFET, diode |
| SOT-23-5 | 3.0 × 1.75 | Op-amps, regulators |
| SOT-23-6 | 3.0 × 1.75 | Dual transistors |
| SOT-323 | 2.0 × 1.25 | Smaller version SOT-23 |
| SOT-363 | 2.0 × 1.25 | 6-pin small |
| SOT-89 | 4.5 × 2.5 | Medium power BJT/MOSFET |
| SOT-223 | 6.5 × 3.5 | Higher power devices |
| TO-252 (DPAK) | 6.0 × 6.5 | Power MOSFET, regulators |
| TO-263 (D2PAK) | 10 × 8.8 | High power MOSFET |

**SOT-23 Pin Layout:**

```text
    ┌──────────┐
    │          │
1 ──┤          ├── 3
    │  SOT-23  │
    └────┬─────┘
         │
         2
```

**Standard BJT (NPN/PNP):** Pin 1 = Base · Pin 2 = Emitter · Pin 3 = Collector
**Standard MOSFET (N/P):** Pin 1 = Gate · Pin 2 = Source · Pin 3 = Drain

### 8.3 IC SMD Packages

| Package | Description |
|---|---|
| SOP-8 | 8-pin small outline (SMD DIP-8 equivalent) |
| SOP-14 | 14-pin (SMD DIP-14 equivalent) |
| SOP-16 | 16-pin (SMD DIP-16 equivalent) |
| TSSOP-8 | Thin shrink SOP, smaller than SOP |
| MSOP-8 | Micro SOP, very small |
| SOIC-8 | Standard SOP, 1.27 mm pitch |
| QFP-32/44/64 | Quad flat pack, medium density |
| QFN-16/32 | Quad flat no-lead, very compact |
| BGA | Ball grid array, highest density |

**Pitch (pin spacing) and hand-solderability:**

| Package | Pitch | Solderable by hand? |
|---|---|---|
| DIP | 2.54 mm | Very easy ✓✓✓ |
| SOIC/SOP | 1.27 mm | Easy ✓✓ |
| TSSOP | 0.65 mm | Difficult ✓ |
| QFP | 0.5 mm | Very difficult ✗ |
| QFN | 0.5 mm | Reflow only ✗✗ |
| BGA | varies | Impossible by hand ✗✗✗ |

---

## 9. EIA Diode Standards (and Device Numbering)

### 9.1 Through-Hole Diode Packages

| Package | Description |
|---|---|
| DO-7 | Glass, 500 mW (1N4148 original package) |
| DO-35 | Glass axial (1N4148, 1N914) |
| DO-41 | Plastic axial 1 A (1N400x, 1N5817 series) |
| DO-15 | Plastic, 1.5 A (1N5820 series) |
| DO-27 | Plastic, 3 A (1N5400 series) |
| TO-220AC | Through-hole, high power |

### 9.2 SMD Diode Packages

| Package | Current Rating | Examples |
|---|---|---|
| SOD-323 (SC-76) | 200 mA | Small signal diodes |
| SOD-123 | 1 A | General purpose |
| SOD-523 | 100 mA | Very small signal |
| LL-34 (MELF) | 150 mA | LL4148 (your kit) |
| SMA (DO-214AC) | 1–3 A | 1N4007, SS34 (your kit) |
| SMB (DO-214AA) | 2–5 A | Medium power |
| SMC (DO-214AB) | 5 A+ | High power |
| SOT-23 | dual diodes | BAV99, BAW56 (your kit) |

**MELF Package (LL-34):**

```text
MELF = Metal Electrode Face
Cylindrical shape (like a tiny resistor)
LL-34 = Small MELF (LL = Low-Lead)

 ─────────────────────── ← Cylinder body
 │◄    │                 │  │
 │     │  LL4148         │  │
 ─────────────────────── ← Band = Cathode (-)

⚠ MELF components tend to ROLL during soldering!
  Use solder mask dams or kapton tape to hold!
```

### 9.3 JEDEC (American) Numbering System

| Format | Meaning |
|---|---|
| 1N | 1 junction (diode) |
| 2N | 2 junctions (transistor) |
| 3N | 3 junctions / 3 terminal device |

Examples: **1N4148** = Signal diode · **1N4001** = Rectifier diode · **1N5819** = Schottky diode · **2N3904** = NPN transistor · **2N2222** = NPN transistor.

### 9.4 Japanese (JIS) Numbering System

Format: **xSyyy**

| Prefix | Meaning |
|---|---|
| 1S | Diode |
| 2S | Transistor |
| 2SA | PNP HF transistor (A-series) |
| 2SB | PNP AF transistor (B-series) |
| 2SC | NPN HF transistor (C-series) |
| 2SD | NPN AF transistor (D-series) |

Examples from your kit:

- **C1815** = 2SC1815 (NPN HF) — 2SC prefix often dropped
- **A1015** = 2SA1015 (PNP HF) — 2SA prefix often dropped
- **C945** = 2SC945
- **A733** = 2SA733

### 9.5 European (Pro Electron) Numbering System

Format: **XXyyy**

First letter = Material: **A** = Germanium · **B** = Silicon · **C** = GaAs

Second letter = Type:

| Letter | Type |
|---|---|
| A | Signal diode |
| C | AF small signal transistor |
| D | AF power transistor |
| F | HF small signal transistor |
| L | HF power transistor |
| Y | Rectifier diode |
| Z | Zener diode |

Examples from your kit:

- **BC337** = Silicon, AF transistor, #337
- **BC327** = Silicon, AF transistor, #327
- **BC547** = Silicon, AF transistor, #547
- **BC517** = Silicon, AF transistor, #517 (Darlington)
- **3AX31** = Germanium, HF transistor (Soviet system)

---

## 10. EIA Resistor Power Ratings

### 10.1 Standard Power Ratings (Through-Hole Resistors)

| Power Rating | Body Size (mm) | Common Use |
|---|---|---|
| 1/8 W (0.125 W) | 3.2 × 1.5 | Signal circuits |
| 1/4 W (0.25 W) | 6.3 × 2.3 | Most common ★ |
| 1/2 W (0.5 W) | 9.0 × 3.2 | Moderate power |
| 1 W | 11.0 × 4.5 | Power circuits |
| 2 W | 15.0 × 5.5 | High power |
| 5 W | 22.0 × 9.5 | Power supplies |
| 10 W+ | Large / heatsink | Power electronics |

### 10.2 Power Derating Rule

- **Never use a resistor at its maximum rated power!**
- **Safety rule: use at maximum 50% of rated power.**
- Example: 1/4 W resistor — rated 0.25 W, safe operating point **0.125 W maximum**.
- Even better: use at **25% for long life** — 1/4 W resistor → never exceed **62.5 mW** in continuous use.

### 10.3 Power Calculation

**Formulas:** `P = V² / R = I² × R = V × I`

| Example | Calculation | Result |
|---|---|---|
| LED current limiter: 5 V, 330 Ω, 12 mA | P = I² × R = (0.012)² × 330 = 0.047 W = 47 mW | 1/4 W resistor is fine (47 mW < 125 mW safe limit) |
| Relay coil: 12 V, 68 Ω, 176 mA | P = V² / R = 144 / 68 = 2.1 W | Need 5 W resistor! (2.1 W × 2 safety = 4.2 W) |

---

## 11. EIA Standard Voltage Levels

### 11.1 Logic Voltage Standards

| Standard | VCC | VIH min | VIL max | VOH min |
|---|---|---|---|---|
| TTL (5V) | 5 V | 2.0 V | 0.8 V | 2.4 V |
| CMOS (5V) | 5 V | 3.5 V | 1.5 V | 4.9 V |
| LVTTL (3.3V) | 3.3 V | 2.0 V | 0.8 V | 2.4 V |
| LVCMOS (3.3V) | 3.3 V | 2.0 V | 0.8 V | 2.4 V |
| LVCMOS (2.5V) | 2.5 V | 1.7 V | 0.7 V | 2.0 V |
| LVCMOS (1.8V) | 1.8 V | 0.65×VCC | 0.35×VCC | 0.9×VCC |
| ESP32 GPIO | 3.3 V | 2.64 V | 0.825 V | 2.64 V |

### 11.2 EIA RS Standards (Serial Communication)

| Standard | Description |
|---|---|
| RS-232 | ±3 V to ±15 V, point-to-point serial |
| RS-422 | Differential, 10 Mbps, 1200 m |
| RS-485 | Differential multi-drop, 32 devices |
| RS-232C | Updated RS-232 (most common) |

---

## 12. Complete Quick Reference Tables

### 12.1 Resistor Series Selection Summary

| Series | Tolerance | Use When |
|---|---|---|
| E6 | ±20% | Bypass caps, bulk filtering |
| E12 | ±10% | Hobby, pull-up, pull-down |
| E24 | ±5% | Standard circuits, audio |
| E48 | ±2% | Precision analog |
| E96 | ±1% | Instrumentation, precision |
| E192 | ±0.5% | Calibration, medical, military |

### 12.2 Component Tolerance Impact

Example: 1 kΩ resistor at different tolerances

| Tolerance | Stated Value | Actual Range | Impact |
|---|---|---|---|
| ±20% | 1 kΩ | 800 Ω – 1200 Ω | Poor for precision |
| ±10% | 1 kΩ | 900 Ω – 1100 Ω | OK for digital |
| ±5% | 1 kΩ | 950 Ω – 1050 Ω | Good for analog |
| ±1% | 1 kΩ | 990 Ω – 1010 Ω | Precision analog |
| ±0.1% | 1 kΩ | 999 Ω – 1001 Ω | Instrumentation |

**Voltage-divider error stacking:** for a divider of two 1 kΩ ±5% resistors, worst-case output error = 5% + 5% = **up to 10% error** → **use ±1% resistors for precision voltage dividers!**

### 12.3 Master EIA Standards Summary

```text
╔══════════════════════════════════════════════════════════════════╗
║                  EIA STANDARDS SUMMARY                          ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  RESISTOR VALUES:   E6, E12, E24, E48, E96, E192               ║
║  CAPACITOR VALUES:  Same E-series                               ║
║                                                                  ║
║  SMD SIZES:         0201, 0402, 0603, 0805, 1206, 1210, 2512   ║
║                                                                  ║
║  TRANSISTOR NAMING: JEDEC (2Nxxxx), JIS (2SAxx, 2SCxx)         ║
║                     Pro Electron (BCxxx)                        ║
║                                                                  ║
║  DIODE NAMING:      JEDEC (1Nxxxx), JIS (1Sxxx)               ║
║                                                                  ║
║  POWER RATINGS:     1/8W, 1/4W, 1/2W, 1W, 2W, 5W, 10W        ║
║                                                                  ║
║  COLOR CODE:        4-band (±5%), 5-band (±1%)                 ║
║                                                                  ║
║  SMD CODE:          3-digit (±5%), 4-digit (±1%)               ║
║                     EIA-96 (±1% precision)                      ║
║                                                                  ║
║  IC PACKAGES:       DIP, SOP, TSSOP, QFP, QFN, BGA            ║
║                                                                  ║
║  DIODE PACKAGES:    DO-35, DO-41, SMA, SMB, SMC, SOT-23       ║
║                     LL-34 (MELF)                                ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## 13. Apparatus — Components Referenced in the Source

The chat repeatedly references specific parts as being "your kit" — these are the concrete apparatus this guide is written around:

| Component | Identity / System | Referenced in |
|---|---|---|
| LL4148 | Small-signal diode, LL-34 MELF package | §9.2 |
| SS34 | 3 A Schottky rectifier, SMA package | §9.2 |
| BAV99 | Dual small-signal diode, SOT-23 | §9.2 |
| BAW56 | Dual diode, SOT-23 | §9.2 |
| C1815 | 2SC1815 NPN HF transistor (JIS) | §9.4 |
| A1015 | 2SA1015 PNP HF transistor (JIS) | §9.4 |
| C945 | 2SC945 transistor (JIS) | §9.4 |
| A733 | 2SA733 transistor (JIS) | §9.4 |
| BC337 | Silicon AF transistor (Pro Electron) | §9.5 |
| BC327 | Silicon AF transistor (Pro Electron) | §9.5 |
| BC547 | Silicon AF transistor (Pro Electron) | §9.5 |
| BC517 | Silicon AF Darlington transistor (Pro Electron) | §9.5 |
| 3AX31 | Germanium HF transistor (Soviet system) | §9.5 |

---

## 14. Advantages of EIA Standards

- **Universal compatibility worldwide** — parts from any manufacturer fit the same design.
- **Consistent component values** — the E-series guarantees a predictable value grid.
- **Interchangeable between manufacturers** — no second-sourcing risk on values/packages.
- **Predictable availability** — standard values are always stocked.
- **Easier circuit design** — designers pick from a known, finite set instead of arbitrary values.
- **Tolerance tiers matched to use** — E6…E192 map directly to application precision needs (§12.1).
- **Scaled power/package guidance** — body size tracks power rating (§10.1); SMD size tracks power and solderability (§8.1).

---

## 15. Disadvantages and Limitations

- **Tolerance stacks in networks** — two ±5% parts in a voltage divider can produce up to **10% output error**; precision dividers require ±1% parts (§12.2).
- **±20% (E6) is poor for precision** — actual range 800 Ω–1200 Ω for a nominal 1 kΩ (§12.2).
- **4-band codes are coarse** — ±5% reading resolution versus ±1% for 5-band/EIA-96 (§6).
- **Tiny SMD sizes are not hand-workable** — 0402 is difficult (flux + tweezers needed), 0201 is near impossible by hand (§8.1).
- **Fine-pitch ICs need reflow** — QFP is very difficult by hand, QFN is reflow-only, BGA is impossible by hand (§8.3).
- **MELF parts roll during soldering** — cylindrical LL-34 bodies need solder-mask dams or kapton tape to hold (§9.2).
- **Tantalum polarity is the opposite of electrolytic** — a classic assembly trap (§7.3).
- **Power derating reduces usable rating** — a 1/4 W resistor is capped at 0.125 W continuous (50% rule), 62.5 mW for long life (§10.2).

---

## 16. Precautions

1. **Never exceed 50% of a resistor's rated power** in continuous use; design to **25%** for long life (§10.2).
2. **Compute dissipation before selecting a body size** — use `P = V²/R = I²R = VI` and apply the safety factor (§10.3).
3. **Tantalum capacitor stripe = POSITIVE**; electrolytic stripe = NEGATIVE — do not transfer the rule across the two types (§7.3).
4. **Electrolytic voltage must be marked and respected** — value, voltage, polarity stripe, and temperature rating (85 °C/105 °C) are printed directly (§7.3).
5. **Hold MELF components during soldering** — they roll; use solder-mask dams or kapton tape (§9.2).
6. **Use ±1% resistors for precision voltage dividers** — worst-case error stacks to 10% with ±5% parts (§12.2).
7. **Respect hand-solderability limits** — 0805/1206/2512 are hand-workable; 0402 needs flux + tweezers; 0201, QFN, and BGA are not hand-solderable (§8.1, §8.3).
8. **Read color bands in order** — Band1/Band2 = digits, Band3 = multiplier, Band4 = tolerance (4-band); three digits + multiplier + tolerance (5-band) (§6).
9. **Verify the tolerance band** — gold = ±5%, silver = ±10% on 4-band parts; brown = ±1% on 5-band parts (§6.1).
10. **Watch the SOT-23 pin map** — BJT: 1 = Base, 2 = Emitter, 3 = Collector; MOSFET: 1 = Gate, 2 = Source, 3 = Drain (§8.2).

---

## 17. Features of This Reference

- Complete E-series value tables for **E6, E12, E24, E48, E96** plus the E192 tier.
- **4-band and 5-band color-code** decoders with a memory aid and 16 common-value examples.
- **SMD decoders**: 3-digit, 4-digit, and **EIA-96** with letter multipliers.
- **Capacitor code decoders**: value, tolerance letter, voltage letter, with a worked `104K50V` example.
- **Polarity rules** for through-hole electrolytics and SMD tantalums side by side.
- **SMD size chart** with metric equivalents, power ratings, and hand-solderability ratings.
- **Pin configuration** for SOT-23 (BJT and MOSFET) and package pitch table.
- **Three device-numbering systems** (JEDEC, JIS, Pro Electron) decoded with kit-specific examples.
- **Power derating rule** plus worked power calculations.
- **Logic-level and RS-232/422/485** voltage/limits tables.
- **Quick-selection and tolerance-impact tables** and a one-box master summary.

---

## 18. Enhancements, Advancements, and Future-Proofing

### 18.1 Enhancements (grounded in the source)

- **Move precision circuits to ±1% (E96/5-band/EIA-96)** — dividers and analog stages escape the 10%-error trap (§12.2).
- **Choose the series to match the application** — E12 for hobby/pull-ups, E24 for audio/standard, E48/E96 for precision, E192 for calibration/medical/military (§12.1).
- **Size power resistors with the 50% derating rule from the start** — prevents the 2.1 W relay-coil surprise (§10).
- **Prefer hand-friendly packages for prototypes** — 0805 (beginners) or 1206 (easy) instead of 0402 (§8.1).
- **Use the SOT-23 dual-diode and MELF kit parts knowingly** — pin map for SOT-23, kapton for MELF (§8.2, §9.2).

### 18.2 Advancements Represented in the Source

- Trend to **smaller chip sizes** — 0201/0402 dominate modern PCBs while 0805 remains the beginner choice (§8.1).
- Trend to **higher-density IC packaging** — SOP → TSSOP → QFP → QFN → BGA, with reflow manufacturing (§8.3).
- Trend to **tighter tolerance tiers** — E48/E96/E192 (±2%/±1%/±0.5%) for instrumentation and medical electronics (§5).
- **Multi-standard ecosystem** — JEDEC + JIS + Pro Electron naming means parts worldwide remain identifiable (§9).

### 18.3 Future-Proofing

- The E-series grid and package codes are stable international standards — designs keyed to them remain buildable across vendors and decades.
- Picking tolerance/package headroom now (one tier up: E24→E96, 0805→0603) avoids respins when precision or density requirements grow.
- RS-485 multi-drop and LVCMOS 1.8 V/2.5 V tiers in §11 are the standard ladder for scaling toward lower-power, multi-node systems.

---

## 19. User Questions and Doubts

### 19.1 Asked in the Chat (verbatim)

**Q (open).** "mqtt, tcp ip , udp , webserver iot cloud explain all how to implement"
**A.** Not answered by the pasted content — the response covers EIA component standards (Flag F1). Carried forward as an open item.

### 19.2 Questions This Guide Answers

**Q1. What is EIA?**
**A.** Electronic Industries Alliance — now part of JEDEC, TIA, and other standards bodies. Its standards define component values, package sizes, component naming, tolerances, and series (§4).

**Q2. Why do EIA standards matter?**
**A.** Universal compatibility, consistent values, manufacturer interchangeability, predictable availability, easier design (§4.3).

**Q3. How does the E-series work?**
**A.** Each series divides a decade into equal log steps: `Value = 10^(n/E)` — n = step number, E = series number (§5.1).

**Q4. Which resistor series should I use?**
**A.** E6 ±20% bypass/bulk · E12 ±10% hobby/pull-ups · E24 ±5% standard/audio · E48 ±2% precision analog · E96 ±1% instrumentation · E192 ±0.5% calibration/medical/military (§12.1).

**Q5. How do I read a 4-band resistor?**
**A.** Band1 digit, Band2 digit, Band3 multiplier, Band4 tolerance. Brown Black Red Gold = 10 × 100 ±5% = 1 kΩ ±5% (§6.1).

**Q6. What is the color-code memory aid?**
**A.** "BB ROY of Great Britain Very Good Wife" → 0–9 for Black, Brown, Red, Orange, Yellow, Green, Blue, Violet, Gray, White (§6.1).

**Q7. How does a 5-band code differ?**
**A.** Three digits + multiplier + tolerance (precision ±1%) — e.g., Brown Black Black Brown Brown = 100 × 10 ±1% = 1 kΩ ±1% (§6.2).

**Q8. How do I decode an SMD 3-digit code?**
**A.** First two digits + the third digit as zeros: `103 = 10 + 000 = 10 kΩ`; `000` = 0 Ω jumper (§6.3).

**Q9. What is EIA-96?**
**A.** ±1% SMD code: 2-digit E-series index + multiplier letter — `01C = 100 × 100 = 10 kΩ` (§6.3).

**Q10. How do I read capacitor marking `104K50V`?**
**A.** 104 = 100 nF (0.1 µF), K = ±10%, 50 V (§7.2).

**Q11. Which way does polarity go?**
**A.** Through-hole electrolytic: stripe = negative, long lead = positive. SMD tantalum: stripe = **positive** — opposite of electrolytic (§7.3).

**Q12. Which SMD sizes can I hand-solder?**
**A.** 0805 with care, 1206 easy, 2512 very easy; 0402 difficult (flux + tweezers); 0201 near impossible (§8.1).

**Q13. What is the SOT-23 pinout?**
**A.** BJT: 1 = Base, 2 = Emitter, 3 = Collector. MOSFET: 1 = Gate, 2 = Source, 3 = Drain (§8.2).

**Q14. How do JEDEC, JIS, and Pro Electron numbers work?**
**A.** JEDEC: 1N = diode, 2N = transistor (1N4148, 2N2222). JIS: 2SA/2SB = PNP, 2SC/2SD = NPN (C1815 = 2SC1815). Pro Electron: first letter = material (A = Ge, B = Si), second = type (BC547 = Si AF transistor) (§9).

**Q15. How do I choose a resistor's power rating?**
**A.** Never exceed 50% of rated power (25% for long life). Compute `P = V²/R = I²R = VI` first — a 12 V/68 Ω relay coil dissipates 2.1 W, so fit a 5 W part (§10).

**Q16. What are the standard logic thresholds?**
**A.** TTL 5 V: VIH 2.0 V, VIL 0.8 V, VOH 2.4 V; ESP32 GPIO (3.3 V): 2.64 V / 0.825 V / 2.64 V — see full table §11.1.

**Q17. Which serial standards does EIA define?**
**A.** RS-232 (±3–15 V point-to-point), RS-422 (differential, 10 Mbps, 1200 m), RS-485 (multi-drop, 32 devices), RS-232C (most common update) (§11.2).

**Q18. How much error does tolerance create?**
**A.** A 1 kΩ ±5% part spans 950–1050 Ω; two of them in a divider stack to up to 10% output error — use ±1% for precision (§12.2).

---

## 20. Open Items, Placeholders, and Contradictions (flags)

| ID | Type | Item | Detail |
|---|---|---|---|
| F1 | Question/answer mismatch | "mqtt, tcp ip , udp , webserver iot cloud explain all how to implement" | The chat opens with this networking/IoT-cloud implementation question, but the pasted response (Max) explains EIA component standards. The question is **unanswered in this source** and is not synthesized here (no-invention rule). |
| F2 | Internal inconsistency | "Each step × √10 (approx)" vs ×1.47 steps | The E6 explanation says steps are "× √10 (approx)" but the worked multiplications use ×1.47 (which is 10^(1/6), the sixth root of 10). Both statements preserved as given. |
| F3 | Incomplete table | E24 "full common range" | The source's E24 range table ends at 3.0M (the 1M decade's second half, 3.3M–9.1M, is not shown). Preserved as given. |
| F4 | Incomplete table | EIA-96 full table | The source's EIA-96 table is explicitly partial ("..." at codes 47/96 region) — codes 71–95 are not listed. Preserved as given. |
| F5 | Not tabulated | E192 values | E192 (±0.5%) appears in the series and selection tables, but no value list is provided in the source. |
| F6 | Paste artifacts | Numbered header "1. Max / 2. EIA Standard / 3. What is EIA" | The paste's ordered-list numbering around the responder label and headings was normalized into plain headings; content unchanged. |
| F7 | Typographical closures | Truncated parentheses in box-drawn tables | Box-table cells such as "SOD-323(SC-76", "SMA (DO-214AC", "TO-263 (D2PAK" were missing closing parentheses — closed here as obvious typographic fixes (SOD-323 (SC-76), etc.). |
| F8 | Note | "your kit" references | The source repeatedly says "your kit" (LL4148, SS34, BAV99, BAW56, C1815, A1015, C945, A733, BC-series, 3AX31) — treated as the apparatus inventory in §13; the kit itself is not itemized in the source. |
| F9 | Scope note | No cost, BOM pricing, or build procedure | This chat is a standards reference, not a build project: it contains no bill-of-materials pricing, wiring procedure, or firmware (unlike the previous report). Sections were mapped to the closest equivalents (apparatus = referenced kit parts, pin config = SOT-23, procedure = decoding/selection procedures). |

---

## 21. Refinement Summary

### 21.1 Structural changes made

- Reordered the chat into a publication-grade guide: Abstract → Aim/Objectives/Scope → Open Question → Theory → Resistor Series → Color Codes → Capacitor Standards → SMD Packages (with pin configuration) → Diode/Numbering Standards → Power Ratings → Voltage Standards → Quick Reference → Apparatus → Advantages → Disadvantages → Precautions → Features → Enhancements/Future-Proofing → Q&A → Flags → this summary.
- Converted every box-drawn ASCII table (series tables, color-code tables, package tables, logic/RS tables, selection tables) into real Markdown tables for scannability and cross-format rendering; diagrams (SOT-23 layout, MELF body, visual size comparison, memory-aid strip, master summary box, worked-step blocks) were kept as code blocks because their layout is the content.
- Numbered paste artifacts ("1. Max", "2. …", "3. …") were normalized into headings (Flag F6).
- Added explicit sections the source implied but did not label: **Scope**, **Open Question**, **Apparatus (kit inventory)**, **Procedures** (embedded as decode/selection procedures in §6–§10), **Precautions**, **Q&A**, **Flags** — all grounded in the pasted chat.

### 21.2 Redundancies consolidated

- The series table, per-series value lists, and the master summary box were kept complementary rather than duplicated: full tables live in §5, the one-box overview in §12.3.
- "Why EIA standards matter" (§4.3) and the Advantages section (§14) were cross-referenced instead of restated twice at length.
- Hand-solderability guidance appears once in §8.1/§8.3 and is referenced from precautions and enhancements.
- Tolerance guidance (E-series selection, color-code tolerances, divider error) is consolidated in §12.2 with pointers from §6 and §15.

### 21.3 Ambiguities, contradictions, and incomplete placeholders found in the source

- **F1** — the chat's opening MQTT/TCP-IP/UDP/WebServer/IoT-cloud question is left unanswered by the pasted EIA-standards content.
- **F2** — "× √10 (approx)" wording versus the ×1.47 (10^(1/6)) steps actually used in the E6 worked example.
- **F3** — E24 full-range table stops at 3.0M.
- **F4** — EIA-96 table is explicitly partial ("...").
- **F5** — E192 has no value table.
- **F6** — numbered paste artifacts normalized.
- **F7** — truncated parentheses in box-drawn tables closed as obvious typos.
- **F8** — "your kit" is referenced but never itemized in the source.
- **F9** — source is a standards reference with no cost/BOM/wiring/firmware content.

*End of report.*

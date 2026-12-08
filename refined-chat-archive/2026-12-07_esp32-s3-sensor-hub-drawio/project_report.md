# ESP32-S3 Sensor Hub — Draw.IO Diagram Package — Project Report

**Document type:** Publication-grade technical report refined from a complete chat
**Domain:** ESP32-S3 · sensor hub wiring · draw.io/diagrams.net · system flowchart · data-flow architecture
**Source:** User-pasted chat — "a" (responder: Max)
**Refined:** 2026-12-07

---

## 1. Abstract

This report presents the **complete draw.io XML file for the ESP32-S3 Sensor Hub**, delivered as the ready-to-open artifact `esp32_sensor_hub.drawio` and refined into a publication-grade reference. The package contains **three diagram tabs**: (1) a **Wiring Diagram** — ESP32-S3 DevKit with labeled pins, six sensors/actuators on color-coded buses (I²C: AHT10 0x38, MPU6050 0x68, BMP280 0x76; GPIO: HC-SR04 TRIG/ECHO, IR; SPI: RC522 on GPIO10–14; LED + 220 Ω on GPIO2; relay on GPIO4), a 12 V/1 A → relay → load power path, Wi-Fi router → browser flow, and a legend carrying the critical warning **"All GND common. HC-SR04 ECHO needs voltage divider (1kΩ+2kΩ) to 3.3V!"**; (2) a **System Flowchart** — boot sequence (Serial 115200 → GPIO → I²C SDA=8/SCL=9 + SPI SCK=12/MOSI=11/MISO=13 → sensors → Wi-Fi STA-yes / AP-192.168.4.1-fallback → web server port 80 with routes / /data /relay /led) and a MAIN LOOP with a 500 ms sensor timer and HTTP branches; (3) a **Data Flow Architecture** — four layers (Physical → ESP32-S3 Processing → Network 2.4 GHz HTTP/TCP-IP → Presentation) with the named driver libraries, RAM globals, and PC/Mobile/Tablet clients. The full XML is preserved verbatim in §21 (with the seven emoji glyphs mapped to ASCII tags — the untouched original ships as `esp32_sensor_hub.drawio`); ten flags record every gap (F1–F10), including the undrawn ECHO divider, partially drawn power rails, and absent firmware.

---

## 2. Aim and Objectives

### 2.1 Aim

To deliver — and fully document — a complete, openable **draw.io diagram package** for an ESP32-S3 sensor hub covering wiring, runtime flow, and data-flow architecture, such that the file can be opened in diagrams.net, edited, and exported without any further information.

### 2.2 Objectives

1. Preserve the complete `mxfile` XML (three `<diagram>` tabs) exactly as delivered.
2. Document every pin, bus, peripheral, edge, flowchart node, and layer component in readable tables.
3. Capture the usage instructions (save/open steps), the three open options, and the export note.
4. Record warnings, omissions, and placeholders as explicit flags.

---

## 3. Originating User Question (verbatim)

**Chat title:** "a"

The chat is a single technical answer (responder: **Max**) with no separate question text beyond the title (Flag F1). Its opening line (verbatim): **"Draw.io File for ESP32-S3 Sensor Hub"**, followed by: "Below is the complete draw.io XML file. Save it as esp32_sensor_hub.drawio and open it at https://app.diagrams.net (or File → Open in draw.io desktop)."

---

## 4. Requirement Statement — Must / Must Not

### 4.1 Must

- Deliver the **complete draw.io XML** for the ESP32-S3 sensor hub as file `esp32_sensor_hub.drawio`.
- Include **three tabs**: Wiring Diagram, System Flowchart, Data Flow Architecture.
- Show **pin-by-pin connections** with all GPIO labels and color-coded buses.
- Document the boot sequence, STA vs AP decision, 500 ms main-loop timer, and HTTP request branches.
- Show the 4-layer data flow (Physical → ESP32 → Network → Presentation) with named drivers, web-server routes, and multiple client devices.
- Carry the legend **warnings** (common GND; HC-SR04 ECHO voltage divider 1kΩ+2kΩ → 3.3 V).

### 4.2 Must Not

- Must not omit the safety note about the ECHO divider (it is part of the delivered content).
- This report must not invent firmware, component values, or power paths that the chat does not contain (flags record what is absent).

---

## 5. Deliverable Overview — esp32_sensor_hub.drawio

### 5.1 What the chat provides

- The heading **"esp32_sensor_hub.drawio"** with the full **XML** of an `mxfile` document (delivery label "XML").
- Usage instructions, the three-tab description ("What's Included"), and three open options ("How to Open").

### 5.2 How to Use (verbatim steps, numbered)

1. Copy the entire XML below
2. Create a new file named esp32_sensor_hub.drawio
3. Paste the XML content
4. Open in draw.io / diagrams.net

### 5.3 File metadata (root `mxfile` attributes, verbatim)

| Attribute | Value |
|---|---|
| host | `app.diagrams.net` |
| modified | `2024-01-15T10:00:00.000Z` |
| agent | `Mozilla/5.0` |
| version | `24.0.0` |
| etag | `esp32hub` |

### 5.4 Tab inventory

| # | `<diagram>` name | id | Page size |
|---|---|---|---|
| 1 | Wiring Diagram | `wiring` | 1600 × 1200 |
| 2 | System Flowchart | `flowchart` | 1400 × 1200 |
| 3 | Data Flow Architecture | `dataflow` | 1400 × 900 |

---

## 6. Diagram 1 — Wiring Diagram (id: wiring)

### 6.1 ESP32-S3 DevKit block and pins

Central block `esp32` — "ESP32-S3 DevKit" (fill #1976D2, 240 × 380). Left-side pins (40 × 20 unless noted):

| Cell id | Label | Fill | y |
|---|---|---|---|
| p_3v3 | 3V3 | #FF5252 (red) | 470 |
| p_gnd | GND | #212121 (black) | 500 |
| p_5v | 5V | #FF9800 (orange) | 530 |
| p_g2 | GPIO2 | #4CAF50 (green) | 570 |
| p_g4 | GPIO4 | #4CAF50 | 600 |
| p_g5 | GPIO5 | #4CAF50 | 630 |
| p_g6 | GPIO6 | #4CAF50 | 660 |
| p_g7 | GPIO7 | #4CAF50 | 690 |
| p_g8 | GPIO8 (SDA) | #00BCD4 (cyan, 60 wide) | 720 |
| p_g9 | GPIO9 (SCL) | #00BCD4 (60 wide) | 750 |

Right-side pins:

| Cell id | Label | Fill | y |
|---|---|---|---|
| p_g10 | GPIO10 (SS) | #E91E63 (pink, 70 wide) | 470 |
| p_g11 | GPIO11 (MOSI) | #E91E63 (80 wide) | 500 |
| p_g12 | GPIO12 (SCK) | #E91E63 (80 wide) | 530 |
| p_g13 | GPIO13 (MISO) | #E91E63 (80 wide) | 560 |
| p_g14 | GPIO14 (RST) | #E91E63 (80 wide) | 590 |

### 6.2 Peripheral blocks

| Cell id | Value (label) | Fill / stroke | Notes |
|---|---|---|---|
| aht10 | AHT10 — Temp + Humidity (I²C: 0x38) | #B3E5FC / #0277BD | I²C sensor |
| mpu6050 | MPU6050 — Accel + Gyro (I²C: 0x68) | #B3E5FC / #0277BD | I²C sensor |
| bmp280 | BMP280 — Pressure + Altitude (I²C: 0x76) | #B3E5FC / #0277BD | I²C sensor |
| ultrasonic | HC-SR04 — Ultrasonic Sensor — TRIG \| ECHO | #FFF9C4 / #F57F17 | GPIO sensor |
| ir_sensor | IR Sensor — Obstacle Detection (Digital OUT) | #FFF9C4 / #F57F17 | GPIO sensor |
| led | LED + 220Ω — (Output Indicator) | #C8E6C9 / #2E7D32 | Actuator |
| rfid | RC522 RFID — Card Reader (SPI) | #F8BBD0 / #C2185B | SPI peripheral |
| relay | Relay Module — (5V, Controls 12V load) | #C8E6C9 / #2E7D32 | Actuator |
| power12v | 12V / 1A — Power Supply | #FFCCBC / #BF360C | Power |
| load | Load — (Fan/Motor/Bulb) | #FFE0B2 / #E65100 | Load |
| bboard | [bolt] Breadboard — (Common Rails: 3.3V & GND) | #FFECB3 / #FF6F00, dashed | Note |
| wifi | [wifi] Wi-Fi — Router (ellipse) | #B39DDB / #4527A0 | Network |
| browser | [pc] Web Browser — http://ESP32_IP (Dashboard) | #D1C4E9 / #4527A0 | Client |

### 6.3 Connection edges (e1–e20, verbatim wiring)

| Edge | Label | From → To | Stroke |
|---|---|---|---|
| e1 | — | aht10 → p_g8 (SDA) | #0288D1, 2 px, no arrow |
| e2 | — | aht10 → p_g9 (SCL) | #0288D1 |
| e3 | — | mpu6050 → p_g8 | #0288D1 |
| e4 | — | mpu6050 → p_g9 | #0288D1 |
| e5 | — | bmp280 → p_g8 | #0288D1 |
| e6 | — | bmp280 → p_g9 | #0288D1 |
| e7 | TRIG | ultrasonic → p_g5 | #F57F17 |
| e8 | ECHO | ultrasonic → p_g6 | #F57F17 |
| e9 | — | ir_sensor → p_g7 | #F57F17 |
| e10 | — | led → p_g2 | #2E7D32 |
| e11 | — | relay → p_g4 | #2E7D32 |
| e12 | SS | rfid → p_g10 | #C2185B |
| e13 | MOSI | rfid → p_g11 | #C2185B |
| e14 | SCK | rfid → p_g12 | #C2185B |
| e15 | MISO | rfid → p_g13 | #C2185B |
| e16 | RST | rfid → p_g14 | #C2185B |
| e17 | 12V | power12v → relay | #BF360C, 3 px, classic arrow |
| e18 | — | relay → load | #E65100, 3 px, classic arrow |
| e19 | Wi-Fi (dashed) | esp32 → wifi | #4527A0, classic arrow |
| e20 | HTTP (dashed) | wifi → browser | #4527A0, classic arrow |

### 6.4 Legend (cells lg1–lg6, verbatim values)

| Cell | Value |
|---|---|
| legend_title | LEGEND |
| lg1 | I²C Bus (Blue) — fill #B3E5FC |
| lg2 | SPI Bus (Pink) — fill #F8BBD0 |
| lg3 | Digital GPIO (Yellow) — fill #FFF9C4 |
| lg4 | Output/Actuator (Green) — fill #C8E6C9 |
| lg5 | Power (Red/Orange) — fill #FFCCBC |
| lg6 | "⚠ Note: All GND common. HC-SR04 ECHO needs voltage divider (1kΩ+2kΩ) to 3.3V!" (text, font #D84315) |

---

## 7. Diagram 2 — System Flowchart (id: flowchart)

### 7.1 Node inventory (verbatim values)

| Cell id | Value | Shape / fill |
|---|---|---|
| start | START / Power ON | ellipse, #4CAF50 |
| init_serial | Initialize Serial (115200) | rounded, #BBDEFB |
| init_pins | Configure GPIO Pins (Input/Output modes) | rounded, #BBDEFB |
| init_i2c | Init I²C Bus (SDA=8, SCL=9) | rounded, #B3E5FC |
| init_spi | Init SPI Bus (SCK=12, MOSI=11, MISO=13) | rounded, #F8BBD0 |
| init_sensors | Initialize Sensors: • AHT10 • MPU6050 • BMP280 • RC522 | rounded, #C8E6C9 |
| wifi_check | Connect to WiFi? | rhombus, #FFE082 |
| sta | Station Mode — Get IP from Router | rounded, #B39DDB |
| ap | Access Point Mode — IP: 192.168.4.1 | rounded, #EF9A9A |
| webserver | Start Web Server (Port 80) — Register Routes: / /data /relay /led | rounded, #CE93D8 |
| loop_start | MAIN LOOP | ellipse, #FF7043 |
| handle_client | server.handleClient() (Serve HTTP requests) | rounded, #FFCCBC |
| timer | 500ms Elapsed? | rhombus, #FFE082 |
| read_sensors | Read All Sensors: • AHT10 → Temp/Humidity • MPU6050 → Accel/Gyro • BMP280 → Pressure/Alt • HC-SR04 → Distance • RC522 → RFID UID • IR → Digital state | rounded, #DCEDC8 |
| update | Update Global Variables | rounded, #F0F4C3 |
| req | Browser Requests? | rhombus, #FFE082 |
| serve_html | GET / → Serve Dashboard HTML | rounded, #D1C4E9 |
| serve_json | GET /data → Send JSON | rounded, #D1C4E9 |
| serve_ctrl | GET /relay or /led → Toggle Actuator | rounded, #D1C4E9 |

### 7.2 Flow edges (a1–a22, verbatim)

| Edge | Label | From → To |
|---|---|---|
| a1 | — | start → init_serial |
| a2 | — | init_serial → init_pins |
| a3 | — | init_pins → init_i2c |
| a4 | — | init_pins → init_spi |
| a5 | — | init_i2c → init_sensors |
| a6 | — | init_spi → init_sensors |
| a7 | — | init_sensors → wifi_check |
| a8 | YES | wifi_check → sta |
| a9 | NO / FAIL | wifi_check → ap |
| a10 | — | sta → webserver |
| a11 | — | ap → webserver |
| a12 | — | webserver → loop_start |
| a13 | — | loop_start → handle_client |
| a14 | — | loop_start → timer |
| a15 | YES | timer → read_sensors |
| a16 | — | read_sensors → update |
| a17 | LOOP BACK (dashed) | update → loop_start |
| a18 | NO | timer → req |
| a19 | — | handle_client → req |
| a20 | — | req → serve_html |
| a21 | — | req → serve_json |
| a22 | — | req → serve_ctrl |

---

## 8. Diagram 3 — Data Flow Architecture (id: dataflow)

Title cell `dt`: "Data Flow Architecture - Sensors → ESP32 → Web Dashboard".

### 8.1 Layer 1 — Physical Layer (Sensors & Actuators)

| Cell id | Value | Fill |
|---|---|---|
| s1 | AHT10 (I²C) | #B3E5FC |
| s2 | MPU6050 (I²C) | #B3E5FC |
| s3 | BMP280 (I²C) | #B3E5FC |
| s4 | HC-SR04 (GPIO) | #FFF9C4 |
| s5 | IR Sensor (GPIO) | #FFF9C4 |
| s6 | RC522 (SPI) | #F8BBD0 |
| a_led | LED (GPIO) | #C8E6C9 |
| a_relay | Relay + 12V (GPIO) | #C8E6C9 |

### 8.2 Layer 2 — ESP32-S3 Processing (block `esp_box`, fill #1976D2)

| Cell id | Value (verbatim bullet contents) |
|---|---|
| drv1 | Sensor Drivers — • Adafruit_AHTX0 • Adafruit_MPU6050 • Adafruit_BMP280 • MFRC522 |
| drv2 | Data Processing — • Read every 500ms • Type conversion • Range validation • Store in globals |
| drv3 | Web Server (Port 80) — • Route: / • Route: /data (JSON) • Route: /relay?state= • Route: /led?state= |
| drv4 | WiFi Stack — • STA / AP mode • DHCP client • TCP/IP • HTTP handling |
| ram | RAM (Global State Variables): temp, humidity, pressure, distance, accel/gyro, RFID UID, relay/led state |

### 8.3 Layer 3 — Network Layer

| Cell id | Value |
|---|---|
| net | [wifi] Wi-Fi Network (2.4 GHz) — HTTP over TCP/IP (fill #B39DDB) |

### 8.4 Layer 4 — Presentation Layer (Web Dashboard)

| Cell id | Value |
|---|---|
| html | HTML/CSS UI (Cards + Layout) |
| js | JavaScript — fetch('/data') every 1s |
| dom | DOM Update (Real-time values) |
| ctrl | Control Buttons (Relay / LED) |
| pc | [pc] PC / Laptop |
| mob | [mobile] Mobile |
| tab | [tablet] Tablet |

### 8.5 Data-flow edges (df1–df13, verbatim)

| Edge | Label | From → To | Stroke |
|---|---|---|---|
| df1 | Sensor Data | s1 → esp_box | #0277BD, 2 px |
| df2 | — | s2 → esp_box | #0277BD |
| df3 | — | s3 → esp_box | #0277BD |
| df4 | — | s4 → esp_box | #F57F17 |
| df5 | — | s5 → esp_box | #F57F17 |
| df6 | — | s6 → esp_box | #C2185B |
| df7 | Control | esp_box → a_led | #2E7D32 |
| df8 | — | esp_box → a_relay | #2E7D32 |
| df9 | — | esp_box → net | #4527A0, 3 px |
| df10 | JSON Response | net → html | #4527A0, 3 px |
| df11 | HTTP Request (dashed) | pc → net | #6A1B9A |
| df12 | — (dashed) | mob → net | #6A1B9A |
| df13 | — (dashed) | tab → net | #6A1B9A |

---

## 9. Pin Configuration and Connection Map (consolidated)

### 9.1 Master GPIO assignment table

| GPIO | Function | Peripheral | Signal |
|---|---|---|---|
| GPIO2 | Output | LED + 220 Ω | e10 |
| GPIO4 | Output | Relay Module (5 V, controls 12 V load) | e11 |
| GPIO5 | Output | HC-SR04 | TRIG (e7) |
| GPIO6 | Input | HC-SR04 | ECHO (e8) — divider required, see §16 |
| GPIO7 | Input | IR Sensor | Digital OUT (e9) |
| GPIO8 | I²C SDA | AHT10, MPU6050, BMP280 (shared bus) | e1, e3, e5 |
| GPIO9 | I²C SCL | AHT10, MPU6050, BMP280 (shared bus) | e2, e4, e6 |
| GPIO10 | SPI SS | RC522 | e12 |
| GPIO11 | SPI MOSI | RC522 | e13 |
| GPIO12 | SPI SCK | RC522 | e14 |
| GPIO13 | SPI MISO | RC522 | e15 |
| GPIO14 | SPI RST | RC522 (label "GPIO14 (RST)") | e16 |

### 9.2 I²C addresses (from block labels)

| Sensor | Address | Measurement |
|---|---|---|
| AHT10 | 0x38 | Temp + Humidity |
| MPU6050 | 0x68 | Accel + Gyro |
| BMP280 | 0x76 | Pressure + Altitude |

### 9.3 Power rails and timing parameters

| Item | Value (from source) |
|---|---|
| Board pins | 3V3, GND, 5V |
| Power supply block | 12 V / 1 A → relay → load (Fan/Motor/Bulb) |
| Breadboard note | Common Rails: 3.3V & GND (dashed block) |
| Serial baud | 115200 |
| Sensor read interval | 500 ms (flowchart timer + drv2) |
| Browser polling | JavaScript fetch('/data') every 1s |
| Web server | Port 80; routes /, /data, /relay, /led (/relay?state=, /led?state= in drv3) |
| Wi-Fi band | 2.4 GHz (Layer 3) |
| AP fallback IP | 192.168.4.1 |

---

## 10. Theory and Working Principle

1. **Three complementary views.** The wiring tab defines *what is connected*; the flowchart tab defines *what runs and when*; the dataflow tab defines *how values move from sensor to browser*.
2. **Bus separation.** I²C (two shared lines, SDA/SCL on GPIO8/9) carries the three addressable sensors; SPI (five lines, GPIO10–14) carries the RC522; dedicated GPIO lines handle TRIG/ECHO, the IR digital output, the LED, and the relay control — matching the legend's color classes (I²C blue, SPI pink, GPIO yellow, actuator green, power red/orange).
3. **Boot → serve → loop.** Serial init → GPIO mode configuration → parallel I²C/SPI init → sensor init → Wi-Fi decision (STA gets an IP from the router; NO/FAIL falls back to AP at 192.168.4.1) → web server on port 80 registers routes → MAIN LOOP.
4. **Dual-rate runtime.** The loop services HTTP continuously (`server.handleClient()`), reads all sensors only when the 500 ms timer elapses (YES → read → update globals → LOOP BACK), and answers browser requests (GET / dashboard, GET /data JSON, GET /relay or /led actuator toggle) on the NO path.
5. **Data path to the user.** Sensors → drivers → processing (type conversion, range validation, globals) → HTTP/TCP-IP over 2.4 GHz Wi-Fi → HTML/CSS cards + JavaScript fetch every 1 s → DOM updates; control buttons travel back as /relay and /led requests (df11–df13 dashed HTTP requests, df10 JSON response).

---

## 11. Software Stack (as documented inside the diagrams)

| Aspect | Documented content |
|---|---|
| Sensor drivers | Adafruit_AHTX0, Adafruit_MPU6050, Adafruit_BMP280, MFRC522 |
| Processing | Read every 500ms; type conversion; range validation; store in globals |
| Web server | Port 80; routes `/`, `/data` (JSON), `/relay?state=`, `/led?state=` |
| Wi-Fi stack | STA / AP mode; DHCP client; TCP/IP; HTTP handling |
| Client side | HTML/CSS UI (cards + layout); `fetch('/data')` every 1s; DOM update; control buttons (Relay / LED) |
| RAM globals | temp, humidity, pressure, distance, accel/gyro, RFID UID, relay/led state |

---

## 12. How to Open the File (verbatim options)

### Option 1 — Online (easiest)

1. Go to https://app.diagrams.net
2. Choose "Open Existing Diagram"
3. Paste XML or upload saved .drawio file

### Option 2 — Desktop

Download draw.io desktop from github.com/jgraph/drawio-desktop — File → Open → select esp32_sensor_hub.drawio

### Option 3 — VS Code

Install "Draw.io Integration" extension — Save file as .drawio and open in VS Code

**Export note (verbatim):** "You can then export as PNG, PDF, SVG, or JPEG for reports/presentations!"

---

## 13. Features (What's Included — the 3 tabs)

### 13.1 Wiring Diagram

1. Complete pin-by-pin connections
2. ESP32-S3 with all GPIO labels
3. Color-coded buses (I²C blue, SPI pink, GPIO yellow, Actuators green, Power red)
4. 12V supply → Relay → Load path
5. WiFi to Browser flow
6. Legend with warnings

### 13.2 System Flowchart

1. Boot sequence (Serial → GPIO → I²C/SPI → Sensors → WiFi)
2. STA vs AP mode decision
3. Main loop logic with 500ms timer
4. HTTP request handling branches

### 13.3 Data Flow Architecture

1. 4-layer architecture (Physical → ESP32 → Network → Presentation)
2. Shows sensor drivers, processing, web server, WiFi stack
3. Multiple client devices (PC/Mobile/Tablet)
4. Request/response flow with JSON

---

## 14. Advantages

- **Complete, ready-to-open package** — one `mxfile` with three coordinated tabs; no reconstruction needed (How-to-Use is four steps).
- **Three views of one system** — wiring (hardware), flowchart (runtime), dataflow (software architecture) cross-reference the same pins, rates, and routes.
- **Pin-exact wiring** — every edge names its signal (TRIG, ECHO, SS, MOSI, SCK, MISO, RST, 12V, Wi-Fi, HTTP) and both endpoints.
- **Documented bus addressing** — I²C addresses (0x38, 0x68, 0x76) printed on the sensor blocks; SPI mapping on the pins.
- **Color-coded legend** — five bus/power classes plus an explicit safety note.
- **Dual-mode networking built in** — STA with router IP, AP fallback at 192.168.4.1, so the hub stays reachable without infrastructure.
- **Named software stack** — driver libraries, routes, RAM globals, and client polling interval are all inside the diagram (no guesswork).
- **Three open paths** — diagrams.net online, desktop app, or VS Code extension; exports to PNG, PDF, SVG, JPEG.
- **Layered architecture makes extension clear** — new sensors plug into Layer 1/2, new clients into Layer 4.

---

## 15. Disadvantages and Limitations

- **No firmware included** — the diagrams document drivers, routes, and timing, but the chat contains no Arduino/ESP-IDF sketch (Flag F4).
- **ECHO divider is warned, not drawn** — the 1kΩ+2kΩ divider required by the HC-SR04 appears only as a legend note, not as a component (Flag F2).
- **Power distribution is partial** — only the 12 V → relay → load path has explicit edges; 5 V (relay) and 3.3 V (sensors) sources and the ESP32's 5 V input are implied by the breadboard note (Flag F3).
- **Flowchart SPI box omits SS** — SCK/MOSI/MISO listed, but GPIO10 (SS) is not (Flag F5).
- **Relay logic level unspecified** — "(5V, Controls 12V load)" does not state whether GPIO4's 3.3 V drive is accepted (Flag F6).
- **No STA reconnect loop** — the Wi-Fi decision is one-shot in the flowchart (Flag F9).
- **No BOM or costs** — component list/prices absent (Flag F7).
- **Static drawing** — no electrical-rule check, no net labels beyond edge values, no connector pinout for the DevKit itself.

---

## 16. Precautions

1. **HC-SR04 ECHO must be divided to 3.3 V** — verbatim legend: "All GND common. HC-SR04 ECHO needs voltage divider (1kΩ+2kΩ) to 3.3V!" Implement the divider before wiring ECHO to GPIO6 (Flag F2).
2. **All grounds must be common** — the same legend note; the breadboard block restates "Common Rails: 3.3V & GND".
3. **Keep 12 V out of logic pins** — the 12 V/1 A supply feeds the relay and load only (e17, e18); sensors and the ESP32 run on 3.3 V/5 V rails.
4. **Relay drive level** — verify the 5 V relay module accepts 3.3 V GPIO4 control before relying on e11 (Flag F6).
5. **Respect the documented pin map** — firmware must use SDA=8, SCL=9, TRIG=5, ECHO=6, IR=7, LED=2, relay=4, SPI 10/11/12/13, RST=14 to match the drawing and the init boxes.
6. **LED series resistor** — the diagram specifies LED + 220 Ω; do not drive the LED bare from GPIO2.
7. **Wi-Fi band** — ESP32-S3 is 2.4 GHz (Layer 3); do not expect 5 GHz association.

---

## 17. Enhancements, Advancements, and Future-Proofing

### 17.1 Enhancements Directly Implied by the Source

- **Draw the missing pieces** the flags identify: ECHO divider component, 5 V/3.3 V power entry, SS in the flowchart's SPI box, STA retry loop, relay logic-level note (Flags F2–F6, F9).
- **Add a firmware tab** — the diagrams already name the four driver libraries and four routes; a sketch tab would complete the package (Flag F4).
- **Add a BOM tab** with part numbers and prices (Flag F7).

### 17.2 Advancements Represented in the Source

- **Dual-mode self-recovery networking** — STA for normal operation, AP fallback (192.168.4.1) keeps the dashboard reachable when the router is absent.
- **Layered data-flow design** — sensor → processing → network → presentation separation lets any layer evolve independently (e.g., new clients are just Layer 4 boxes).
- **Rate-decoupled loop** — continuous HTTP servicing with a 500 ms sensor cadence and 1 s client polling balances responsiveness and load.

### 17.3 Future-Proofing

- The GPIO map (§9) is the single source of truth for firmware changes; keeping init boxes (SDA=8/SCL=9, SCK=12/MOSI=11/MISO=13) in sync with it prevents drift (Flag F5 notes one existing drift).
- The four route slots (`/`, `/data`, `/relay?state=`, `/led?state=`) are the extension points for new actuators or endpoints.
- Layer 4's fetch-based polling can be upgraded (WebSocket/SSE) without touching Layers 1–2.
- The file opens in three environments (web, desktop, VS Code) and exports to four formats — it remains editable and archivable without vendor lock-in.

---

## 18. Cost Analysis

The chat contains **no pricing figures** — it delivers a diagram file only (no BOM, no module costs). No costs are invented here (Flag F7).

---

## 19. User Questions and Doubts

### 19.1 Asked in the Chat (verbatim)

**Q.** "a" — title-only request; the answer delivers the complete draw.io XML for the ESP32-S3 Sensor Hub with usage instructions, three-tab description, and open/export options (Flag F1).

### 19.2 Questions This Guide Answers

**Q1. What exactly did the chat deliver?**
**A.** The complete `mxfile` XML for `esp32_sensor_hub.drawio` — three tabs (Wiring Diagram, System Flowchart, Data Flow Architecture) — plus How-to-Use steps, What's Included, and three open options (§5–§13, full XML in §21).

**Q2. Which GPIO connects to what?**
**A.** GPIO2 LED · GPIO4 relay · GPIO5 TRIG · GPIO6 ECHO · GPIO7 IR · GPIO8 SDA · GPIO9 SCL · GPIO10 SS · GPIO11 MOSI · GPIO12 SCK · GPIO13 MISO · GPIO14 RST (§9.1).

**Q3. What are the I²C addresses?**
**A.** AHT10 0x38, MPU6050 0x68, BMP280 0x76 — printed on the sensor blocks (§9.2).

**Q4. What is the critical wiring warning?**
**A.** Verbatim: "⚠ Note: All GND common. HC-SR04 ECHO needs voltage divider (1kΩ+2kΩ) to 3.3V!" (§6.4, §16).

**Q5. How does the device get on the network?**
**A.** Flowchart: "Connect to WiFi?" — YES → Station Mode (get IP from router); NO / FAIL → Access Point Mode (IP: 192.168.4.1); both paths start the web server on Port 80 (§7).

**Q6. What does the firmware do each cycle?**
**A.** MAIN LOOP: `server.handleClient()` serves HTTP; every 500 ms the timer fires → read AHT10/MPU6050/BMP280/HC-SR04/RC522/IR → update globals → LOOP BACK; browser requests hit GET / (dashboard), GET /data (JSON), GET /relay or /led (toggle actuator) (§7).

**Q7. What libraries are named?**
**A.** Adafruit_AHTX0, Adafruit_MPU6050, Adafruit_BMP280, MFRC522 (§11).

**Q8. How do I open and export the file?**
**A.** app.diagrams.net → Open Existing Diagram; or draw.io desktop (github.com/jgraph/drawio-desktop) → File → Open; or VS Code "Draw.io Integration" extension. Export as PNG, PDF, SVG, or JPEG (§12).

**Q9. How often does the browser refresh?**
**A.** JavaScript `fetch('/data')` every 1 s (Layer 4), against a 500 ms sensor read (Layer 2).

---

## 20. Open Items, Placeholders, and Contradictions (flags)

| ID | Type | Item | Detail |
|---|---|---|---|
| F1 | Format | Title-only question | The chat title is just "a"; no separate question text — the answer's content (draw.io package) defines the report. |
| F2 | Incomplete drawing | ECHO divider not drawn | The critical warning (1kΩ+2kΩ divider to 3.3 V) exists only in legend cell lg6; no divider component appears in the wiring diagram. |
| F3 | Incomplete drawing | Power rails partial | Explicit edges exist only for 12 V → relay → load (e17, e18). The 5 V relay supply, 3.3 V sensor rails, and the ESP32's 5 V input are not drawn; the dashed breadboard note ("Common Rails: 3.3V & GND") implies them. |
| F4 | Missing artifact | No firmware | The chat documents drivers, routes, and timing inside diagram boxes but includes no source code. |
| F5 | Internal inconsistency | SS missing from flowchart SPI box | Wiring defines GPIO10 (SS) via e12/p_g10; the flowchart's "Init SPI Bus (SCK=12, MOSI=11, MISO=13)" omits SS. |
| F6 | Missing spec | Relay input level | "Relay Module (5V, Controls 12V load)" driven directly by GPIO4; logic-level compatibility (3.3 V control) is not stated. |
| F7 | Scope note | No cost data | No BOM or prices appear in the chat; §18 records this rather than inventing figures. |
| F8 | Rendering note | Emoji → ASCII mapping | XML values contain five emoji glyphs (U+26A1 high-voltage, U+1F4F6 antenna-bars, U+1F5A5 computer, U+1F4F1 mobile-phone, U+1F4BB laptop; and ⚠ warning-sign in lg6). This report's copy maps them to `[bolt] [wifi] [pc] [mobile] [tablet]` for print rendering; ⚠ and I²C/Ω/→ glyphs are retained. The untouched original is delivered as `esp32_sensor_hub.drawio`. |
| F9 | Design gap | No Wi-Fi retry loop | The flowchart's decision is one-shot: YES → STA, NO/FAIL → AP; no edge returns to "Connect to WiFi?" for reconnect attempts. |
| F10 | Metadata note | File date | Root `mxfile` carries `modified="2024-01-15T10:00:00.000Z"` (host app.diagrams.net, version 24.0.0, etag esp32hub) — predates this refinement; preserved as given. |

---

## 21. Appendix A — Complete draw.io XML (verbatim, emoji mapped per F8)

The block below is the full content of `esp32_sensor_hub.drawio` as delivered, with only the seven emoji glyphs replaced by the ASCII tags listed in Flag F8 (all tags appear inside `value="..."` attributes, so the XML remains well-formed). The untouched original (emoji intact) is shipped alongside this report as `esp32_sensor_hub.drawio`.

```text
<mxfile host="app.diagrams.net" modified="2024-01-15T10:00:00.000Z" agent="Mozilla/5.0" version="24.0.0" etag="esp32hub">
  <diagram name="Wiring Diagram" id="wiring">
    <mxGraphModel dx="1800" dy="1200" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1600" pageHeight="1200" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <!-- Title -->
        <mxCell id="title" value="ESP32-S3 Complete Sensor Hub - Wiring Diagram" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=24;fontStyle=1;fontColor=#1A237E;" vertex="1" parent="1">
          <mxGeometry x="400" y="20" width="800" height="40" as="geometry" />
        </mxCell>
        
        <!-- ESP32-S3 Main Board -->
        <mxCell id="esp32" value="ESP32-S3&#xa;DevKit" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#1976D2;strokeColor=#0D47A1;fontColor=#FFFFFF;fontSize=18;fontStyle=1;strokeWidth=3;" vertex="1" parent="1">
          <mxGeometry x="680" y="450" width="240" height="380" as="geometry" />
        </mxCell>
        
        <!-- Left Pins on ESP32 -->
        <mxCell id="p_3v3" value="3V3" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FF5252;strokeColor=#C62828;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="470" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_gnd" value="GND" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#212121;strokeColor=#000000;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="500" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_5v" value="5V" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FF9800;strokeColor=#E65100;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="530" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g2" value="GPIO2" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#4CAF50;strokeColor=#1B5E20;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="570" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g4" value="GPIO4" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#4CAF50;strokeColor=#1B5E20;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="600" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g5" value="GPIO5" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#4CAF50;strokeColor=#1B5E20;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="630" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g6" value="GPIO6" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#4CAF50;strokeColor=#1B5E20;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="660" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g7" value="GPIO7" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#4CAF50;strokeColor=#1B5E20;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="640" y="690" width="40" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g8" value="GPIO8 (SDA)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#00BCD4;strokeColor=#006064;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="620" y="720" width="60" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g9" value="GPIO9 (SCL)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#00BCD4;strokeColor=#006064;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="620" y="750" width="60" height="20" as="geometry" />
        </mxCell>
        
        <!-- Right Pins -->
        <mxCell id="p_g10" value="GPIO10 (SS)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#E91E63;strokeColor=#880E4F;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="920" y="470" width="70" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g11" value="GPIO11 (MOSI)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#E91E63;strokeColor=#880E4F;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="920" y="500" width="80" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g12" value="GPIO12 (SCK)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#E91E63;strokeColor=#880E4F;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="920" y="530" width="80" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g13" value="GPIO13 (MISO)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#E91E63;strokeColor=#880E4F;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="920" y="560" width="80" height="20" as="geometry" />
        </mxCell>
        <mxCell id="p_g14" value="GPIO14 (RST)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#E91E63;strokeColor=#880E4F;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="920" y="590" width="80" height="20" as="geometry" />
        </mxCell>
        
        <!-- AHT10 Sensor -->
        <mxCell id="aht10" value="AHT10&#xa;Temp + Humidity&#xa;(I²C: 0x38)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="80" y="100" width="140" height="80" as="geometry" />
        </mxCell>
        
        <!-- MPU6050 -->
        <mxCell id="mpu6050" value="MPU6050&#xa;Accel + Gyro&#xa;(I²C: 0x68)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="80" y="240" width="140" height="80" as="geometry" />
        </mxCell>
        
        <!-- BMP280 -->
        <mxCell id="bmp280" value="BMP280&#xa;Pressure + Altitude&#xa;(I²C: 0x76)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="80" y="380" width="140" height="80" as="geometry" />
        </mxCell>
        
        <!-- HC-SR04 Ultrasonic -->
        <mxCell id="ultrasonic" value="HC-SR04&#xa;Ultrasonic Sensor&#xa;TRIG | ECHO" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF9C4;strokeColor=#F57F17;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="80" y="540" width="140" height="80" as="geometry" />
        </mxCell>
        
        <!-- IR Sensor -->
        <mxCell id="ir_sensor" value="IR Sensor&#xa;Obstacle Detection&#xa;(Digital OUT)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF9C4;strokeColor=#F57F17;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="80" y="700" width="140" height="80" as="geometry" />
        </mxCell>
        
        <!-- LED -->
        <mxCell id="led" value="LED + 220Ω&#xa;(Output Indicator)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#C8E6C9;strokeColor=#2E7D32;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="80" y="840" width="140" height="70" as="geometry" />
        </mxCell>
        
        <!-- RFID RC522 -->
        <mxCell id="rfid" value="RC522 RFID&#xa;Card Reader&#xa;(SPI)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F8BBD0;strokeColor=#C2185B;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="1280" y="380" width="140" height="90" as="geometry" />
        </mxCell>
        
        <!-- Relay Module -->
        <mxCell id="relay" value="Relay Module&#xa;(5V, Controls 12V load)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#C8E6C9;strokeColor=#2E7D32;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="1280" y="540" width="160" height="80" as="geometry" />
        </mxCell>
        
        <!-- 12V Power Supply -->
        <mxCell id="power12v" value="12V / 1A&#xa;Power Supply" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFCCBC;strokeColor=#BF360C;fontSize=12;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="1280" y="700" width="160" height="70" as="geometry" />
        </mxCell>
        
        <!-- Load / Motor Icon -->
        <mxCell id="load" value="Load&#xa;(Fan/Motor/Bulb)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE0B2;strokeColor=#E65100;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="1280" y="810" width="160" height="60" as="geometry" />
        </mxCell>
        
        <!-- Breadboard Note -->
        <mxCell id="bboard" value="[bolt] Breadboard&#xa;(Common Rails: 3.3V &amp; GND)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFECB3;strokeColor=#FF6F00;fontSize=11;fontStyle=1;dashed=1;" vertex="1" parent="1">
          <mxGeometry x="380" y="950" width="240" height="60" as="geometry" />
        </mxCell>
        
        <!-- WiFi Cloud -->
        <mxCell id="wifi" value="[wifi] Wi-Fi&#xa;Router" style="ellipse;whiteSpace=wrap;html=1;fillColor=#B39DDB;strokeColor=#4527A0;fontSize=12;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="1000" y="200" width="120" height="70" as="geometry" />
        </mxCell>
        
        <!-- Browser -->
        <mxCell id="browser" value="[pc] Web Browser&#xa;http://ESP32_IP&#xa;(Dashboard)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="1180" y="180" width="160" height="80" as="geometry" />
        </mxCell>
        
        <!-- === CONNECTIONS === -->
        
        <!-- I2C bus lines - AHT10 -->
        <mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#0288D1;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="aht10" target="p_g8">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#0288D1;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="aht10" target="p_g9">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- I2C - MPU6050 -->
        <mxCell id="e3" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#0288D1;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="mpu6050" target="p_g8">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e4" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#0288D1;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="mpu6050" target="p_g9">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- I2C - BMP280 -->
        <mxCell id="e5" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#0288D1;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="bmp280" target="p_g8">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e6" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#0288D1;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="bmp280" target="p_g9">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- Ultrasonic TRIG/ECHO -->
        <mxCell id="e7" value="TRIG" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#F57F17;strokeWidth=2;endArrow=none;fontSize=10;" edge="1" parent="1" source="ultrasonic" target="p_g5">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e8" value="ECHO" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#F57F17;strokeWidth=2;endArrow=none;fontSize=10;" edge="1" parent="1" source="ultrasonic" target="p_g6">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- IR Sensor -->
        <mxCell id="e9" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#F57F17;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="ir_sensor" target="p_g7">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- LED -->
        <mxCell id="e10" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#2E7D32;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="led" target="p_g2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- Relay -->
        <mxCell id="e11" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#2E7D32;strokeWidth=2;endArrow=none;" edge="1" parent="1" source="relay" target="p_g4">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- RFID SPI Connections -->
        <mxCell id="e12" value="SS" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#C2185B;strokeWidth=2;endArrow=none;fontSize=10;" edge="1" parent="1" source="rfid" target="p_g10">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e13" value="MOSI" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#C2185B;strokeWidth=2;endArrow=none;fontSize=10;" edge="1" parent="1" source="rfid" target="p_g11">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e14" value="SCK" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#C2185B;strokeWidth=2;endArrow=none;fontSize=10;" edge="1" parent="1" source="rfid" target="p_g12">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e15" value="MISO" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#C2185B;strokeWidth=2;endArrow=none;fontSize=10;" edge="1" parent="1" source="rfid" target="p_g13">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e16" value="RST" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#C2185B;strokeWidth=2;endArrow=none;fontSize=10;" edge="1" parent="1" source="rfid" target="p_g14">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- 12V power to relay -->
        <mxCell id="e17" value="12V" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#BF360C;strokeWidth=3;endArrow=classic;fontSize=10;fontStyle=1;" edge="1" parent="1" source="power12v" target="relay">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- Relay to load -->
        <mxCell id="e18" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#E65100;strokeWidth=3;endArrow=classic;" edge="1" parent="1" source="relay" target="load">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- WiFi to ESP32 -->
        <mxCell id="e19" value="Wi-Fi" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#4527A0;strokeWidth=2;dashed=1;endArrow=classic;fontSize=11;fontStyle=1;" edge="1" parent="1" source="esp32" target="wifi">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- WiFi to Browser -->
        <mxCell id="e20" value="HTTP" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#4527A0;strokeWidth=2;dashed=1;endArrow=classic;fontSize=11;fontStyle=1;" edge="1" parent="1" source="wifi" target="browser">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- LEGEND -->
        <mxCell id="legend_bg" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FAFAFA;strokeColor=#616161;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="1000" y="900" width="440" height="220" as="geometry" />
        </mxCell>
        <mxCell id="legend_title" value="LEGEND" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontSize=14;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="1000" y="905" width="440" height="25" as="geometry" />
        </mxCell>
        <mxCell id="lg1" value="I²C Bus (Blue)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="1020" y="940" width="180" height="25" as="geometry" />
        </mxCell>
        <mxCell id="lg2" value="SPI Bus (Pink)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#F8BBD0;strokeColor=#C2185B;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="1020" y="975" width="180" height="25" as="geometry" />
        </mxCell>
        <mxCell id="lg3" value="Digital GPIO (Yellow)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFF9C4;strokeColor=#F57F17;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="1020" y="1010" width="180" height="25" as="geometry" />
        </mxCell>
        <mxCell id="lg4" value="Output/Actuator (Green)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#C8E6C9;strokeColor=#2E7D32;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="1020" y="1045" width="180" height="25" as="geometry" />
        </mxCell>
        <mxCell id="lg5" value="Power (Red/Orange)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#FFCCBC;strokeColor=#BF360C;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="1020" y="1080" width="180" height="25" as="geometry" />
        </mxCell>
        <mxCell id="lg6" value="⚠ Note: All GND common. HC-SR04 ECHO needs voltage divider (1kΩ+2kΩ) to 3.3V!" style="text;html=1;strokeColor=none;fillColor=none;align=left;fontSize=10;fontColor=#D84315;" vertex="1" parent="1">
          <mxGeometry x="1220" y="940" width="220" height="180" as="geometry" />
        </mxCell>
        
      </root>
    </mxGraphModel>
  </diagram>
  
  <diagram name="System Flowchart" id="flowchart">
    <mxGraphModel dx="1800" dy="1200" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1400" pageHeight="1200" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <!-- Title -->
        <mxCell id="ft" value="ESP32-S3 Sensor Hub - System Flowchart" style="text;html=1;strokeColor=none;fillColor=none;align=center;fontSize=22;fontStyle=1;fontColor=#1A237E;" vertex="1" parent="1">
          <mxGeometry x="350" y="20" width="700" height="40" as="geometry" />
        </mxCell>
        
        <!-- START -->
        <mxCell id="start" value="START / Power ON" style="ellipse;whiteSpace=wrap;html=1;fillColor=#4CAF50;strokeColor=#1B5E20;fontColor=#FFFFFF;fontSize=14;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="600" y="80" width="200" height="60" as="geometry" />
        </mxCell>
        
        <!-- Init Serial -->
        <mxCell id="init_serial" value="Initialize Serial (115200)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#BBDEFB;strokeColor=#1565C0;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="600" y="180" width="200" height="50" as="geometry" />
        </mxCell>
        
        <!-- Init Pins -->
        <mxCell id="init_pins" value="Configure GPIO Pins&#xa;(Input/Output modes)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#BBDEFB;strokeColor=#1565C0;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="600" y="260" width="200" height="60" as="geometry" />
        </mxCell>
        
        <!-- Init I2C -->
        <mxCell id="init_i2c" value="Init I²C Bus&#xa;(SDA=8, SCL=9)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="300" y="360" width="180" height="60" as="geometry" />
        </mxCell>
        
        <!-- Init SPI -->
        <mxCell id="init_spi" value="Init SPI Bus&#xa;(SCK=12, MOSI=11, MISO=13)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F8BBD0;strokeColor=#C2185B;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="900" y="360" width="220" height="60" as="geometry" />
        </mxCell>
        
        <!-- Init sensors -->
        <mxCell id="init_sensors" value="Initialize Sensors:&#xa;• AHT10 • MPU6050&#xa;• BMP280 • RC522" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#C8E6C9;strokeColor=#2E7D32;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="600" y="460" width="200" height="80" as="geometry" />
        </mxCell>
        
        <!-- WiFi -->
        <mxCell id="wifi_check" value="Connect to WiFi?" style="rhombus;whiteSpace=wrap;html=1;fillColor=#FFE082;strokeColor=#F57F17;fontSize=12;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="600" y="580" width="200" height="90" as="geometry" />
        </mxCell>
        
        <!-- STA -->
        <mxCell id="sta" value="Station Mode&#xa;Get IP from Router" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B39DDB;strokeColor=#4527A0;fontColor=#FFFFFF;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="330" y="600" width="180" height="60" as="geometry" />
        </mxCell>
        
        <!-- AP -->
        <mxCell id="ap" value="Access Point Mode&#xa;IP: 192.168.4.1" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EF9A9A;strokeColor=#C62828;fontColor=#FFFFFF;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="890" y="600" width="180" height="60" as="geometry" />
        </mxCell>
        
        <!-- Web Server -->
        <mxCell id="webserver" value="Start Web Server (Port 80)&#xa;Register Routes: / /data /relay /led" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#CE93D8;strokeColor=#6A1B9A;fontColor=#FFFFFF;fontSize=12;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="560" y="710" width="280" height="60" as="geometry" />
        </mxCell>
        
        <!-- LOOP START -->
        <mxCell id="loop_start" value="MAIN LOOP" style="ellipse;whiteSpace=wrap;html=1;fillColor=#FF7043;strokeColor=#BF360C;fontColor=#FFFFFF;fontSize=14;fontStyle=1;strokeWidth=2;" vertex="1" parent="1">
          <mxGeometry x="620" y="810" width="160" height="60" as="geometry" />
        </mxCell>
        
        <!-- Handle Client -->
        <mxCell id="handle_client" value="server.handleClient()&#xa;(Serve HTTP requests)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFCCBC;strokeColor=#BF360C;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="200" y="910" width="220" height="60" as="geometry" />
        </mxCell>
        
        <!-- Timer check -->
        <mxCell id="timer" value="500ms Elapsed?" style="rhombus;whiteSpace=wrap;html=1;fillColor=#FFE082;strokeColor=#F57F17;fontSize=12;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="600" y="900" width="200" height="90" as="geometry" />
        </mxCell>
        
        <!-- Read Sensors -->
        <mxCell id="read_sensors" value="Read All Sensors:&#xa;• AHT10 → Temp/Humidity&#xa;• MPU6050 → Accel/Gyro&#xa;• BMP280 → Pressure/Alt&#xa;• HC-SR04 → Distance&#xa;• RC522 → RFID UID&#xa;• IR → Digital state" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#DCEDC8;strokeColor=#558B2F;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="960" y="880" width="220" height="140" as="geometry" />
        </mxCell>
        
        <!-- Update State -->
        <mxCell id="update" value="Update Global Variables" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F0F4C3;strokeColor=#827717;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="990" y="1060" width="160" height="50" as="geometry" />
        </mxCell>
        
        <!-- Client Request -->
        <mxCell id="req" value="Browser Requests?" style="rhombus;whiteSpace=wrap;html=1;fillColor=#FFE082;strokeColor=#F57F17;fontSize=12;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="80" y="1030" width="200" height="80" as="geometry" />
        </mxCell>
        
        <!-- Serve HTML -->
        <mxCell id="serve_html" value="GET / → Serve Dashboard HTML" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="20" y="1160" width="200" height="50" as="geometry" />
        </mxCell>
        
        <mxCell id="serve_json" value="GET /data → Send JSON" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="240" y="1160" width="180" height="50" as="geometry" />
        </mxCell>
        
        <mxCell id="serve_ctrl" value="GET /relay or /led&#xa;→ Toggle Actuator" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;" vertex="1" parent="1">
          <mxGeometry x="440" y="1150" width="180" height="60" as="geometry" />
        </mxCell>
        
        <!-- Arrows -->
        <mxCell id="a1" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="start" target="init_serial">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a2" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="init_serial" target="init_pins">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a3" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="init_pins" target="init_i2c">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a4" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="init_pins" target="init_spi">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a5" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="init_i2c" target="init_sensors">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a6" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="init_spi" target="init_sensors">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a7" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="init_sensors" target="wifi_check">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a8" value="YES" style="endArrow=classic;html=1;strokeWidth=2;fontSize=11;fontStyle=1;fontColor=#2E7D32;" edge="1" parent="1" source="wifi_check" target="sta">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a9" value="NO / FAIL" style="endArrow=classic;html=1;strokeWidth=2;fontSize=11;fontStyle=1;fontColor=#C62828;" edge="1" parent="1" source="wifi_check" target="ap">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a10" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="sta" target="webserver">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a11" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="ap" target="webserver">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a12" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="webserver" target="loop_start">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a13" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="loop_start" target="handle_client">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a14" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="loop_start" target="timer">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a15" value="YES" style="endArrow=classic;html=1;strokeWidth=2;fontSize=11;fontStyle=1;fontColor=#2E7D32;" edge="1" parent="1" source="timer" target="read_sensors">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a16" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="read_sensors" target="update">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a17" value="LOOP BACK" style="endArrow=classic;html=1;strokeWidth=2;dashed=1;fontSize=10;fontStyle=1;fontColor=#BF360C;exitX=0.5;exitY=1;entryX=1;entryY=0.5;" edge="1" parent="1" source="update" target="loop_start">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a18" value="NO" style="endArrow=classic;html=1;strokeWidth=2;fontSize=11;fontStyle=1;fontColor=#C62828;exitX=0;exitY=0.5;" edge="1" parent="1" source="timer" target="req">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a19" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="handle_client" target="req">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a20" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="req" target="serve_html">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a21" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="req" target="serve_json">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="a22" style="endArrow=classic;html=1;strokeWidth=2;" edge="1" parent="1" source="req" target="serve_ctrl">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
      </root>
    </mxGraphModel>
  </diagram>
  
  <diagram name="Data Flow Architecture" id="dataflow">
    <mxGraphModel dx="1800" dy="1200" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1400" pageHeight="900" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <!-- Title -->
        <mxCell id="dt" value="Data Flow Architecture - Sensors → ESP32 → Web Dashboard" style="text;html=1;strokeColor=none;fillColor=none;align=center;fontSize=22;fontStyle=1;fontColor=#1A237E;" vertex="1" parent="1">
          <mxGeometry x="200" y="20" width="1000" height="40" as="geometry" />
        </mxCell>
        
        <!-- LAYER 1: Physical Sensors -->
        <mxCell id="layer1" value="LAYER 1: Physical Layer (Sensors &amp; Actuators)" style="text;html=1;strokeColor=none;fillColor=none;align=center;fontSize=14;fontStyle=1;fontColor=#0277BD;" vertex="1" parent="1">
          <mxGeometry x="50" y="80" width="500" height="30" as="geometry" />
        </mxCell>
        
        <mxCell id="s1" value="AHT10&#xa;(I²C)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="50" y="130" width="90" height="60" as="geometry" />
        </mxCell>
        <mxCell id="s2" value="MPU6050&#xa;(I²C)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="150" y="130" width="90" height="60" as="geometry" />
        </mxCell>
        <mxCell id="s3" value="BMP280&#xa;(I²C)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B3E5FC;strokeColor=#0277BD;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="250" y="130" width="90" height="60" as="geometry" />
        </mxCell>
        <mxCell id="s4" value="HC-SR04&#xa;(GPIO)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF9C4;strokeColor=#F57F17;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="350" y="130" width="90" height="60" as="geometry" />
        </mxCell>
        <mxCell id="s5" value="IR Sensor&#xa;(GPIO)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF9C4;strokeColor=#F57F17;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="450" y="130" width="90" height="60" as="geometry" />
        </mxCell>
        <mxCell id="s6" value="RC522&#xa;(SPI)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F8BBD0;strokeColor=#C2185B;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="550" y="130" width="90" height="60" as="geometry" />
        </mxCell>
        <mxCell id="a_led" value="LED&#xa;(GPIO)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#C8E6C9;strokeColor=#2E7D32;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="700" y="130" width="90" height="60" as="geometry" />
        </mxCell>
        <mxCell id="a_relay" value="Relay + 12V&#xa;(GPIO)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#C8E6C9;strokeColor=#2E7D32;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="800" y="130" width="100" height="60" as="geometry" />
        </mxCell>
        
        <!-- LAYER 2: ESP32 Processing -->
        <mxCell id="layer2" value="LAYER 2: ESP32-S3 Processing" style="text;html=1;strokeColor=none;fillColor=none;align=center;fontSize=14;fontStyle=1;fontColor=#1565C0;" vertex="1" parent="1">
          <mxGeometry x="50" y="240" width="500" height="30" as="geometry" />
        </mxCell>
        
        <mxCell id="esp_box" value="ESP32-S3 Microcontroller" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#1976D2;strokeColor=#0D47A1;fontColor=#FFFFFF;fontSize=14;fontStyle=1;strokeWidth=3;" vertex="1" parent="1">
          <mxGeometry x="50" y="290" width="850" height="220" as="geometry" />
        </mxCell>
        
        <mxCell id="drv1" value="Sensor Drivers&#xa;• Adafruit_AHTX0&#xa;• Adafruit_MPU6050&#xa;• Adafruit_BMP280&#xa;• MFRC522" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#E1F5FE;strokeColor=#0277BD;fontSize=10;" vertex="1" parent="1">
          <mxGeometry x="80" y="330" width="180" height="110" as="geometry" />
        </mxCell>
        
        <mxCell id="drv2" value="Data Processing&#xa;• Read every 500ms&#xa;• Type conversion&#xa;• Range validation&#xa;• Store in globals" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF3E0;strokeColor=#EF6C00;fontSize=10;" vertex="1" parent="1">
          <mxGeometry x="290" y="330" width="180" height="110" as="geometry" />
        </mxCell>
        
        <mxCell id="drv3" value="Web Server (Port 80)&#xa;• Route: /&#xa;• Route: /data (JSON)&#xa;• Route: /relay?state=&#xa;• Route: /led?state=" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F3E5F5;strokeColor=#6A1B9A;fontSize=10;" vertex="1" parent="1">
          <mxGeometry x="500" y="330" width="180" height="110" as="geometry" />
        </mxCell>
        
        <mxCell id="drv4" value="WiFi Stack&#xa;• STA / AP mode&#xa;• DHCP client&#xa;• TCP/IP&#xa;• HTTP handling" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDE7F6;strokeColor=#4527A0;fontSize=10;" vertex="1" parent="1">
          <mxGeometry x="700" y="330" width="180" height="110" as="geometry" />
        </mxCell>
        
        <mxCell id="ram" value="RAM (Global State Variables): temp, humidity, pressure, distance, accel/gyro, RFID UID, relay/led state" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFECB3;strokeColor=#FF6F00;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="80" y="460" width="800" height="40" as="geometry" />
        </mxCell>
        
        <!-- LAYER 3: Network -->
        <mxCell id="layer3" value="LAYER 3: Network Layer" style="text;html=1;strokeColor=none;fillColor=none;align=center;fontSize=14;fontStyle=1;fontColor=#4527A0;" vertex="1" parent="1">
          <mxGeometry x="50" y="540" width="500" height="30" as="geometry" />
        </mxCell>
        
        <mxCell id="net" value="[wifi] Wi-Fi Network (2.4 GHz) — HTTP over TCP/IP" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#B39DDB;strokeColor=#4527A0;fontColor=#FFFFFF;fontSize=13;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="50" y="580" width="850" height="60" as="geometry" />
        </mxCell>
        
        <!-- LAYER 4: Client -->
        <mxCell id="layer4" value="LAYER 4: Presentation Layer (Web Dashboard)" style="text;html=1;strokeColor=none;fillColor=none;align=center;fontSize=14;fontStyle=1;fontColor=#6A1B9A;" vertex="1" parent="1">
          <mxGeometry x="50" y="670" width="500" height="30" as="geometry" />
        </mxCell>
        
        <mxCell id="html" value="HTML/CSS UI&#xa;(Cards + Layout)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="50" y="720" width="180" height="60" as="geometry" />
        </mxCell>
        <mxCell id="js" value="JavaScript&#xa;fetch('/data') every 1s" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="260" y="720" width="180" height="60" as="geometry" />
        </mxCell>
        <mxCell id="dom" value="DOM Update&#xa;(Real-time values)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="470" y="720" width="180" height="60" as="geometry" />
        </mxCell>
        <mxCell id="ctrl" value="Control Buttons&#xa;(Relay / LED)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1C4E9;strokeColor=#4527A0;fontSize=11;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="680" y="720" width="180" height="60" as="geometry" />
        </mxCell>
        
        <!-- User Devices -->
        <mxCell id="pc" value="[pc] PC / Laptop" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F5F5F5;strokeColor=#616161;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="1000" y="620" width="150" height="60" as="geometry" />
        </mxCell>
        <mxCell id="mob" value="[mobile] Mobile" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F5F5F5;strokeColor=#616161;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="1000" y="700" width="150" height="60" as="geometry" />
        </mxCell>
        <mxCell id="tab" value="[tablet] Tablet" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F5F5F5;strokeColor=#616161;fontSize=12;" vertex="1" parent="1">
          <mxGeometry x="1000" y="780" width="150" height="60" as="geometry" />
        </mxCell>
        
        <!-- Data Flow Arrows -->
        <mxCell id="df1" value="Sensor Data" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#0277BD;fontSize=10;" edge="1" parent="1" source="s1" target="esp_box">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df2" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#0277BD;" edge="1" parent="1" source="s2" target="esp_box">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df3" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#0277BD;" edge="1" parent="1" source="s3" target="esp_box">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df4" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#F57F17;" edge="1" parent="1" source="s4" target="esp_box">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df5" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#F57F17;" edge="1" parent="1" source="s5" target="esp_box">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df6" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#C2185B;" edge="1" parent="1" source="s6" target="esp_box">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df7" value="Control" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#2E7D32;fontSize=10;" edge="1" parent="1" source="esp_box" target="a_led">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df8" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#2E7D32;" edge="1" parent="1" source="esp_box" target="a_relay">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <mxCell id="df9" style="endArrow=classic;html=1;strokeWidth=3;strokeColor=#4527A0;" edge="1" parent="1" source="esp_box" target="net">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df10" value="JSON Response" style="endArrow=classic;html=1;strokeWidth=3;strokeColor=#4527A0;fontSize=10;fontStyle=1;" edge="1" parent="1" source="net" target="html">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <mxCell id="df11" value="HTTP Request" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#6A1B9A;fontSize=10;dashed=1;" edge="1" parent="1" source="pc" target="net">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df12" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#6A1B9A;dashed=1;" edge="1" parent="1" source="mob" target="net">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="df13" style="endArrow=classic;html=1;strokeWidth=2;strokeColor=#6A1B9A;dashed=1;" edge="1" parent="1" source="tab" target="net">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

---

## 22. Refinement Summary

### 22.1 Structural changes made

- Reordered the single-answer chat into a publication-grade report: Abstract → Aim/Objectives → Verbatim Title → Must/Must-Not → Deliverable Overview (How-to-Use steps + file metadata) → the three diagram sections with full cell/edge tables (§6–§8) → consolidated pin/bus/timing tables (§9) → Theory → Software Stack → Open options (§12) → Features → Advantages → Disadvantages → Precautions → Enhancements/Future-Proofing → Cost note → Q&A → Flags → verbatim XML Appendix (§21) → this summary.
- Converted the three diagram tabs from raw XML into readable tables (37 wiring cells/edges, 41 flowchart nodes/edges, 25 dataflow cells/edges) while the complete XML is preserved in the appendix.
- Kept every literal string (pin labels, block values, route names, warnings, instructions, metadata attributes) exact; normalized only the source's decorative emoji markers (three section-label emoji in headings, and the XML's five emoji glyphs per Flag F8) so all four output formats render cleanly.
- Added labeled sections the source implied: Requirements, Theory, Software Stack, consolidated Pin Configuration, Precautions, Q&A, Flags — all grounded in the pasted chat.

### 22.2 Redundancies consolidated

- Pin usage appears in the wiring edges (§6.3), flowchart init boxes (§7.1), and dataflow buses (§8) — consolidated into the master GPIO table (§9.1) with cross-references.
- Timing values (500 ms, 1 s, port 80, 115200) appear in multiple diagram boxes — collected once in §9.3.
- The three "How to Open" options and export sentence live in §12; §5 keeps only the four How-to-Use steps.
- "What's Included" (§13) restates the diagram sections as ordered feature lists rather than duplicating their tables.
- The ECHO-divider warning appears in §6.4 (verbatim), §16 (precaution), and §20 (F2) — each has a distinct role: preservation, action, flag.

### 22.3 Ambiguities, contradictions, and incomplete placeholders found in the source

- **F1** — title-only "a" request.
- **F2** — ECHO voltage divider warned in the legend but not drawn.
- **F3** — power rails only partially drawn (12 V path explicit; 5 V/3.3 V implied).
- **F4** — no firmware despite a fully documented software stack.
- **F5** — flowchart SPI init omits SS=GPIO10 that the wiring defines.
- **F6** — relay module input logic level unspecified.
- **F7** — no BOM/cost data.
- **F8** — emoji glyphs mapped to ASCII tags in this report; untouched original shipped separately.
- **F9** — no Wi-Fi reconnect/retry path in the flowchart.
- **F10** — file metadata date 2024-01-15 preserved as given.

*End of report.*

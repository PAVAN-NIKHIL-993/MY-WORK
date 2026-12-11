# WhatsApp Communication Terminal with ESP32 — Project Report

**Document type:** Publication-grade project report refined from a complete chat
**Domain:** IoT messaging terminal · ESP32 · TFT/HMI · Node.js bridge · WhatsApp Web integration
**Source:** User-pasted chat — "WhatsApp terminal" (responder: Max)
**Refined:** 2026-12-07

---

## 1. Abstract

This report refines the complete "WhatsApp terminal" chat into a full project architecture. The system is a **phone-free WhatsApp client**: an **ESP32 DevKit V1** drives a **2.8" ILI9341 TFT (320×240)** and a **4×4 membrane keypad**, giving the user a chat list, message bubbles, a T9 multi-tap text entry line, and real-time notification popups with buzzer alerts. All WhatsApp traffic is handled by a **Node.js bridge server** on a PC that pairs with WhatsApp through a QR code (whatsapp-web.js + LocalAuth session), exposes a compact REST API over HTTP, and stores up to **50 conversations / 200 messages each** in memory. The ESP32 polls the bridge every **3 seconds** over WiFi, renders WhatsApp-like screens, and sends replies typed on the keypad. The report documents the complete system architecture, apparatus, pin configuration and wiring, theory of operation, **every source file verbatim** (bridge `package.json` + `server.js`; firmware `platformio.ini`, `config.h`, `t9input.h`, `ui.h`, `main.cpp`), the keypad control reference, the step-by-step deployment guide, first-boot sequence, troubleshooting table, features, advantages, disadvantages, precautions, enhancements, future-proofing, answered questions, and every flag found in the source.

---

## 2. Aim and Objectives

### 2.1 Aim

To build a **fully functional WhatsApp terminal** — browse conversations, read messages, type replies using T9 multi-tap input, and receive notification popups — **all without touching your phone**.

### 2.2 Objectives

1. Wire the ESP32 to the ILI9341 TFT, 4×4 keypad, and optional buzzer with a documented pin map.
2. Implement a Node.js WhatsApp bridge that pairs via QR code, persists its session (`./wa-session`), caches conversations, and serves a compact REST API for the ESP32.
3. Write ESP32 firmware (PlatformIO/Arduino) covering WiFi bring-up, server health check with QR wait, chat-list and chat-view screens, T9 multi-tap input, notification polling, and HTTP helpers.
4. Define a complete keypad control scheme for all three screens (chat list, chat view, notification popup).
5. Provide a deployment guide (server setup, firmware flash, first boot) and a troubleshooting table.

---

## 3. Requirement Statement — Must / Must Not

### 3.1 Must

- The terminal must **browse conversations** (paginated list with name, last message, unread badge, timestamp).
- The terminal must **read messages** (bubbles, group sender names, scroll, load older messages).
- The terminal must **send replies** typed via T9 multi-tap on the 4×4 keypad.
- The terminal must **show notification popups** for new messages, with buzzer alert and quick-open key.
- The bridge must expose a **compact JSON API** sized for the ESP32 (truncated names/previews/bodies).
- The bridge must **pair by QR code** and **persist the session** with `LocalAuth` (`./wa-session`).
- The firmware must **poll notifications** on a fixed interval (`POLL_INTERVAL_MS = 3000`).

### 3.2 Must Not

- Must **not require the phone** for day-to-day operation after QR linking (the chat's closing claim: *without touching your phone*).
- Must **not exceed memory budgets**: 200 messages per conversation, 50 conversations loaded, 50 queued notifications, 50 messages held in the firmware view.
- Must **not assume the bridge is reachable** — firmware retries the server 30× at 2 s and halts with an error screen if it cannot connect.

---

## 4. System Architecture

### 4.1 High-Level Architecture (from the source)

```text
┌─────────────┐     WiFi      ┌──────────────┐    WhatsApp    ┌─────────────┐
│   ESP32      │◄────────────► │  Node.js     │◄──────────────►│  WhatsApp   │
│   Terminal   │   HTTP/WS     │  Bridge      │   Web API      │  Servers    │
│              │               │  Server      │                │             │
│ ┌──────────┐ │               └──────────────┘                └─────────────┘
│ │ TFT Screen│ │
│ └──────────┘ │
│ ┌──────────┐ │
│ │4x4 Keypad│ │
│ └──────────┘ │
└─────────────┘
```

> Note: the diagram labels the ESP32↔bridge link "HTTP/WS", but the provided firmware uses **HTTP only** (`HTTPClient` GET/POST) and `package.json` contains no WebSocket library — see Flag F1.

### 4.2 Block Responsibilities

| Block | Role (from source) |
|---|---|
| ESP32 Terminal | TFT screen UI (chat list, messages, input bar, popups) · 4×4 keypad input · T9 text entry · WiFi HTTP client · 3 s notification polling · buzzer alerts |
| Node.js Bridge Server | WhatsApp Web session (QR pairing, LocalAuth) · in-memory conversation store (50 chats × 200 msgs) · notification queue (50) · REST API on port 3000 (0.0.0.0) · QR web page |
| WhatsApp Servers | Official WhatsApp Web API reached by `whatsapp-web.js` (via headless Chromium) |

### 4.3 Data Flows

1. **Pairing:** bridge emits `qr` → terminal shows "Scan QR at http://…" → user scans in WhatsApp **Linked Devices** → `ready` fires → bridge loads recent chats.
2. **Uplink (device → server):** ESP32 `GET /api/status`, `GET /api/chats`, `GET /api/messages/:chatId`, `POST /api/send`, `GET /api/notifications`.
3. **Downlink (WhatsApp → device):** `message` event → conversation store + unread++ → `pendingNotifications` queue → ESP32 poll drains queue → popup (other chat) or in-chat append + buzz (current chat).
4. **Phone-sent messages:** `message_create` (when `msg.fromMe`) keeps the local store consistent with messages sent from the phone.

---

## 5. Apparatus

### 5.1 Hardware Bill of Materials

| Component | Specification | Purpose |
|---|---|---|
| Microcontroller | ESP32 DevKit V1 | Terminal brain (WiFi + peripherals) |
| Display | 2.8" ILI9341 TFT (SPI, 320×240) | Chat UI, message bubbles, input line |
| Input | 4×4 Matrix Membrane Keypad | Navigation, T9 text entry, commands |
| Prototyping | Breadboard + Jumper Wires | Wiring |
| Buzzer (optional) | Passive buzzer on GPIO 5 | Notification tones |

### 5.2 Server-Side Apparatus

| Item | Detail (from source) |
|---|---|
| Host machine | A PC that **must stay running** (bridge host) |
| Runtime | Node.js + npm (`npm install`, `node server.js`) |
| WhatsApp account | Linked via QR scan (WhatsApp → Linked Devices) |
| Network | WiFi; troubleshooting notes specify verifying a **2.4 GHz** network |
| Server address | `SERVER_HOST` = PC's local IP (example `192.168.1.100`), port `3000` |

### 5.3 Software Dependencies

**Bridge (`package.json`):**

| Package | Version | Role |
|---|---|---|
| whatsapp-web.js | ^1.23.0 | WhatsApp Web client (QR pairing, messages) |
| express | ^4.18.2 | REST API server |
| qrcode-terminal | ^0.12.0 | QR code in the console |
| qrcode | ^1.5.3 | QR image for the `/qr` web page |

**Firmware (`platformio.ini`):**

| Library | Version | Role |
|---|---|---|
| bodmer/TFT_eSPI | ^2.5.30 | ILI9341 display driver |
| chris--a/Keypad | ^3.1.1 | 4×4 matrix keypad scanning |
| bblanchon/ArduinoJson | ^6.21.3 | JSON parse/serialize |

Build: `esp32dev` board · `espressif32` platform · Arduino framework · `monitor_speed = 115200` · `board_build.partitions = huge_app.csv`.

---

## 6. Pin Configuration and Wiring

### 6.1 Complete Wiring Diagram (from the source)

```text
ESP32 Pin    →    Component Pin
─────────────────────────────────────
# TFT Display (ILI9341 - SPI)
GPIO 18      →    TFT SCK (CLK)
GPIO 23      →    TFT MOSI (SDA/DIN)
GPIO 19      →    TFT MISO (not always needed)
GPIO 15      →    TFT CS
GPIO  2      →    TFT DC (Data/Command)
GPIO  4      →    TFT RST
3.3V         →    TFT VCC
GND          →    TFT GND
3.3V         →    TFT LED (Backlight)

# 4×4 Keypad
GPIO 13      →    ROW 1
GPIO 12      →    ROW 2
GPIO 14      →    ROW 3
GPIO 27      →    ROW 4
GPIO 26      →    COL 1
GPIO 25      →    COL 2
GPIO 33      →    COL 3
GPIO 32      →    COL 4

# Buzzer (Optional)
GPIO  5      →    Buzzer +
GND          →    Buzzer -
```

### 6.2 Pin Configuration Summary

| Function | GPIO | Notes |
|---|---|---|
| TFT SCK | 18 | Must match `-DTFT_SCLK=18` build flag |
| TFT MOSI | 23 | Must match `-DTFT_MOSI=23` |
| TFT MISO | 19 | "not always needed"; matches `-DTFT_MISO=19` |
| TFT CS | 15 | `-DTFT_CS=15` |
| TFT DC | 2 | `-DTFT_DC=2` |
| TFT RST | 4 | `-DTFT_RST=4` |
| TFT VCC / LED | 3.3V | Display and backlight both on 3.3 V |
| Keypad ROW1–4 | 13, 12, 14, 27 | `ROW1_PIN`…`ROW4_PIN` in `config.h` |
| Keypad COL1–4 | 26, 25, 33, 32 | `COL1_PIN`…`COL4_PIN` in `config.h` |
| Buzzer + | 5 | `BUZZER_PIN 5` (optional hardware) |

SPI timing (build flags): `SPI_FREQUENCY=40000000` (40 MHz), `SPI_READ_FREQUENCY=20000000` (20 MHz).

### 6.3 Physical Layout (from the source)

```text
Physical Layout:

    ┌─────────────────────────────────────────────┐
    │              ESP32 DevKit                    │
    │                                              │
    │  ┌───────────────────────────┐               │
    │  │                           │               │
    │  │    2.8" ILI9341 TFT      │               │
    │  │    320 × 240 pixels      │               │
    │  │                           │               │
    │  │  ┌─────────────────────┐  │               │
    │  │  │ Contact Name        │  │               │
    │  │  │─────────────────────│  │               │
    │  │  │ > Hey, are you      │  │               │
    │  │  │   coming tonight?   │  │               │
    │  │  │                     │  │               │
    │  │  │ < Yes, on my way!   │  │               │
    │  │  │─────────────────────│  │               │
    │  │  │ Input: Yes on m_    │  │               │
    │  │  └─────────────────────┘  │               │
    │  │                           │               │
    │  └───────────────────────────┘               │
    │                                              │
    │  ┌───────────────────┐                       │
    │  │ 1  │ 2  │ 3  │ A │  ← 4×4 Keypad         │
    │  │────│────│────│────│                       │
    │  │ 4  │ 5  │ 6  │ B │                       │
    │  │────│────│────│────│                       │
    │  │ 7  │ 8  │ 9  │ C │                       │
    │  │────│────│────│────│                       │
    │  │ *  │ 0  │ #  │ D │                       │
    │  └───────────────────┘                       │
    └─────────────────────────────────────────────┘
```

---

## 7. Theory and Working Principle

### 7.1 WhatsApp Linkage (Bridge Side)

- `whatsapp-web.js` starts a headless Chromium session (`puppeteer` with `--no-sandbox`, `--disable-setuid-sandbox`, `--disable-dev-shm-usage`, `--disable-accelerated-2d-canvas`, `--no-first-run`, `--disable-gpu`).
- Authentication uses `LocalAuth({ dataPath: './wa-session' })` — the session persists across restarts.
- On `qr`: the code is printed to the console (`qrcode-terminal`) **and** served at `http://localhost:3000/qr` as a data-URL image (page auto-refreshes every 5 s).
- On `ready`: the bridge loads up to `MAX_CONVERSATIONS = 50` chats, fetches the last **10 messages** per chat (`fetchMessages({ limit: 10 })`), sorts by timestamp, trims each conversation to `MAX_MESSAGES = 200`, and orders the chat list by last activity.
- `disconnected` / `auth_failure` events clear the `isReady` flag; the terminal then shows the QR flow again.

### 7.2 Message Lifecycle

1. **Incoming (`message` event):** resolve chat + contact → create conversation if new → push message (`body || '[media]'`) → `unread++` → trim to 200 → move chat to top of `chatOrder` → push a notification (queue capped at **50**, oldest dropped).
2. **Outgoing from phone (`message_create` with `fromMe`):** same store update without unread/notification.
3. **ESP32 poll (`GET /api/notifications`):** drains the queue (`splice(0)`) and returns compact records; the firmware either appends to the open chat (with `buzz(50)`) or shows a popup (with `buzz(200)`); pressing **D** on the popup opens that chat.
4. **Send (`POST /api/send`):** `client.sendMessage(chatId, message)` → local store append + chat moved to top → `{ success: true }`; failures return 500 and the firmware restores the typed text.

### 7.3 REST API Surface (ESP32 ⇄ Bridge)

| Endpoint | Method | Parameters / Body | Returns |
|---|---|---|---|
| `/api/status` | GET | — | `{ ready, hasQR, chats, pending }` |
| `/qr` | GET | — | HTML QR page (5 s refresh) or "Already connected!" |
| `/api/chats` | GET | `offset`, `limit` (default 10) | `{ total, offset, chats: [{ id, name(30), unread, last(50), time, group }] }` |
| `/api/messages/:chatId` | GET | `offset`, `limit` (default 15) | `{ name, total, messages: [{ f, s(20), b(200), t }] }`; marks chat read |
| `/api/send` | POST | `{ chatId, message }` | `{ success: true }` or 400/503/500 |
| `/api/notifications` | GET | — | `{ count, notifications: [{ chatId, name(30), sender(20), body(100), time, group }] }` (queue drained) |
| `/api/search` | GET | `q` (min 2 chars) | `{ results: [{ id, name(30), group }] }` (max 10) |

Truncation limits are the bandwidth contract with the ESP32 (name 30, preview 50, sender 20, message body 200/100 chars).

### 7.4 T9 / Multi-Tap Input Theory

- Keys `0–9` map to character cycles (`2` → `abc2`, `7` → `pqrs7`, `1` → `.,!?1`, `0` → `" 0"`, …).
- Pressing the same key again within `MULTI_TAP_TIMEOUT_MS = 800` cycles the character; timeout auto-commits the pending character (`checkTimeout`).
- Three modes cycle with **A** (or **#**): `abc` → `ABC` → `123` (numeric inserts digits directly).
- **B** backspace (removes uncommitted char first), **C** inserts a space, **\*** cycles punctuation `.,!?@:;'-()`, **D** commits and sends.
- The input bar scrolls horizontally when the cursor passes the visible width and blinks at `CURSOR_BLINK_MS = 500`.

### 7.5 UI Rendering Theory

- TFT in landscape (`setRotation(1)`), fixed layout: header 26 px, message area 186 px, input bar 28 px.
- Chat rows are 40 px tall → `MAX_VISIBLE_CHATS = MSG_AREA_HEIGHT / CHAT_ITEM_HEIGHT` = **4 visible rows** (derived — Flag F7).
- Messages render as rounded bubbles: own messages right-aligned (`COLOR_MY_MSG_BG`), theirs left-aligned (`COLOR_THEIR_MSG`), word-wrapped at ~35/38 chars, sender name line for group chats when the sender changes.
- Unread badges, selection highlight, and a header badge summarize unread counts; a notification popup overlays the top of the screen for `NOTIF_DISPLAY_MS = 4000`.
- After `SCREEN_TIMEOUT_MS = 60000` of inactivity the screen shows "Press any key" (backlight PWM dimming noted as a TODO in the code).

## 8. Bridge Server Implementation (Node.js)

### 8.1 `package.json`

```json
{
  "name": "whatsapp-esp32-bridge",
  "version": "1.0.0",
  "description": "WhatsApp bridge for ESP32 terminal",
  "main": "server.js",
  "scripts": {
    "start": "node server.js"
  },
  "dependencies": {
    "whatsapp-web.js": "^1.23.0",
    "express": "^4.18.2",
    "qrcode-terminal": "^0.12.0",
    "qrcode": "^1.5.3"
  }
}
```

### 8.2 `server.js` (complete, verbatim)

```javascript
const { Client, LocalAuth } = require('whatsapp-web.js');
const express = require('express');
const qrcode = require('qrcode-terminal');
const QRCode = require('qrcode');

const app = express();
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// ─── State ───────────────────────────────────────────────
let isReady = false;
let qrCodeData = null;
const MAX_MESSAGES = 200;
const MAX_CONVERSATIONS = 50;

// Store conversations: { chatId: { name, messages: [{from, body, timestamp}], unread } }
const conversations = new Map();
// Ordered list of chat IDs by last activity
let chatOrder = [];
// New message notification queue for ESP32 polling
const pendingNotifications = [];

// ─── WhatsApp Client ─────────────────────────────────────
const client = new Client({
    authStrategy: new LocalAuth({ dataPath: './wa-session' }),
    puppeteer: {
        headless: true,
        args: [
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-dev-shm-usage',
            '--disable-accelerated-2d-canvas',
            '--no-first-run',
            '--disable-gpu'
        ]
    }
});

client.on('qr', (qr) => {
    qrCodeData = qr;
    qrcode.generate(qr, { small: true });
    console.log('QR Code generated - scan with WhatsApp');
    console.log('Also available at http://localhost:3000/qr');
});

client.on('ready', async () => {
    isReady = true;
    qrCodeData = null;
    console.log('WhatsApp client is ready!');

    // Load recent chats
    try {
        const chats = await client.getChats();
        const recentChats = chats.slice(0, MAX_CONVERSATIONS);

        for (const chat of recentChats) {
            const chatId = chat.id._serialized;
            const name = chat.name || chat.id.user || 'Unknown';

            if (!conversations.has(chatId)) {
                conversations.set(chatId, {
                    name: name,
                    messages: [],
                    unread: chat.unreadCount || 0,
                    isGroup: chat.isGroup
                });
            }

            // Fetch last few messages
            try {
                const messages = await chat.fetchMessages({ limit: 10 });
                const conv = conversations.get(chatId);
                for (const msg of messages) {
                    conv.messages.push({
                        from: msg.fromMe ? 'me' : name,
                        body: msg.body || '[media]',
                        timestamp: msg.timestamp * 1000,
                        fromMe: msg.fromMe
                    });
                }
                // Sort by timestamp
                conv.messages.sort((a, b) => a.timestamp - b.timestamp);
                // Keep only recent
                if (conv.messages.length > MAX_MESSAGES) {
                    conv.messages = conv.messages.slice(-MAX_MESSAGES);
                }
            } catch (e) {
                // Some chats may fail to fetch
            }

            if (!chatOrder.includes(chatId)) {
                chatOrder.push(chatId);
            }
        }

        // Sort chatOrder by last message timestamp
        chatOrder.sort((a, b) => {
            const aConv = conversations.get(a);
            const bConv = conversations.get(b);
            const aTime = aConv.messages.length > 0
                ? aConv.messages[aConv.messages.length - 1].timestamp : 0;
            const bTime = bConv.messages.length > 0
                ? bConv.messages[bConv.messages.length - 1].timestamp : 0;
            return bTime - aTime;
        });

        console.log(`Loaded ${conversations.size} conversations`);
    } catch (err) {
        console.error('Error loading chats:', err);
    }
});

client.on('message', async (msg) => {
    if (!isReady) return;

    const chat = await msg.getChat();
    const contact = await msg.getContact();
    const chatId = chat.id._serialized;
    const senderName = contact.pushname || contact.name || contact.number || 'Unknown';
    const chatName = chat.name || senderName;

    // Create conversation if not exists
    if (!conversations.has(chatId)) {
        conversations.set(chatId, {
            name: chatName,
            messages: [],
            unread: 0,
            isGroup: chat.isGroup
        });
    }

    const conv = conversations.get(chatId);
    const messageData = {
        from: chat.isGroup ? senderName : chatName,
        body: msg.body || '[media]',
        timestamp: Date.now(),
        fromMe: false
    };

    conv.messages.push(messageData);
    conv.unread = (conv.unread || 0) + 1;

    // Trim old messages
    if (conv.messages.length > MAX_MESSAGES) {
        conv.messages = conv.messages.slice(-MAX_MESSAGES);
    }

    // Update chat order - move to top
    chatOrder = chatOrder.filter(id => id !== chatId);
    chatOrder.unshift(chatId);

    // Add to notification queue
    pendingNotifications.push({
        chatId: chatId,
        chatName: chatName,
        sender: chat.isGroup ? senderName : chatName,
        body: msg.body || '[media]',
        timestamp: Date.now(),
        isGroup: chat.isGroup
    });

    // Keep notification queue manageable
    if (pendingNotifications.length > 50) {
        pendingNotifications.splice(0, pendingNotifications.length - 50);
    }

    console.log(`New message from ${chatName}: ${msg.body}`);
});

client.on('message_create', async (msg) => {
    // Capture outgoing messages sent from phone
    if (!msg.fromMe || !isReady) return;

    const chat = await msg.getChat();
    const chatId = chat.id._serialized;
    const chatName = chat.name || chat.id.user || 'Unknown';

    if (!conversations.has(chatId)) {
        conversations.set(chatId, {
            name: chatName,
            messages: [],
            unread: 0,
            isGroup: chat.isGroup
        });
    }

    const conv = conversations.get(chatId);
    conv.messages.push({
        from: 'me',
        body: msg.body || '[media]',
        timestamp: Date.now(),
        fromMe: true
    });

    if (conv.messages.length > MAX_MESSAGES) {
        conv.messages = conv.messages.slice(-MAX_MESSAGES);
    }

    chatOrder = chatOrder.filter(id => id !== chatId);
    chatOrder.unshift(chatId);
});

client.on('disconnected', (reason) => {
    console.log('WhatsApp disconnected:', reason);
    isReady = false;
});

client.on('auth_failure', (msg) => {
    console.error('Authentication failure:', msg);
    isReady = false;
});

// ─── REST API for ESP32 ──────────────────────────────────

// Status endpoint
app.get('/api/status', (req, res) => {
    res.json({
        ready: isReady,
        hasQR: qrCodeData !== null,
        chats: conversations.size,
        pending: pendingNotifications.length
    });
});

// QR code display page
app.get('/qr', async (req, res) => {
    if (!qrCodeData) {
        return res.send(isReady
            ? '<h1>Already connected!</h1>'
            : '<h1>Waiting for QR code...</h1><meta http-equiv="refresh" content="3">');
    }
    try {
        const qrImage = await QRCode.toDataURL(qrCodeData);
        res.send(`
            <html><body style="display:flex;justify-content:center;align-items:center;
                   height:100vh;background:#111;flex-direction:column">
                <h1 style="color:#25D366">Scan with WhatsApp</h1>
                <img src="${qrImage}" style="width:400px;height:400px"/>
                <meta http-equiv="refresh" content="5">
            </body></html>
        `);
    } catch (e) {
        res.status(500).send('Error generating QR');
    }
});

// Get chat list (for ESP32 conversation selector)
// Returns compact format for low-bandwidth ESP32
app.get('/api/chats', (req, res) => {
    const offset = parseInt(req.query.offset) || 0;
    const limit = parseInt(req.query.limit) || 10;

    const chatList = [];
    const slice = chatOrder.slice(offset, offset + limit);

    for (const chatId of slice) {
        const conv = conversations.get(chatId);
        if (!conv) continue;

        const lastMsg = conv.messages.length > 0
            ? conv.messages[conv.messages.length - 1] : null;

        chatList.push({
            id: chatId,
            name: conv.name.substring(0, 30),
            unread: conv.unread || 0,
            last: lastMsg ? lastMsg.body.substring(0, 50) : '',
            time: lastMsg ? lastMsg.timestamp : 0,
            group: conv.isGroup || false
        });
    }

    res.json({
        total: chatOrder.length,
        offset: offset,
        chats: chatList
    });
});

// Get messages for a specific chat
app.get('/api/messages/:chatId', (req, res) => {
    const chatId = req.params.chatId;
    const offset = parseInt(req.query.offset) || 0;
    const limit = parseInt(req.query.limit) || 15;

    const conv = conversations.get(chatId);
    if (!conv) {
        return res.status(404).json({ error: 'Chat not found' });
    }

    // Mark as read
    conv.unread = 0;

    // Return messages from end (most recent)
    const total = conv.messages.length;
    const start = Math.max(0, total - offset - limit);
    const end = Math.max(0, total - offset);
    const msgs = conv.messages.slice(start, end);

    // Compact format for ESP32
    const compactMsgs = msgs.map(m => ({
        f: m.fromMe ? 1 : 0,
        s: m.fromMe ? 'me' : m.from.substring(0, 20),
        b: m.body.substring(0, 200),
        t: m.timestamp
    }));

    res.json({
        name: conv.name,
        total: total,
        messages: compactMsgs
    });
});

// Send a message
app.post('/api/send', async (req, res) => {
    if (!isReady) {
        return res.status(503).json({ error: 'WhatsApp not connected' });
    }

    const { chatId, message } = req.body;

    if (!chatId || !message) {
        return res.status(400).json({ error: 'Missing chatId or message' });
    }

    try {
        await client.sendMessage(chatId, message);

        // Update local conversation
        const conv = conversations.get(chatId);
        if (conv) {
            conv.messages.push({
                from: 'me',
                body: message,
                timestamp: Date.now(),
                fromMe: true
            });

            // Move chat to top
            chatOrder = chatOrder.filter(id => id !== chatId);
            chatOrder.unshift(chatId);
        }

        res.json({ success: true });
    } catch (err) {
        console.error('Send error:', err);
        res.status(500).json({ error: 'Failed to send message' });
    }
});

// Poll for new notifications (ESP32 polls this)
app.get('/api/notifications', (req, res) => {
    const notifications = pendingNotifications.splice(0);
    res.json({
        count: notifications.length,
        notifications: notifications.map(n => ({
            chatId: n.chatId,
            name: n.chatName.substring(0, 30),
            sender: n.sender.substring(0, 20),
            body: n.body.substring(0, 100),
            time: n.timestamp,
            group: n.isGroup
        }))
    });
});

// Search contacts for new conversation
app.get('/api/search', async (req, res) => {
    if (!isReady) {
        return res.status(503).json({ error: 'Not connected' });
    }

    const query = (req.query.q || '').toLowerCase();
    if (query.length < 2) {
        return res.json({ results: [] });
    }

    const results = [];
    for (const [chatId, conv] of conversations) {
        if (conv.name.toLowerCase().includes(query)) {
            results.push({
                id: chatId,
                name: conv.name.substring(0, 30),
                group: conv.isGroup || false
            });
        }
        if (results.length >= 10) break;
    }

    res.json({ results });
});

// ─── Start Server ────────────────────────────────────────
const PORT = process.env.PORT || 3000;
app.listen(PORT, '0.0.0.0', () => {
    console.log(`Bridge server running on port ${PORT}`);
    console.log(`QR Code page: http://localhost:${PORT}/qr`);
    console.log('Starting WhatsApp client...');
    client.initialize();
});
```

---

## 9. ESP32 Firmware (complete, verbatim)

### 9.1 `platformio.ini`

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
lib_deps =
    bodmer/TFT_eSPI@^2.5.30
    chris--a/Keypad@^3.1.1
    bblanchon/ArduinoJson@^6.21.3
board_build.partitions = huge_app.csv

build_flags =
    -DUSER_SETUP_LOADED=1
    -DILI9341_DRIVER=1
    -DTFT_MISO=19
    -DTFT_MOSI=23
    -DTFT_SCLK=18
    -DTFT_CS=15
    -DTFT_DC=2
    -DTFT_RST=4
    -DSPI_FREQUENCY=40000000
    -DSPI_READ_FREQUENCY=20000000
```

### 9.2 `include/config.h`

```cpp
#ifndef CONFIG_H
#define CONFIG_H

// ─── WiFi Configuration ─────────────────────────────
#define WIFI_SSID     "YourWiFiSSID"
#define WIFI_PASSWORD "YourWiFiPassword"

// ─── Server Configuration ────────────────────────────
#define SERVER_HOST   "192.168.1.100"   // Your PC's IP
#define SERVER_PORT   3000

// ─── Display Configuration ──────────────────────────
#define SCREEN_WIDTH  320
#define SCREEN_HEIGHT 240

// Colors (RGB565)
#define COLOR_BG          0x0000  // Black
#define COLOR_HEADER      0x1B03  // Dark green (WhatsApp-like)
#define COLOR_HEADER_TEXT 0xFFFF  // White
#define COLOR_MY_MSG_BG   0x2545  // Dark teal
#define COLOR_THEIR_MSG   0x2104  // Dark gray
#define COLOR_TEXT         0xFFFF  // White
#define COLOR_TEXT_DIM     0x8410  // Gray
#define COLOR_INPUT_BG    0x18E3  // Very dark gray
#define COLOR_CURSOR       0x07E0  // Green
#define COLOR_UNREAD      0x07E0  // Green for unread badges
#define COLOR_SELECTED    0x2945  // Selection highlight
#define COLOR_SEPARATOR   0x2104  // Line separator

// ─── Keypad Pin Configuration ───────────────────────
#define ROW1_PIN 13
#define ROW2_PIN 12
#define ROW3_PIN 14
#define ROW4_PIN 27
#define COL1_PIN 26
#define COL2_PIN 25
#define COL3_PIN 33
#define COL4_PIN 32

// ─── Buzzer ─────────────────────────────────────────
#define BUZZER_PIN    5
#define BUZZ_FREQ     2000
#define BUZZ_DURATION 100

// ─── Timing ─────────────────────────────────────────
#define POLL_INTERVAL_MS     3000   // Poll for notifications
#define KEY_DEBOUNCE_MS      200
#define MULTI_TAP_TIMEOUT_MS 800
#define CURSOR_BLINK_MS      500
#define SCREEN_TIMEOUT_MS    60000  // Dim screen after 1 min

#endif
```

### 9.3 `include/t9input.h`

```cpp
#ifndef T9INPUT_H
#define T9INPUT_H

#include <Arduino.h>
#include "config.h"

// T9/Multi-tap input mapping
// Key '2' = a,b,c,2  Key '3' = d,e,f,3  etc.
class T9Input {
public:
    enum InputMode {
        MODE_LOWERCASE,
        MODE_UPPERCASE,
        MODE_NUMERIC,
        MODE_COUNT
    };

    T9Input() : mode(MODE_LOWERCASE), lastKey('\0'), tapCount(0),
                lastKeyTime(0), committed(true) {}

    // Process a key press, returns true if buffer changed
    bool processKey(char key, String& buffer, int& cursorPos) {
        unsigned long now = millis();

        // Special keys
        switch (key) {
            case 'A':  // Mode toggle
                cycleMode();
                committed = true;
                return true;

            case 'B':  // Backspace
                if (cursorPos > 0) {
                    if (!committed) {
                        // Remove uncommitted char
                        buffer.remove(cursorPos - 1, 1);
                        cursorPos--;
                        committed = true;
                    } else {
                        buffer.remove(cursorPos - 1, 1);
                        cursorPos--;
                    }
                }
                lastKey = '\0';
                return true;

            case 'C':  // Space
                commitCurrent(buffer, cursorPos);
                buffer = buffer.substring(0, cursorPos) + ' '
                       + buffer.substring(cursorPos);
                cursorPos++;
                committed = true;
                lastKey = '\0';
                return true;

            case 'D':  // Enter/Send
                commitCurrent(buffer, cursorPos);
                return true;

            case '#':  // Symbols toggle
                commitCurrent(buffer, cursorPos);
                cycleMode();
                return true;

            case '*':  // Commit current + special chars
                if (!committed) {
                    commitCurrent(buffer, cursorPos);
                } else {
                    // Insert common punctuation cycle
                    static const char punct[] = ".,!?@:;'-()";
                    static int punctIdx = 0;
                    if (lastKey == '*' && (now - lastKeyTime) < MULTI_TAP_TIMEOUT_MS) {
                        buffer.setCharAt(cursorPos - 1, punct[punctIdx % sizeof(punct) - 1]);
                        punctIdx++;
                    } else {
                        punctIdx = 0;
                        buffer = buffer.substring(0, cursorPos)
                               + String(punct[0])
                               + buffer.substring(cursorPos);
                        cursorPos++;
                        committed = false;
                    }
                }
                lastKey = '*';
                lastKeyTime = now;
                return true;

            default:
                break;
        }

        // Number keys 0-9
        if (key >= '0' && key <= '9') {
            if (mode == MODE_NUMERIC) {
                commitCurrent(buffer, cursorPos);
                buffer = buffer.substring(0, cursorPos)
                       + String(key)
                       + buffer.substring(cursorPos);
                cursorPos++;
                committed = true;
                lastKey = '\0';
                return true;
            }

            // Multi-tap text input
            const char* chars = getCharsForKey(key);
            if (!chars) return false;

            int numChars = strlen(chars);

            if (key == lastKey && !committed
                && (now - lastKeyTime) < MULTI_TAP_TIMEOUT_MS) {
                // Same key pressed again within timeout - cycle
                tapCount = (tapCount + 1) % numChars;
                char c = chars[tapCount];
                if (mode == MODE_UPPERCASE && c >= 'a' && c <= 'z') {
                    c -= 32;
                }
                buffer.setCharAt(cursorPos - 1, c);
            } else {
                // New key or timeout
                commitCurrent(buffer, cursorPos);
                tapCount = 0;
                char c = chars[0];
                if (mode == MODE_UPPERCASE && c >= 'a' && c <= 'z') {
                    c -= 32;
                }
                buffer = buffer.substring(0, cursorPos)
                       + String(c)
                       + buffer.substring(cursorPos);
                cursorPos++;
                committed = false;
            }

            lastKey = key;
            lastKeyTime = now;
            return true;
        }

        return false;
    }

    // Check if current character should be committed due to timeout
    bool checkTimeout(String& buffer, int& cursorPos) {
        if (!committed && (millis() - lastKeyTime) > MULTI_TAP_TIMEOUT_MS) {
            committed = true;
            lastKey = '\0';
            return true;  // Character was auto-committed
        }
        return false;
    }

    void commitCurrent(String& buffer, int& cursorPos) {
        committed = true;
        lastKey = '\0';
    }

    InputMode getMode() const { return mode; }

    const char* getModeName() const {
        switch (mode) {
            case MODE_LOWERCASE: return "abc";
            case MODE_UPPERCASE: return "ABC";
            case MODE_NUMERIC:   return "123";
            default: return "???";
        }
    }

    bool isCommitted() const { return committed; }

private:
    InputMode mode;
    char lastKey;
    int tapCount;
    unsigned long lastKeyTime;
    bool committed;

    void cycleMode() {
        mode = (InputMode)((mode + 1) % MODE_COUNT);
    }

    const char* getCharsForKey(char key) {
        switch (key) {
            case '0': return " 0";
            case '1': return ".,!?1";
            case '2': return "abc2";
            case '3': return "def3";
            case '4': return "ghi4";
            case '5': return "jkl5";
            case '6': return "mno6";
            case '7': return "pqrs7";
            case '8': return "tuv8";
            case '9': return "wxyz9";
            default:  return nullptr;
        }
    }
};

#endif
```

### 9.4 `include/ui.h`

```cpp
#ifndef UI_H
#define UI_H

#include <TFT_eSPI.h>
#include "config.h"

// UI layout constants
#define HEADER_HEIGHT    26
#define INPUT_HEIGHT     28
#define MSG_AREA_Y       HEADER_HEIGHT
#define MSG_AREA_HEIGHT  (SCREEN_HEIGHT - HEADER_HEIGHT - INPUT_HEIGHT)
#define MSG_PADDING      4
#define CHAT_ITEM_HEIGHT 40
#define MAX_VISIBLE_CHATS (MSG_AREA_HEIGHT / CHAT_ITEM_HEIGHT)
#define FONT_HEIGHT      10
#define CHAR_WIDTH       6

class UIManager {
public:
    UIManager(TFT_eSPI& tft) : tft(tft) {}

    void init() {
        tft.init();
        tft.setRotation(1);  // Landscape
        tft.fillScreen(COLOR_BG);
        tft.setTextSize(1);
        tft.setTextColor(COLOR_TEXT, COLOR_BG);
    }

    void drawHeader(const char* title, int unreadTotal = 0, const char* rightText = nullptr) {
        tft.fillRect(0, 0, SCREEN_WIDTH, HEADER_HEIGHT, COLOR_HEADER);
        tft.setTextColor(COLOR_HEADER_TEXT, COLOR_HEADER);
        tft.setTextSize(1);

        // Title
        tft.setCursor(6, 8);
        tft.print(title);

        // Right side info
        if (rightText) {
            int tw = strlen(rightText) * CHAR_WIDTH;
            tft.setCursor(SCREEN_WIDTH - tw - 6, 8);
            tft.print(rightText);
        } else if (unreadTotal > 0) {
            // Draw unread badge
            String badge = String(unreadTotal);
            int bw = badge.length() * CHAR_WIDTH + 8;
            int bx = SCREEN_WIDTH - bw - 4;
            tft.fillRoundRect(bx, 4, bw, 18, 9, COLOR_UNREAD);
            tft.setTextColor(TFT_BLACK, COLOR_UNREAD);
            tft.setCursor(bx + 4, 8);
            tft.print(badge);
        }

        tft.setTextColor(COLOR_TEXT, COLOR_BG);
    }

    void drawChatList(
        const char* names[], const char* lastMsgs[],
        const int unreads[], int count, int selectedIdx, int scrollOffset
    ) {
        int y = MSG_AREA_Y;
        tft.fillRect(0, y, SCREEN_WIDTH, MSG_AREA_HEIGHT, COLOR_BG);

        for (int i = 0; i < count && i < MAX_VISIBLE_CHATS; i++) {
            int idx = i + scrollOffset;
            if (idx >= count) break;

            int itemY = y + i * CHAT_ITEM_HEIGHT;
            bool selected = (idx == selectedIdx);

            // Selection highlight
            if (selected) {
                tft.fillRect(0, itemY, SCREEN_WIDTH, CHAT_ITEM_HEIGHT, COLOR_SELECTED);
            }

            uint16_t bgColor = selected ? COLOR_SELECTED : COLOR_BG;

            // Chat name
            tft.setTextColor(COLOR_TEXT, bgColor);
            tft.setCursor(8, itemY + 4);

            // Truncate name
            String name = String(names[idx]);
            if (name.length() > 25) {
                name = name.substring(0, 22) + "...";
            }
            tft.print(name);

            // Unread badge
            if (unreads[idx] > 0) {
                String badge = String(unreads[idx]);
                int bw = badge.length() * CHAR_WIDTH + 6;
                int bx = SCREEN_WIDTH - bw - 6;
                tft.fillRoundRect(bx, itemY + 2, bw, 14, 7, COLOR_UNREAD);
                tft.setTextColor(TFT_BLACK, COLOR_UNREAD);
                tft.setCursor(bx + 3, itemY + 4);
                tft.print(badge);
            }

            // Last message preview
            tft.setTextColor(COLOR_TEXT_DIM, bgColor);
            tft.setCursor(8, itemY + 20);
            String preview = String(lastMsgs[idx]);
            if (preview.length() > 45) {
                preview = preview.substring(0, 42) + "...";
            }
            tft.print(preview);

            // Separator line
            if (i < count - 1) {
                tft.drawFastHLine(8, itemY + CHAT_ITEM_HEIGHT - 1,
                                  SCREEN_WIDTH - 16, COLOR_SEPARATOR);
            }
        }
    }

    void drawMessages(
        const bool fromMe[], const char* senders[],
        const char* bodies[], int count, int scrollOffset
    ) {
        tft.fillRect(0, MSG_AREA_Y, SCREEN_WIDTH, MSG_AREA_HEIGHT, COLOR_BG);

        int y = MSG_AREA_Y + 2;
        int maxY = MSG_AREA_Y + MSG_AREA_HEIGHT - 2;

        for (int i = scrollOffset; i < count; i++) {
            if (y >= maxY) break;

            bool mine = fromMe[i];
            String body = String(bodies[i]);
            String sender = String(senders[i]);

            // Calculate message bubble dimensions
            int maxCharsPerLine = mine ? 35 : 38;
            int lines = (body.length() / maxCharsPerLine) + 1;
            int bubbleHeight = lines * (FONT_HEIGHT + 2) + 8;
            bool showSender = !mine && (i == 0 ||
                              strcmp(senders[i], senders[i-1]) != 0 || fromMe[i-1]);

            if (showSender && !mine) {
                bubbleHeight += FONT_HEIGHT + 2;
            }

            if (y + bubbleHeight > maxY) {
                // Partial render or skip
                if (y + 14 > maxY) break;
                bubbleHeight = maxY - y;
            }

            int bubbleWidth = min((int)(body.length() * CHAR_WIDTH + 16),
                                  SCREEN_WIDTH - 40);
            bubbleWidth = max(bubbleWidth, 60);

            int bx, by = y;

            if (mine) {
                // Right-aligned
                bx = SCREEN_WIDTH - bubbleWidth - 4;
                tft.fillRoundRect(bx, by, bubbleWidth, bubbleHeight, 6, COLOR_MY_MSG_BG);

                // Message text
                tft.setTextColor(COLOR_TEXT, COLOR_MY_MSG_BG);
                drawWrappedText(bx + 6, by + 4, body, bubbleWidth - 12,
                                COLOR_MY_MSG_BG);
            } else {
                // Left-aligned
                bx = 4;
                tft.fillRoundRect(bx, by, bubbleWidth, bubbleHeight, 6, COLOR_THEIR_MSG);

                int textY = by + 4;

                // Sender name for group chats
                if (showSender) {
                    tft.setTextColor(COLOR_UNREAD, COLOR_THEIR_MSG);
                    tft.setCursor(bx + 6, textY);
                    tft.print(sender.substring(0, 20));
                    textY += FONT_HEIGHT + 2;
                }

                tft.setTextColor(COLOR_TEXT, COLOR_THEIR_MSG);
                drawWrappedText(bx + 6, textY, body, bubbleWidth - 12,
                                COLOR_THEIR_MSG);
            }

            y += bubbleHeight + 3;
        }
    }

    void drawInputBar(const String& text, int cursorPos, const char* modeName,
                      bool cursorVisible) {
        int y = SCREEN_HEIGHT - INPUT_HEIGHT;

        tft.fillRect(0, y, SCREEN_WIDTH, INPUT_HEIGHT, COLOR_INPUT_BG);
        tft.drawFastHLine(0, y, SCREEN_WIDTH, COLOR_SEPARATOR);

        // Mode indicator
        tft.setTextColor(COLOR_UNREAD, COLOR_INPUT_BG);
        tft.setCursor(4, y + 9);
        tft.print(modeName);

        // Input text
        tft.setTextColor(COLOR_TEXT, COLOR_INPUT_BG);
        int textX = 30;
        int maxDisplayChars = (SCREEN_WIDTH - textX - 10) / CHAR_WIDTH;

        String displayText = text;
        int displayCursor = cursorPos;

        // Scroll text if too long
        if (cursorPos > maxDisplayChars) {
            int startIdx = cursorPos - maxDisplayChars + 5;
            displayText = text.substring(startIdx);
            displayCursor = cursorPos - startIdx;
        } else if (displayText.length() > (unsigned)maxDisplayChars) {
            displayText = displayText.substring(0, maxDisplayChars);
        }

        tft.setCursor(textX, y + 9);
        tft.print(displayText);

        // Cursor
        if (cursorVisible) {
            int cx = textX + displayCursor * CHAR_WIDTH;
            tft.fillRect(cx, y + 6, 2, FONT_HEIGHT + 4, COLOR_CURSOR);
        }
    }

    void drawNotification(const char* sender, const char* message) {
        // Draw a notification popup at top
        int popH = 50;
        tft.fillRoundRect(10, 30, SCREEN_WIDTH - 20, popH, 8, COLOR_HEADER);
        tft.drawRoundRect(10, 30, SCREEN_WIDTH - 20, popH, 8, COLOR_UNREAD);

        tft.setTextColor(COLOR_UNREAD, COLOR_HEADER);
        tft.setCursor(18, 38);
        tft.print(String(sender).substring(0, 30));

        tft.setTextColor(COLOR_HEADER_TEXT, COLOR_HEADER);
        tft.setCursor(18, 55);
        String msg = String(message);
        if (msg.length() > 45) msg = msg.substring(0, 42) + "...";
        tft.print(msg);
    }

    void drawStatusScreen(const char* line1, const char* line2 = nullptr,
                          const char* line3 = nullptr) {
        tft.fillScreen(COLOR_BG);
        tft.setTextColor(COLOR_UNREAD, COLOR_BG);
        tft.setTextSize(2);

        int y = 60;
        if (line1) {
            tft.setCursor(centerText(line1, 2), y);
            tft.print(line1);
            y += 30;
        }

        tft.setTextSize(1);
        tft.setTextColor(COLOR_TEXT_DIM, COLOR_BG);
        if (line2) {
            tft.setCursor(centerText(line2, 1), y);
            tft.print(line2);
            y += 20;
        }
        if (line3) {
            tft.setCursor(centerText(line3, 1), y);
            tft.print(line3);
        }
    }

    void drawProgressBar(int x, int y, int w, int h, int percent) {
        tft.drawRect(x, y, w, h, COLOR_TEXT_DIM);
        int fillW = (w - 2) * percent / 100;
        tft.fillRect(x + 1, y + 1, fillW, h - 2, COLOR_UNREAD);
    }

private:
    TFT_eSPI& tft;

    int centerText(const char* text, int textSize) {
        int charW = CHAR_WIDTH * textSize;
        int textW = strlen(text) * charW;
        return (SCREEN_WIDTH - textW) / 2;
    }

    void drawWrappedText(int x, int y, const String& text, int maxWidth,
                         uint16_t bgColor) {
        int maxChars = maxWidth / CHAR_WIDTH;
        int pos = 0;
        int cy = y;

        while (pos < (int)text.length()) {
            int lineLen = min(maxChars, (int)text.length() - pos);

            // Try to break at word boundary
            if (pos + lineLen < (int)text.length() && lineLen == maxChars) {
                int lastSpace = text.lastIndexOf(' ', pos + lineLen);
                if (lastSpace > pos && lastSpace > pos + lineLen / 2) {
                    lineLen = lastSpace - pos;
                }
            }

            tft.setCursor(x, cy);
            tft.print(text.substring(pos, pos + lineLen));

            pos += lineLen;
            // Skip space at line break
            if (pos < (int)text.length() && text.charAt(pos) == ' ') pos++;
            cy += FONT_HEIGHT + 2;
        }
    }
};

#endif
```

### 9.5 `src/main.cpp`

```cpp
#include <Arduino.h>
#include <WiFi.h>
#include <HTTPClient.h>
#include <TFT_eSPI.h>
#include <Keypad.h>
#include <ArduinoJson.h>

#include "config.h"
#include "t9input.h"
#include "ui.h"

// ─── Hardware Objects ────────────────────────────────────
TFT_eSPI tft = TFT_eSPI();
UIManager ui(tft);
T9Input t9;

// Keypad setup
const byte ROWS = 4;
const byte COLS = 4;
char hexaKeys[ROWS][COLS] = {
    {'1', '2', '3', 'A'},
    {'4', '5', '6', 'B'},
    {'7', '8', '9', 'C'},
    {'*', '0', '#', 'D'}
};
byte rowPins[ROWS] = {ROW1_PIN, ROW2_PIN, ROW3_PIN, ROW4_PIN};
byte colPins[COLS] = {COL1_PIN, COL2_PIN, COL3_PIN, COL4_PIN};
Keypad keypad = Keypad(makeKeymap(hexaKeys), rowPins, colPins, ROWS, COLS);

// ─── Application State ──────────────────────────────────
enum AppScreen {
    SCREEN_BOOT,
    SCREEN_CONNECTING,
    SCREEN_CHAT_LIST,
    SCREEN_CHAT_VIEW,
    SCREEN_NOTIFICATION_POPUP
};

AppScreen currentScreen = SCREEN_BOOT;
AppScreen previousScreen = SCREEN_CHAT_LIST;

// Chat list state
struct ChatInfo {
    String id;
    String name;
    String lastMsg;
    int unread;
    bool isGroup;
};

ChatInfo chats[MAX_VISIBLE_CHATS + 5];
int chatCount = 0;
int chatTotalOnServer = 0;
int selectedChatIdx = 0;
int chatScrollOffset = 0;

// Message view state
struct MessageInfo {
    bool fromMe;
    String sender;
    String body;
};

MessageInfo messages[50];
int messageCount = 0;
int msgScrollOffset = 0;
int msgTotalOnServer = 0;
String currentChatId = "";
String currentChatName = "";

// Input state
String inputBuffer = "";
int cursorPos = 0;
bool cursorVisible = true;
unsigned long lastCursorBlink = 0;

// Timing
unsigned long lastPoll = 0;
unsigned long lastKeyPress = 0;
unsigned long lastActivity = 0;
bool screenDimmed = false;

// Notification popup
String notifSender = "";
String notifBody = "";
unsigned long notifTime = 0;
#define NOTIF_DISPLAY_MS 4000

// Network
String serverBase = "";
bool serverConnected = false;

// ─── Forward Declarations ────────────────────────────────
void connectWiFi();
bool checkServer();
void pollNotifications();
void fetchChatList();
void fetchMessages(const String& chatId, int offset = 0);
bool sendMessage(const String& chatId, const String& message);
void handleKeyInChatList(char key);
void handleKeyInChatView(char key);
void renderCurrentScreen();
void buzz(int duration = BUZZ_DURATION);
String httpGet(const String& url);
String httpPost(const String& url, const String& body);

// ─── Setup ───────────────────────────────────────────────
void setup() {
    Serial.begin(115200);
    Serial.println("\n=== WhatsApp Terminal ===");

    // Initialize buzzer
    pinMode(BUZZER_PIN, OUTPUT);

    // Initialize display
    ui.init();
    ui.drawStatusScreen("WhatsApp", "Terminal v1.0", "Initializing...");
    delay(1000);

    // Build server URL
    serverBase = "http://" + String(SERVER_HOST) + ":" + String(SERVER_PORT);

    // Connect WiFi
    currentScreen = SCREEN_CONNECTING;
    connectWiFi();

    // Check server
    ui.drawStatusScreen("Connecting", "to bridge server...");
    int retries = 0;
    while (!checkServer() && retries < 30) {
        delay(2000);
        retries++;
        String msg = "Attempt " + String(retries) + "/30";
        ui.drawStatusScreen("Connecting", "to bridge server...", msg.c_str());
    }

    if (!serverConnected) {
        ui.drawStatusScreen("ERROR", "Cannot reach server", serverBase.c_str());
        while (true) delay(1000);
    }

    // Load initial chat list
    ui.drawStatusScreen("Loading", "conversations...");
    fetchChatList();

    currentScreen = SCREEN_CHAT_LIST;
    lastActivity = millis();
    renderCurrentScreen();

    buzz(50);
    delay(100);
    buzz(50);
}

// ─── Main Loop ───────────────────────────────────────────
void loop() {
    unsigned long now = millis();

    // ── Handle keypad ──────────────────────────
    char key = keypad.getKey();
    if (key) {
        lastActivity = now;
        lastKeyPress = now;

        // Wake screen if dimmed
        if (screenDimmed) {
            screenDimmed = false;
            // Re-render without processing key
            renderCurrentScreen();
            return;
        }

        // Dismiss notification popup
        if (currentScreen == SCREEN_NOTIFICATION_POPUP) {
            currentScreen = previousScreen;
            renderCurrentScreen();
            if (key == 'D') {
                // Open the chat from notification
                // Find the chat in our list or load it
                currentScreen = SCREEN_CHAT_VIEW;
                fetchMessages(currentChatId);
                renderCurrentScreen();
            }
            return;
        }

        switch (currentScreen) {
            case SCREEN_CHAT_LIST:
                handleKeyInChatList(key);
                break;
            case SCREEN_CHAT_VIEW:
                handleKeyInChatView(key);
                break;
            default:
                break;
        }
    }

    // ── T9 timeout check ───────────────────────
    if (currentScreen == SCREEN_CHAT_VIEW) {
        if (t9.checkTimeout(inputBuffer, cursorPos)) {
            drawInputArea();
        }
    }

    // ── Cursor blink ───────────────────────────
    if (currentScreen == SCREEN_CHAT_VIEW && (now - lastCursorBlink) > CURSOR_BLINK_MS) {
        cursorVisible = !cursorVisible;
        lastCursorBlink = now;
        drawInputArea();
    }

    // ── Poll for notifications ─────────────────
    if ((now - lastPoll) > POLL_INTERVAL_MS) {
        lastPoll = now;
        pollNotifications();
    }

    // ── Notification popup timeout ─────────────
    if (currentScreen == SCREEN_NOTIFICATION_POPUP
        && (now - notifTime) > NOTIF_DISPLAY_MS) {
        currentScreen = previousScreen;
        renderCurrentScreen();
    }

    // ── Screen timeout ─────────────────────────
    if (!screenDimmed && (now - lastActivity) > SCREEN_TIMEOUT_MS) {
        screenDimmed = true;
        // Could dim backlight via PWM here
        tft.fillScreen(COLOR_BG);
        tft.setTextColor(COLOR_TEXT_DIM);
        tft.setCursor(120, 115);
        tft.print("Press any key");
    }

    delay(20);  // Small delay to prevent tight loop
}

// ─── WiFi Connection ─────────────────────────────────────
void connectWiFi() {
    ui.drawStatusScreen("Connecting WiFi", WIFI_SSID);

    WiFi.mode(WIFI_STA);
    WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

    int dots = 0;
    while (WiFi.status() != WL_CONNECTED) {
        delay(500);
        dots++;
        String progress = "";
        for (int i = 0; i < (dots % 10); i++) progress += ".";
        String status = "Connecting" + progress;
        tft.fillRect(0, 140, SCREEN_WIDTH, 20, COLOR_BG);
        tft.setTextColor(COLOR_TEXT_DIM, COLOR_BG);
        tft.setCursor(100, 140);
        tft.print(status);

        if (dots > 60) {
            ui.drawStatusScreen("WiFi FAILED", "Check credentials", WIFI_SSID);
            while (true) delay(1000);
        }
    }

    Serial.print("WiFi connected, IP: ");
    Serial.println(WiFi.localIP());

    String ip = WiFi.localIP().toString();
    ui.drawStatusScreen("WiFi Connected", ip.c_str());
    delay(1000);
}

// ─── Server Health Check ─────────────────────────────────
bool checkServer() {
    String response = httpGet("/api/status");
    if (response.length() == 0) return false;

    StaticJsonDocument<256> doc;
    if (deserializeJson(doc, response)) return false;

    serverConnected = true;
    bool ready = doc["ready"] | false;
    bool hasQR = doc["hasQR"] | false;

    if (!ready && hasQR) {
        ui.drawStatusScreen("Scan QR Code", "on your computer at:",
                            (serverBase + "/qr").c_str());
        // Wait until ready
        while (true) {
            delay(3000);
            response = httpGet("/api/status");
            if (response.length() > 0) {
                deserializeJson(doc, response);
                if (doc["ready"] | false) break;
            }
        }
        ui.drawStatusScreen("WhatsApp", "Connected!", "Loading chats...");
        delay(1500);
    } else if (!ready) {
        return false;
    }

    return true;
}

// ─── Poll Notifications ─────────────────────────────────
void pollNotifications() {
    if (WiFi.status() != WL_CONNECTED) return;

    String response = httpGet("/api/notifications");
    if (response.length() == 0) return;

    DynamicJsonDocument doc(4096);
    if (deserializeJson(doc, response)) return;

    int count = doc["count"] | 0;
    if (count == 0) return;

    JsonArray notifications = doc["notifications"];

    // Update chat list unreads
    bool chatListDirty = false;
    for (JsonObject notif : notifications) {
        String chatId = notif["chatId"] | "";
        String sender = notif["name"] | "Unknown";
        String body = notif["body"] | "";

        // Update unread count in local chat list
        for (int i = 0; i < chatCount; i++) {
            if (chats[i].id == chatId) {
                chats[i].unread++;
                chats[i].lastMsg = body;
                chatListDirty = true;
                break;
            }
        }

        // If we're in this chat, add the message
        if (currentChatId == chatId && currentScreen == SCREEN_CHAT_VIEW) {
            if (messageCount < 50) {
                messages[messageCount].fromMe = false;
                messages[messageCount].sender = sender;
                messages[messageCount].body = body;
                messageCount++;
                // Auto-scroll to bottom
                updateMsgScroll();
                renderMessages();
            }
            buzz(50);
        } else {
            // Show notification popup
            notifSender = sender;
            notifBody = body;
            currentChatId = chatId;  // For quick-open on 'D'
            notifTime = millis();
            previousScreen = currentScreen;
            currentScreen = SCREEN_NOTIFICATION_POPUP;
            ui.drawNotification(notifSender.c_str(), notifBody.c_str());
            buzz(200);
        }
    }

    // Refresh chat list if we're on that screen and data changed
    if (chatListDirty && currentScreen == SCREEN_CHAT_LIST) {
        fetchChatList();
        renderCurrentScreen();
    }
}

// ─── Fetch Chat List ─────────────────────────────────────
void fetchChatList() {
    String url = "/api/chats?offset=" + String(chatScrollOffset)
               + "&limit=" + String(MAX_VISIBLE_CHATS + 2);
    String response = httpGet(url);
    if (response.length() == 0) return;

    DynamicJsonDocument doc(8192);
    if (deserializeJson(doc, response)) return;

    chatTotalOnServer = doc["total"] | 0;
    JsonArray chatArray = doc["chats"];

    chatCount = 0;
    for (JsonObject chat : chatArray) {
        if (chatCount >= MAX_VISIBLE_CHATS + 2) break;

        chats[chatCount].id = chat["id"] | "";
        chats[chatCount].name = chat["name"] | "Unknown";
        chats[chatCount].lastMsg = chat["last"] | "";
        chats[chatCount].unread = chat["unread"] | 0;
        chats[chatCount].isGroup = chat["group"] | false;
        chatCount++;
    }
}

// ─── Fetch Messages ──────────────────────────────────────
void fetchMessages(const String& chatId, int offset) {
    String url = "/api/messages/" + chatId + "?offset=" + String(offset)
               + "&limit=15";
    String response = httpGet(url);
    if (response.length() == 0) return;

    DynamicJsonDocument doc(8192);
    if (deserializeJson(doc, response)) return;

    currentChatName = doc["name"] | "Chat";
    msgTotalOnServer = doc["total"] | 0;
    JsonArray msgArray = doc["messages"];

    if (offset == 0) {
        messageCount = 0;
    }

    for (JsonObject msg : msgArray) {
        if (messageCount >= 50) break;

        messages[messageCount].fromMe = (msg["f"] | 0) == 1;
        messages[messageCount].sender = msg["s"] | "?";
        messages[messageCount].body = msg["b"] | "";
        messageCount++;
    }

    updateMsgScroll();
}

// ─── Send Message ────────────────────────────────────────
bool sendMessage(const String& chatId, const String& message) {
    String body = "{\"chatId\":\"" + chatId + "\",\"message\":\""
                + message + "\"}";
    String response = httpPost("/api/send", body);

    if (response.length() == 0) return false;

    StaticJsonDocument<128> doc;
    if (deserializeJson(doc, response)) return false;

    return doc["success"] | false;
}

// ─── Key Handling: Chat List ─────────────────────────────
void handleKeyInChatList(char key) {
    switch (key) {
        case '2':  // Up
            if (selectedChatIdx > 0) {
                selectedChatIdx--;
                if (selectedChatIdx < chatScrollOffset) {
                    chatScrollOffset = selectedChatIdx;
                    fetchChatList();
                }
                renderCurrentScreen();
            }
            break;

        case '8':  // Down
            if (selectedChatIdx < chatCount - 1) {
                selectedChatIdx++;
                if (selectedChatIdx >= chatScrollOffset + MAX_VISIBLE_CHATS) {
                    chatScrollOffset++;
                    fetchChatList();
                }
                renderCurrentScreen();
            }
            break;

        case '5':  // Select / Enter
        case 'D':
            if (chatCount > 0) {
                currentChatId = chats[selectedChatIdx].id;
                currentChatName = chats[selectedChatIdx].name;
                currentScreen = SCREEN_CHAT_VIEW;
                inputBuffer = "";
                cursorPos = 0;
                msgScrollOffset = 0;
                fetchMessages(currentChatId);
                renderCurrentScreen();
            }
            break;

        case 'A':  // Refresh
            chatScrollOffset = 0;
            fetchChatList();
            renderCurrentScreen();
            break;

        case '4':  // Page up
            if (chatScrollOffset > 0) {
                chatScrollOffset = max(0, chatScrollOffset - MAX_VISIBLE_CHATS);
                selectedChatIdx = chatScrollOffset;
                fetchChatList();
                renderCurrentScreen();
            }
            break;

        case '6':  // Page down
            if (chatScrollOffset + MAX_VISIBLE_CHATS < chatTotalOnServer) {
                chatScrollOffset += MAX_VISIBLE_CHATS;
                selectedChatIdx = chatScrollOffset;
                fetchChatList();
                renderCurrentScreen();
            }
            break;

        default:
            break;
    }
}

// ─── Key Handling: Chat View ─────────────────────────────
void handleKeyInChatView(char key) {
    if (key == 'D') {
        // Send message
        t9.commitCurrent(inputBuffer, cursorPos);
        if (inputBuffer.length() > 0) {
            // Show sending indicator
            String msg = inputBuffer;
            inputBuffer = "";
            cursorPos = 0;

            ui.drawInputBar("Sending...", 0, t9.getModeName(), false);

            if (sendMessage(currentChatId, msg)) {
                // Add to local messages
                if (messageCount < 50) {
                    messages[messageCount].fromMe = true;
                    messages[messageCount].sender = "me";
                    messages[messageCount].body = msg;
                    messageCount++;
                    updateMsgScroll();
                }
                renderMessages();
                buzz(50);
            } else {
                // Failed - put message back
                inputBuffer = msg;
                cursorPos = msg.length();
                ui.drawInputBar("SEND FAILED!", 0, "ERR", false);
                delay(1500);
            }
            drawInputArea();
        }
        return;
    }

    if (key == '#' && inputBuffer.length() == 0) {
        // Back to chat list (only when input is empty, # also cycles mode)
        currentScreen = SCREEN_CHAT_LIST;
        fetchChatList();  // Refresh
        renderCurrentScreen();
        return;
    }

    // Scroll messages with empty input buffer
    if (inputBuffer.length() == 0) {
        switch (key) {
            case '2':  // Scroll up
                if (msgScrollOffset > 0) {
                    msgScrollOffset--;
                    renderMessages();
                }
                return;
            case '8':  // Scroll down
                if (msgScrollOffset < messageCount - 1) {
                    msgScrollOffset++;
                    renderMessages();
                }
                return;
            case '4':  // Load older messages
                if (messageCount < msgTotalOnServer) {
                    ui.drawStatusScreen("Loading", "older messages...");
                    fetchMessages(currentChatId, messageCount);
                    renderCurrentScreen();
                }
                return;
        }
    }

    // T9 text input
    bool changed = t9.processKey(key, inputBuffer, cursorPos);
    if (changed) {
        drawInputArea();
    }
}

// ─── Render Functions ────────────────────────────────────
void renderCurrentScreen() {
    switch (currentScreen) {
        case SCREEN_CHAT_LIST:
            renderChatList();
            break;
        case SCREEN_CHAT_VIEW:
            renderChatView();
            break;
        default:
            break;
    }
}

void renderChatList() {
    // Count total unread
    int totalUnread = 0;
    for (int i = 0; i < chatCount; i++) {
        totalUnread += chats[i].unread;
    }

    ui.drawHeader("WhatsApp Terminal", totalUnread);

    // Prepare arrays for UI
    const char* names[MAX_VISIBLE_CHATS + 5];
    const char* lastMsgs[MAX_VISIBLE_CHATS + 5];
    int unreads[MAX_VISIBLE_CHATS + 5];

    for (int i = 0; i < chatCount; i++) {
        names[i] = chats[i].name.c_str();
        lastMsgs[i] = chats[i].lastMsg.c_str();
        unreads[i] = chats[i].unread;
    }

    ui.drawChatList(names, lastMsgs, unreads, chatCount,
                    selectedChatIdx, chatScrollOffset);

    // Draw navigation hints at bottom
    drawNavHints("2/8:Nav  5:Open  A:Refresh");
}

void renderChatView() {
    String headerRight = String(messageCount) + " msgs";
    ui.drawHeader(currentChatName.c_str(), 0, headerRight.c_str());
    renderMessages();
    drawInputArea();
}

void renderMessages() {
    const bool fromMe[50];
    const char* senders[50];
    const char* bodies[50];

    // Create temporary arrays (can't use VLA with const easily)
    bool fmArr[50];
    const char* snArr[50];
    const char* bdArr[50];

    for (int i = 0; i < messageCount; i++) {
        fmArr[i] = messages[i].fromMe;
        snArr[i] = messages[i].sender.c_str();
        bdArr[i] = messages[i].body.c_str();
    }

    ui.drawMessages(fmArr, snArr, bdArr, messageCount, msgScrollOffset);
}

void drawInputArea() {
    ui.drawInputBar(inputBuffer, cursorPos, t9.getModeName(), cursorVisible);
}

void drawNavHints(const char* hints) {
    int y = SCREEN_HEIGHT - INPUT_HEIGHT;
    tft.fillRect(0, y, SCREEN_WIDTH, INPUT_HEIGHT, COLOR_INPUT_BG);
    tft.setTextColor(COLOR_TEXT_DIM, COLOR_INPUT_BG);
    tft.setCursor(8, y + 9);
    tft.print(hints);
}

void updateMsgScroll() {
    // Auto-scroll to show latest messages
    // Calculate how many messages fit on screen (rough estimate)
    int visibleMsgs = MSG_AREA_HEIGHT / 30;  // ~30px per message
    if (messageCount > visibleMsgs) {
        msgScrollOffset = messageCount - visibleMsgs;
    } else {
        msgScrollOffset = 0;
    }
}

// ─── Buzzer ──────────────────────────────────────────────
void buzz(int duration) {
    tone(BUZZER_PIN, BUZZ_FREQ, duration);
}

// ─── HTTP Helpers ────────────────────────────────────────
String httpGet(const String& path) {
    if (WiFi.status() != WL_CONNECTED) return "";

    HTTPClient http;
    http.setTimeout(5000);
    http.begin(serverBase + path);

    int httpCode = http.GET();
    String payload = "";

    if (httpCode == 200) {
        payload = http.getString();
    } else {
        Serial.printf("HTTP GET %s failed: %d\n", path.c_str(), httpCode);
    }

    http.end();
    return payload;
}

String httpPost(const String& path, const String& body) {
    if (WiFi.status() != WL_CONNECTED) return "";

    HTTPClient http;
    http.setTimeout(5000);
    http.begin(serverBase + path);
    http.addHeader("Content-Type", "application/json");

    int httpCode = http.POST(body);
    String payload = "";

    if (httpCode == 200) {
        payload = http.getString();
    } else {
        Serial.printf("HTTP POST %s failed: %d\n", path.c_str(), httpCode);
    }

    http.end();
    return payload;
}
```

---

## 10. Keypad Control Reference

### 10.1 Chat List Screen

| Key | Function |
|---|---|
| 2 | Navigate UP |
| 8 | Navigate DOWN |
| 4 | Page UP |
| 6 | Page DOWN |
| 5 | Open selected chat |
| D | Open selected chat |
| A | Refresh chat list |

### 10.2 Chat View Screen — when input is EMPTY

| Key | Function |
|---|---|
| 2 | Scroll messages UP |
| 8 | Scroll messages DOWN |
| 4 | Load older messages |
| # | Back to chat list |

### 10.3 Chat View Screen — T9 Multi-Tap Text Input

| Key | Function |
|---|---|
| 0 | Space / 0 |
| 1 | . , ! ? 1 |
| 2 | a b c 2 |
| 3 | d e f 3 |
| 4 | g h i 4 |
| 5 | j k l 5 |
| 6 | m n o 6 |
| 7 | p q r s 7 |
| 8 | t u v 8 |
| 9 | w x y z 9 |
| * | Punctuation cycle |
| A | Toggle abc/ABC/123 |
| B | Backspace |
| C | Insert Space |
| D | SEND message |
| # | Cycle input mode (when buffer non-empty) |

### 10.4 Notification Popup

| Key | Function |
|---|---|
| D | Open that chat |
| Other | Dismiss popup |

---

## 11. Setup and Deployment Guide

### Step 1: Set Up the Bridge Server

```bash
# On your PC (must stay running)
mkdir whatsapp-bridge && cd whatsapp-bridge

# Create package.json and server.js from above

npm install

# First run - will show QR code
node server.js
```

Open `http://localhost:3000/qr` in browser and scan the QR code with WhatsApp (Linked Devices).

### Step 2: Flash the ESP32

```bash
# Install PlatformIO CLI or use VS Code extension
# Create project structure:

whatsapp-terminal/
├── platformio.ini
├── include/
│   ├── config.h
│   ├── t9input.h
│   └── ui.h
└── src/
    └── main.cpp
```

Edit `config.h`:

- Set your WiFi credentials
- Set `SERVER_HOST` to your PC's local IP address

```bash
# Build and upload
pio run -t upload

# Monitor serial output
pio device monitor
```

### Step 3: First Boot Sequence

| # | Step |
|---|---|
| 1 | ESP32 boots → Shows "WhatsApp Terminal v1.0" |
| 2 | Connects to WiFi → Shows IP address |
| 3 | Connects to bridge server |
| 4 | If WhatsApp not linked → Shows "Scan QR at http://…" |
| 5 | Loads conversations → Shows chat list |
| 6 | Ready to use! |

### 11.1 Troubleshooting

| Issue | Solution |
|---|---|
| TFT blank/white | Check SPI wiring, verify pin defines match |
| Keypad no response | Verify row/col pins, check pull-up resistors |
| WiFi won't connect | Check SSID/password, verify 2.4GHz network |
| Server unreachable | Verify PC IP, check firewall allows port 3000 |
| QR won't scan | Use the `/qr` web page, ensure phone camera is clear |
| Messages don't send | Check WhatsApp session is active on bridge |
| Garbled display | Verify `TFT_ROTATION`, check SPI frequency |

---

## 12. Features

- Full chat-list browser with pagination (page up/down), selection highlight, unread badges, last-message previews, and refresh.
- WhatsApp-style message view: right/left bubbles, word wrap, group sender names, scroll, and older-message loading (`offset` paging).
- T9 multi-tap typing on the 4×4 keypad with `abc`/`ABC`/`123` modes, punctuation cycling (`*`), space, backspace, and 800 ms auto-commit.
- Notification popups with buzzer tones (50 ms in-chat, 200 ms popup) and quick-open with **D**.
- QR pairing flow surfaced on both the console and a browsable `/qr` web page; session persists in `./wa-session`.
- Compact JSON contract (truncated fields) sized for ESP32 memory and bandwidth.
- Server health gate: 30 retries × 2 s, QR wait loop, clear error screens.
- Screen idle timeout (60 s) with "Press any key" wake; cursor blink; horizontal input scrolling.
- Conversation cache with hard caps: 50 chats, 200 messages/chat, 50 queued notifications, 50 messages in firmware view.
- Search endpoint (`/api/search`, min 2 chars, max 10 results) ready for a contact picker.
- Failed sends restore the typed message ("SEND FAILED!").
- Phone-sent messages are mirrored into the terminal via `message_create`.

---

## 13. Advantages

- **Phone-free operation** after the one-time QR link — the chat's core promise.
- **Low-cost, reusable hardware** — off-the-shelf ESP32 DevKit, ILI9341 TFT, membrane keypad, optional buzzer.
- **Heavy lifting offloaded** — the PC bridge runs WhatsApp Web (headless Chromium) and caches chats; the ESP32 only renders and polls.
- **Bandwidth- and memory-conscious API** — truncated compact records and explicit caps keep the ESP32 within budget.
- **Familiar UX** — WhatsApp-like colors (dark green header, teal/gray bubbles), badges, popups.
- **Session persistence** — `LocalAuth` avoids re-scanning QR after restarts.
- **Modular architecture** — bridge and firmware evolve independently; REST endpoints are small and testable with curl.
- **Graceful degradation** — media shown as `[media]`, missing contacts fall back to number/`Unknown`, failed sends are recoverable.

---

## 14. Disadvantages and Limitations

- **The bridge PC must stay running** — stated outright in the setup guide; the terminal dies without it.
- **Polling, not push** — notifications arrive on a 3 s poll (`POLL_INTERVAL_MS`), so "real-time" popups have up to ~3 s latency (and the diagram's "WS" is not implemented — Flag F1).
- **Chromium overhead** — the bridge depends on `whatsapp-web.js` driving a headless browser with six puppeteer flags.
- **Small visible chat list** — `MAX_VISIBLE_CHATS` evaluates to 4 rows (Flag F7); paging is mandatory.
- **Memory caps truncate history** — 200 messages/chat server-side, 50 in the firmware view; media bodies are placeholders `[media]`.
- **Single-account bridge** — one `Client`, one session directory; no multi-account support shown.
- **Configuration placeholders** — `WIFI_SSID`, `WIFI_PASSWORD`, `SERVER_HOST` must be edited before use (Flag F5).
- **Send-payload fragility** — `sendMessage()` concatenates JSON by hand; quotes/backslashes/newlines in typed text are not escaped (Flag F2).
- **Popup overwrites chat context** — `pollNotifications()` assigns `currentChatId` when showing a popup, which can leave a dismissed chat view pointing at a different chat (Flag F3).
- **T9 speed** — multi-tap entry is inherently slower than a touchscreen keyboard.

---

## 15. Precautions

1. **Edit all placeholders before flashing** — `WIFI_SSID`, `WIFI_PASSWORD`, `SERVER_HOST` (your PC's local IP) in `config.h` (Flag F5).
2. **Power the TFT from 3.3 V** (VCC and LED backlight) as specified — never per a 5 V assumption.
3. **Keep SPI pins consistent across three places** — wiring, `config.h` keypad pins, and `platformio.ini` `-DTFT_*` build flags (troubleshooting: "verify pin defines match").
4. **Use a 2.4 GHz WiFi network** — troubleshooting entry for failed connections.
5. **Open firewall port 3000** on the PC so the ESP32 can reach the bridge (`0.0.0.0` bind).
6. **Keep the bridge running and the WhatsApp session active** — "Messages don't send → Check WhatsApp session is active on bridge".
7. **Scan via the `/qr` web page if the console QR fails** — troubleshooting advice.
8. **Verify keypad row/col pins and pull-up resistors** when keys do not respond.
9. **For garbled display** — check `TFT_ROTATION` and SPI frequency (`SPI_FREQUENCY=40000000`).
10. **Preserve `./wa-session`** — deleting it forces a fresh QR pairing (LocalAuth data path).
11. **Watch the memory caps** — do not raise `MAX_MESSAGES`/`MAX_CONVERSATIONS` without budgeting RAM (Map + arrays are static in firmware: `chats[MAX_VISIBLE_CHATS + 5]`, `messages[50]`).
12. **Treat `'[media]'` bodies as non-text** — the terminal cannot render attachments (source behavior).

---

## 16. Enhancements and Advancements

### 16.1 Directly Implied by the Source

- **Implement the "WS" leg of the diagram** — add a WebSocket channel (the architecture already labels HTTP/WS) to replace 3 s polling with push (Flag F1).
- **Use ArduinoJson to build the send payload** — `serializeJson()` instead of string concatenation fixes the escaping hazard (Flag F2).
- **Backlight PWM dimming** — the code comment "Could dim backlight via PWM here" marks the intended next step for the 60 s timeout.
- **Use `drawProgressBar()`** — the function exists in `ui.h` but is never called; wire it into chat/message loading screens.
- **Add a search screen** — `/api/search` is already implemented server-side (min 2 chars, max 10 results) but has no keypad UI.
- **Fix popup chat-context handling** — save/restore `currentChatId` around popups so dismissal cannot retarget sends (Flag F3).

### 16.2 Recommended Extensions (beyond the source — labeled as recommendations)

- Add authentication to the REST API (the bridge currently accepts any LAN client).
- Persist conversations across bridge restarts (currently in-memory only).
- Media thumbnails or emoji normalization for `[media]` placeholders.
- Signal/RSSI and bridge-status indicators in the header bar.

---

## 17. Future Scope and Future-Proofing

- **Push messaging** (WebSocket/MQTT) upgrades the terminal from 3 s polling to true real-time — the diagram already anticipates it.
- **Multi-account and media support** — the `'[media]'` marker and single-`Client` design are natural extension points.
- **Search-driven new conversations** — server endpoint ready; a contact-picker screen completes the flow.
- **UI polish using existing hooks** — progress bar, PWM dimming, and the notification popup framework are already in the codebase.
- **Hardware scaling** — `huge_app.csv` partition leaves app space for feature growth; pins are centralized in `config.h` for board respins (e.g., ESP32-S3 variants).
- **Protocol headroom** — compact JSON truncation limits (30/50/20/200/100) can be tightened or negotiated as firmware buffers evolve.

---

## 18. Cost Analysis

The source chat contains **no pricing or cost figures** (hardware list only: ESP32 DevKit V1, 2.8" ILI9341 TFT, 4×4 membrane keypad, breadboard/jumpers, optional buzzer, plus a PC and WiFi network). No costs are invented here — see Flag F9.

---

## 19. User Questions and Doubts

### 19.1 Asked in the Chat

The chat was requested as **"WhatsApp terminal"** — a single topic request delivered as a complete build guide; it contains no separate Q&A exchanges.

### 19.2 Questions This Guide Answers

**Q1. How does the ESP32 talk to WhatsApp?**
**A.** It does not talk to WhatsApp directly. It talks to a Node.js bridge on your PC over WiFi/HTTP; the bridge uses whatsapp-web.js (headless Chromium) to reach WhatsApp's Web API (§4, §7.1).

**Q2. How do I pair the account?**
**A.** Run `node server.js`, open `http://localhost:3000/qr` (or the console QR), and scan it with WhatsApp → Linked Devices. The session persists in `./wa-session` (§11 Step 1, §7.1).

**Q3. What are the exact wiring connections?**
**A.** Full pin tables in §6: TFT on GPIO 18/23/19/15/2/4 + 3.3 V/GND, keypad rows 13/12/14/27 and columns 26/25/33/32, buzzer on GPIO 5.

**Q4. Which files do I create?**
**A.** Bridge: `package.json`, `server.js`. Firmware: `platformio.ini`, `include/config.h`, `include/t9input.h`, `include/ui.h`, `src/main.cpp` — all verbatim in §8–§9.

**Q5. What endpoints does the firmware use?**
**A.** `/api/status`, `/api/chats`, `/api/messages/:chatId`, `/api/send`, `/api/notifications` (plus `/qr` and `/api/search`) — §7.3.

**Q6. How does T9 typing work?**
**A.** Multi-tap within 800 ms cycles letters; A/`#` toggle abc/ABC/123; `*` cycles punctuation; B backspace; C space; D send — §7.4, §10.3.

**Q7. How do notifications reach the screen?**
**A.** Incoming messages enter a 50-item queue; the ESP32 polls every 3 s, drains it, and either appends to the open chat (buzz 50 ms) or shows a 4 s popup (buzz 200 ms); D opens the chat (§7.2).

**Q8. Why is my TFT blank / display garbled?**
**A.** Troubleshooting: check SPI wiring and pin defines; verify `TFT_ROTATION` and SPI frequency (§11.1).

**Q9. Why won't the ESP32 connect?**
**A.** Check SSID/password and 2.4 GHz network; verify PC IP; firewall must allow port 3000; the firmware retries 30× at 2 s then halts (§11.1, §9.5).

**Q10. How many chats/messages fit?**
**A.** Bridge: 50 conversations, 200 messages each, 10 fetched per chat at startup, 50 notifications queued. Firmware: 4 visible chat rows (derived), 50-message view (§7, Flags F7).

**Q11. Can I send media or emojis?**
**A.** Media arrives as the placeholder `[media]`; the terminal renders text only (§7.2, §15.12).

**Q12. What if a send fails?**
**A.** The bridge returns 500/503; the firmware shows "SEND FAILED!" and restores the typed text (§8.2, §9.5).

---

## 20. Open Items, Placeholders, and Contradictions (flags)

| ID | Type | Item | Detail |
|---|---|---|---|
| F1 | Contradiction | "HTTP/WS" diagram vs HTTP-only code | The architecture labels the ESP32↔bridge link "HTTP/WS" and the closing claims "real-time" popups, but `package.json` has no WebSocket library, the firmware uses `HTTPClient` only, and notifications arrive via 3 s polling. Preserved as given; flagged. |
| F2 | Code hazard | `sendMessage()` hand-built JSON | Payload is concatenated (`"{\"chatId\":\"…\",\"message\":\"…"}`) with no escaping — typed messages containing `"`, `\`, or newlines produce invalid JSON. Observation from the pasted code. |
| F3 | Code hazard | Popup overwrites `currentChatId` | `pollNotifications()` sets `currentChatId = chatId` for popup quick-open; dismissing the popup with a non-D key restores the chat view but leaves `currentChatId` pointing at the notified chat. Observation from the pasted code. |
| F4 | Dead code | Unused locals in `renderMessages()` | `const bool fromMe[50]; const char* senders[50]; const char* bodies[50];` are declared and never used (comment: "can't use VLA with const easily"); the `fmArr/snArr/bdArr` copies are what get passed on. |
| F5 | Placeholders | WiFi/server credentials | `WIFI_SSID "YourWiFiSSID"`, `WIFI_PASSWORD "YourWiFiPassword"`, `SERVER_HOST "192.168.1.100"` must be replaced before deployment. |
| F6 | Unused function | `drawProgressBar()` | Defined in `ui.h` but never called in the provided `main.cpp`. |
| F7 | Derived value | `MAX_VISIBLE_CHATS = 4` | From the given constants: (240 − 26 − 28) / 40 = 4 visible chat rows (integer division). Arithmetic derived from source values, not an invented feature. |
| F8 | Note | Buzzer marked "optional" | Listed as optional in components, yet `config.h` and `setup()` unconditionally configure `BUZZER_PIN` and `tone()` it — harmless if unconnected. |
| F9 | Scope note | No cost data | The chat contains no prices/BOM costing; §18 records this rather than inventing figures. |
| F10 | Paste artifact | Title-only request | The user message is just "WhatsApp terminal"; no explicit question list exists in the chat (handled in §19). |

---

## 21. Refinement Summary

### 21.1 Structural changes made

- Reordered the chat's five parts into a publication-grade report: Abstract → Aim/Objectives → Must/Must-Not → Architecture → Apparatus → Pin Configuration/Wiring → Theory → Bridge Code → Firmware Code → Keypad Reference → Deployment → Features → Advantages → Disadvantages → Precautions → Enhancements → Future Scope → Cost note → Q&A → Flags → this summary.
- Converted the box-drawn **keypad control map** (Part 4) into four structured tables; the architecture and physical-layout diagrams were kept as code blocks because their layout is the content.
- Split "Theory" into linkage, message lifecycle, REST surface, T9 input, and UI rendering subsections; added an explicit API contract table (§7.3) compiled from the endpoint code.
- Added labeled sections the source implied but did not name: **Requirements (Must/Must Not)**, **Precautions**, **Enhancements** (split into source-implied vs. labeled recommendations), **Future-Proofing**, **Q&A**, **Flags**, and this summary.
- Kept **all seven source files verbatim** (package.json, server.js, platformio.ini, config.h, t9input.h, ui.h, main.cpp) — no code was paraphrased or dropped.

### 21.2 Redundancies consolidated

- Wiring appears in three places in the source (diagram, `config.h`, `platformio.ini` flags) — §6.1 keeps the original diagram and §6.2 adds a single cross-reference table tying pins to both define locations.
- The boot sequence, QR flow, and status endpoints were described in both prose and code — the narrative lives in §7.1/§11 Step 3, with endpoints tabulated once in §7.3.
- Key functions (send, notifications, T9) are explained in theory sections and left unexplained in the code listings to avoid double narration; the code itself is reproduced once, complete.
- Troubleshooting items and precautions share underlying causes (pins, WiFi, session) — kept separate by role (§11.1 = symptom→fix; §15 = do-this-to-avoid) with cross-references instead of duplication.

### 21.3 Ambiguities, contradictions, and incomplete placeholders found in the source

- **F1** — "HTTP/WS" architecture label and "real-time" claim versus HTTP-only, 3 s polling implementation.
- **F2** — unescaped JSON string concatenation in `sendMessage()`.
- **F3** — notification popup overwrites `currentChatId`, risking wrong-chat sends after dismissal.
- **F4** — dead `const` arrays in `renderMessages()`.
- **F5** — WiFi/server placeholder credentials.
- **F6** — `drawProgressBar()` defined but unused.
- **F7** — `MAX_VISIBLE_CHATS` evaluates to 4 (derived from source constants).
- **F8** — "optional" buzzer is unconditionally initialized in code.
- **F9** — no cost data in source.
- **F10** — title-only user request with no explicit Q&A.

*End of report.*

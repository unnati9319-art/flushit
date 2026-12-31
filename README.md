# Flushit

**External Retrofit Smart Urinal Flush & On-Device AI Water Intelligence**

**Live Interactive HD & 3D Showcase:** [https://phantom-ghost-11101.github.io/flushit/](https://phantom-ghost-11101.github.io/flushit/)

Flushit converts legacy manual or blind timed commercial urinals into smart, water-saving fixtures in under 10 minutes—mounting **externally** onto existing plumbing/valves with zero wall tearing or concealed internal flush replacement.

![Flushit external retrofit concept render](./assets/cover_hero_urinal.jpg)

## Presentation Deck

- **PowerPoint Deck:** [`presentation/Flushit_iQOO_Builders_Cup_Deck.pptx`](presentation/Flushit_iQOO_Builders_Cup_Deck.pptx)
- **PDF Export:** [`presentation/Flushit_iQOO_Builders_Cup_Deck.pdf`](presentation/Flushit_iQOO_Builders_Cup_Deck.pdf)

## Interactive Showcase & 3D Viewers

- **[`index.html`](./index.html)** — Product showcase website (HD renders, interactive exploded hotspots, flush-cycle simulator, zoomable wiring blueprint, and shareable gallery)
- **[`viewer-exterior.html`](./viewer-exterior.html)** — Interactive Three.js 3D exterior product & pipe-mount viewer
- **[`viewer-interior.html`](./viewer-interior.html)** — Interactive Three.js 3D internal wiring & circuit map
- **[`assets/circuit-2d.png`](./assets/circuit-2d.png)** — Full-HD (2200 × 1560) 5-card wiring blueprint
- **[`assets/`](./assets/)** — HD concept renders and gravity-fed bench test rig layout

## System Architecture

### 1. Edge Hardware Unit (Clamped Outside Existing Valve)
- **Presence & Dwell Sensing:** ToF laser sensor (`VL53L0X`) / mmWave radar detects arrival, filters quick hallway walk-bys (`<3s` dwell), and triggers one flush after user departure.
- **ESP32 Edge Core:** Runs the finite state machine autonomously 24/7, stores offline flush records in an onboard flash ring buffer, and communicates over **BLE 5.0** (plus optional Wi-Fi).
- **Actuation & Fault Sensing:** High-torque servo/geared motor + external universal clamp actuates the existing lever/push/rotary valve while `INA219` current sensing and an endstop switch monitor close time (`+20%` slowdown flags scale/jam buildup).
- **Fail-Safe & Override:** Spring return ensures the valve closes on power loss, and the external linkage keeps manual override accessible.

### 2. Mobile Brain (Android / iQOO 16)
- **CameraX + On-Device Vision (NPU):** Classifies the existing valve type (`push`, `lever`, `rotary`) and clamp alignment tilt, then pushes calibrated stroke angles and `T_open` over BLE.
- **Walk-By BLE Sync (Offline-First):** Automatically pulls stored flush logs from nearby units in `<2s` with zero washroom Wi-Fi required.
- **Acoustic Leak Check (Phone Mic + DSP/ML):** Captures 5s audio near the fixture and checks `2–6 kHz` hiss signatures to catch silent seal leaks.
- **Deterministic Water Engine + On-Device LLM Copilot:** Computes verified savings in SQLite (`ΔV = N × (V_classic − Q × T_open)` plus avoided empty-room timer flushes) and uses a local LLM for plain-language facility briefs and voice Q&A.

## Hardware Architecture (v0.1 Prototype)

| Subsystem | Component | Interface / Pins | Notes |
| :--- | :--- | :--- | :--- |
| Controller | ESP32 Type-C (30-pin) | 3.3V logic · USB-C | 11 of 30 pins used |
| Presence Sensor | VL53L1X ToF | I2C (`0x29`) · `D21/D22` | Up to 4 m · 2 s dwell filter |
| Display | 0.96" OLED (SSD1306) | I2C (`0x3C`) · `D21/D22` | Shared 4-wire I2C bus |
| Valve Driver | TI DRV8837 H-bridge | `D25` IN1 · `D26` IN2 · `D27` nSLEEP | 1.8–11V · 3A peak · `< 1 µA` sleep |
| Solenoid Valve | ½" 6V bistable latching | DRV8837 `OUT1 / OUT2` | 45 ms `+6V` open / `−6V` close |
| Flow Sensor | ZJ-S201 ½" inline Hall | `D34` via `10 kΩ / 10 kΩ` divider | Steps signal safely to ~3V |
| Power | 4× AA pack (`6.0–6.4V`) | `VIN` & `VM` + `4700 µF 25V` cap | Unplug `VIN` before connecting USB-C |
| Controls | Push button & 5 mm LED | `D33` button · `D18` + `220 Ω` LED | Manual override & state mirror |

![Two-module exploded architecture](./assets/two_module_exploded.jpg)

## Repository Contents

- `index.html`, `styles.css`, `app.js` — Responsive HD product showcase website
- `viewer-exterior.html`, `viewer-interior.html` — Interactive Three.js 3D viewers
- `assets/` — Product renders, wiring blueprint, and bench test rig layout
- `vendor/` — Bundled Three.js dependencies (`three.min.js`, `OrbitControls.js`, `GLTFExporter.js`)
- `presentation/Flushit_iQOO_Builders_Cup_Deck.pptx` — 10-slide PowerPoint deck
- `presentation/Flushit_iQOO_Builders_Cup_Deck.pdf` — PDF export of the deck
- `presentation/generate_diagrams.py` — High-DPI technical architecture, mechanism, mobile flow, and ROI chart generator
- `presentation/build_deck.py` — Reproducible `python-pptx` deck builder
- `presentation/assets/` — Product renders and generated diagrams

## Run Locally

No build step required:

```bash
python3 -m http.server 8000
# open http://127.0.0.1:8000/
```

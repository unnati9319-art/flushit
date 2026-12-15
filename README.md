# Flushit

**External Retrofit Smart Urinal Flush & On-Device AI Water Intelligence**

Flushit converts legacy manual or blind timed commercial urinals into smart, water-saving fixtures in under 10 minutes—mounting **externally** onto existing valves with zero wall tearing or internal plumbing replacement.

## Presentation Deck

- **PowerPoint Deck:** [`presentation/Flushit_iQOO_Builders_Cup_Deck.pptx`](presentation/Flushit_iQOO_Builders_Cup_Deck.pptx)
- **PDF Export:** [`presentation/Flushit_iQOO_Builders_Cup_Deck.pdf`](presentation/Flushit_iQOO_Builders_Cup_Deck.pdf)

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

## Repository Contents

- `presentation/Flushit_iQOO_Builders_Cup_Deck.pptx` — 10-slide PowerPoint deck
- `presentation/Flushit_iQOO_Builders_Cup_Deck.pdf` — PDF export of the deck
- `presentation/generate_diagrams.py` — High-DPI technical architecture, mechanism, mobile flow, and ROI chart generator
- `presentation/build_deck.py` — Reproducible `python-pptx` deck builder
- `presentation/assets/` — Product renders and generated diagrams

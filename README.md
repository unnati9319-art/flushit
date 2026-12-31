# Flushit

**Live Interactive HD & 3D Showcase:** [https://phantom-ghost-11101.github.io/flushit/](https://phantom-ghost-11101.github.io/flushit/)

An external retrofit automatic urinal flush system that mounts inline on existing plumbing—combining laser Time-of-Flight presence sensing, walk-by filtering, and a 6V bistable latching solenoid valve without breaking walls or replacing concealed flush assemblies.

![Flushit external retrofit concept render](./assets/cover_hero_urinal.jpg)

## What's Inside This Repo

- **[`index.html`](./index.html)** — Product showcase website (HD renders, interactive exploded hotspots, flush-cycle simulator, zoomable wiring blueprint, and shareable gallery)
- **[`viewer-exterior.html`](./viewer-exterior.html)** — Interactive Three.js 3D exterior product & pipe-mount viewer
- **[`viewer-interior.html`](./viewer-interior.html)** — Interactive Three.js 3D internal wiring & circuit map
- **[`assets/circuit-2d.png`](./assets/circuit-2d.png)** — Full-HD (2200 × 1560) 5-card wiring blueprint
- **[`assets/`](./assets/)** — HD concept renders and gravity-fed bench test rig layout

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

## Run Locally

No build step required:

```bash
python3 -m http.server 8000
# open http://127.0.0.1:8000/
```

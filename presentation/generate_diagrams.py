import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
import matplotlib.font_manager as fm

OUT_DIR = "/home/unnati/Work/flushit/presentation/assets"
os.makedirs(OUT_DIR, exist_ok=True)

for fpath in [
    "/usr/share/fonts/noto/NotoSans-Regular.ttf",
    "/usr/share/fonts/noto/NotoSans-Bold.ttf",
    "/usr/share/fonts/noto/NotoSans-BoldItalic.ttf",
    "/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Regular.ttf",
    "/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Bold.ttf",
]:
    if os.path.exists(fpath):
        fm.fontManager.addfont(fpath)

plt.rcParams["font.family"] = "Noto Sans"
plt.rcParams["axes.unicode_minus"] = False

BG_DARK = "#07111F"
BG_PANEL = "#0D1C30"
CYAN = "#22D3EE"
BLUE = "#38BDF8"
EMERALD = "#10B981"
AMBER = "#F59E0B"
CORAL = "#FB7185"
TEXT_LIGHT = "#F1F5F9"
TEXT_MUTED = "#94A3B8"


def round_rect(ax, x, y, w, h, r=0.02, fc=BG_PANEL, ec="none", lw=1.2, alpha=1.0, zorder=2):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, alpha=alpha, zorder=zorder
    )
    ax.add_patch(patch)
    return patch


def arrow(ax, x1, y1, x2, y2, color=CYAN, lw=2.2, rad=0.0, style="-|>", ls="-", zorder=5):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle=style,
        mutation_scale=15,
        linewidth=lw,
        linestyle=ls,
        color=color,
        zorder=zorder,
    )
    ax.add_patch(arr)
    return arr


def make_architecture_diagram():
    fig = plt.figure(figsize=(12.5, 5.65), dpi=300, facecolor=BG_DARK)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=BG_DARK)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 56.5)
    ax.axis("off")

    round_rect(ax, 1.2, 2.0, 38.0, 52.0, r=1.4, fc="#0B1829", ec="#1D3B5E", lw=1.4)
    ax.text(2.8, 50.8, "EDGE HARDWARE · EXTERNAL FLUSH UNIT", color=CYAN, fontsize=10.3, fontweight="bold")
    ax.text(2.8, 48.2, "Clamps outside existing urinal valve (zero plumbing cut)", color=TEXT_MUTED, fontsize=8.3)
    ax.plot([2.8, 37.5], [46.6, 46.6], color="#1D3B5E", lw=1.0)

    hw_layers = [
        (37.5, CYAN, "1. Presence & Safety Sensing",
         "ToF Laser (VL53L0X) / mmWave Radar",
         "Detects arrival + dwell (>3s) + exit; ignores walk-bys"),
        (27.0, BLUE, "2. ESP32 Edge Controller & Log Core",
         "FSM Logic · Flash Ring Buffer · BLE 5.0 / Wi-Fi",
         "Controls flush timing offline; logs every flush locally"),
        (16.5, AMBER, "3. Actuation Driver & Fault Sense",
         "Motor Driver · INA219 Current Sense · Endstop",
         "Monitors close time & stall current to catch jams"),
        (4.5, EMERALD, "4. Mechanical Clamp & Existing Valve",
         "High-Torque Servo + Universal Clamp > Pipeline",
         "Spring return closes on power loss; manual override OK"),
    ]
    for y, col, title, sub, desc in hw_layers:
        round_rect(ax, 2.7, y, 30.8, 7.6, r=0.8, fc="#102238", ec="none")
        ax.add_patch(Rectangle((2.7, y), 0.55, 7.6, facecolor=col, edgecolor="none", zorder=3))
        ax.text(4.1, y + 5.3, title, color=TEXT_LIGHT, fontsize=9.5, fontweight="bold", zorder=4)
        ax.text(4.1, y + 3.2, sub, color=col, fontsize=7.9, fontfamily="JetBrainsMono NF", zorder=4)
        ax.text(4.1, y + 1.1, desc, color=TEXT_MUTED, fontsize=7.6, zorder=4)

    arrow(ax, 18.0, 37.5, 18.0, 34.8, color=CYAN, lw=1.8)
    arrow(ax, 18.0, 27.0, 18.0, 24.3, color=BLUE, lw=1.8)
    arrow(ax, 18.0, 16.5, 18.0, 12.3, color=AMBER, lw=1.8)
    arrow(ax, 33.7, 20.3, 33.7, 30.8, color=CORAL, lw=1.6, rad=-0.28, style="-|>")
    ax.text(36.4, 25.5, "Current\n&\nEndstop", color=CORAL, fontsize=6.9, fontweight="bold", va="center", ha="center")

    ax.text(49.7, 50.8, "COMMUNICATION BUS", color=TEXT_LIGHT, fontsize=9.8, fontweight="bold", ha="center")
    ax.text(49.7, 48.2, "Offline-first BLE + Optional Wi-Fi", color=TEXT_MUTED, fontsize=8.1, ha="center")

    channels = [
        (39.0, CYAN, "BLE WRITE · CALIBRATION",
         "open_angle · T_open · Q_flow\nSent once after Camera AI setup", "->"),
        (29.0, EMERALD, "BLE NOTIFY · LIVE_STATE",
         "IDLE > PRESENT > FLUSH > CLOSED\nLive valve state & motor current", "<-"),
        (19.0, BLUE, "BLE SYNC · LOG_BATCH",
         "Bulk offline flush records (<2s)\nWalk-by sync, zero Wi-Fi needed", "<-"),
        (9.0, "#A78BFA", "OPTIONAL WI-FI UPLINK",
         "Facility cloud sync (when available)\nMulti-floor remote alerts", "<->"),
    ]
    for y, col, label, detail, direction in channels:
        if direction == "->":
            arrow(ax, 59.2, y + 1.5, 39.8, y + 1.5, color=col, lw=2.3)
        elif direction == "<-":
            arrow(ax, 39.8, y + 1.5, 59.2, y + 1.5, color=col, lw=2.3)
        else:
            arrow(ax, 39.8, y + 1.5, 59.2, y + 1.5, color=col, lw=1.8, style="<->", ls="--")
        ax.text(49.5, y + 3.0, label, color=col, fontsize=7.9, fontweight="bold", ha="center", fontfamily="JetBrainsMono NF")
        ax.text(49.5, y - 0.5, detail, color=TEXT_MUTED, fontsize=7.3, ha="center", va="top")

    round_rect(ax, 59.8, 2.0, 39.0, 52.0, r=1.4, fc="#0B1E33", ec="#1D4D6E", lw=1.4)
    ax.text(61.4, 50.8, "MOBILE BRAIN · ANDROID / iQOO 16", color=EMERALD, fontsize=10.3, fontweight="bold")
    ax.text(61.4, 48.2, "Camera AI calibration · Acoustic diagnostics · Water ROI", color=TEXT_MUTED, fontsize=8.3)
    ax.plot([61.4, 97.2], [46.6, 46.6], color="#1D4D6E", lw=1.0)

    app_layers = [
        (37.5, CYAN, "1. CameraX + On-Device Vision (NPU)",
         "TFLite / LiteRT Valve & Bracket Detector",
         "Identifies push/lever/rotary valve + tilt > motor angles"),
        (27.0, CORAL, "2. Phone Mic + Acoustic Leak Classifier",
         "AudioRecord + 2–6 kHz FFT Spectral Check",
         "Detects silent seal hiss/trickles motor sensors miss"),
        (16.5, EMERALD, "3. Local SQLite + Deterministic Water Engine",
         "Saved = Sum(V_classic - Q x T_open) + INR ROI",
         "Computes exact liters saved offline; zero LLM math"),
        (4.5, "#A78BFA", "4. On-Device LLM Copilot (Gemma / MediaPipe)",
         "Natural-Language Facility Brief & Voice Q&A",
         "Turns verified JSON logs into plain alerts & voice help"),
    ]
    for y, col, title, sub, desc in app_layers:
        round_rect(ax, 61.3, y, 31.6, 7.6, r=0.8, fc="#102840", ec="none")
        ax.add_patch(Rectangle((61.3, y), 0.55, 7.6, facecolor=col, edgecolor="none", zorder=3))
        ax.text(62.7, y + 5.3, title, color=TEXT_LIGHT, fontsize=9.5, fontweight="bold", zorder=4)
        ax.text(62.7, y + 3.2, sub, color=col, fontsize=7.9, fontfamily="JetBrainsMono NF", zorder=4)
        ax.text(62.7, y + 1.1, desc, color=TEXT_MUTED, fontsize=7.6, zorder=4)

    arrow(ax, 77.1, 27.0, 77.1, 24.3, color=CORAL, lw=1.8)
    arrow(ax, 77.1, 16.5, 77.1, 12.3, color=EMERALD, lw=1.8)
    arrow(ax, 93.2, 41.3, 93.2, 20.3, color=CYAN, lw=1.6, rad=0.22)
    ax.text(96.0, 30.8, "Q &\nBaseline", color=CYAN, fontsize=7.0, fontweight="bold", ha="center", va="center")

    fig.savefig(os.path.join(OUT_DIR, "diag_architecture.png"), dpi=300, facecolor=BG_DARK)
    plt.close(fig)


def make_mechanism_diagram():
    fig = plt.figure(figsize=(12.5, 5.55), dpi=300, facecolor="#F8FAFC")
    ax_left = fig.add_axes([0.015, 0.03, 0.465, 0.94], facecolor="#0B1829")
    ax_left.set_xlim(0, 100)
    ax_left.set_ylim(0, 100)
    ax_left.axis("off")

    round_rect(ax_left, 0, 0, 100, 100, r=2.5, fc="#0B1829", ec="none", zorder=1)
    ax_left.text(5, 93, "EXTERNAL RETROFIT MECHANISM", color=CYAN, fontsize=11, fontweight="bold")
    ax_left.text(5, 88.5, "How Flushit actuates legacy valves without replacing plumbing", color=TEXT_MUTED, fontsize=8.4)

    ax_left.add_patch(Rectangle((6, 28), 6, 52, facecolor="#1E293B", edgecolor="#475569", lw=1.2, zorder=2))
    ax_left.text(9, 54, "WALL\n(Untouched)", color="#94A3B8", fontsize=7.5, rotation=90, ha="center", va="center", zorder=3)

    ax_left.add_patch(Rectangle((12, 62), 34, 7.5, facecolor="#94A3B8", edgecolor="#CBD5E1", lw=1.4, zorder=3))
    ax_left.add_patch(Rectangle((40, 26), 7.5, 43.5, facecolor="#94A3B8", edgecolor="#CBD5E1", lw=1.4, zorder=3))
    arrow(ax_left, 15, 65.7, 38, 65.7, color="#38BDF8", lw=2.2, zorder=4)
    arrow(ax_left, 43.7, 61, 43.7, 30, color="#38BDF8", lw=2.2, zorder=4)
    ax_left.text(43.7, 23.0, "To Urinal Bowl", color="#38BDF8", fontsize=8.5, fontweight="bold", ha="center")

    round_rect(ax_left, 36.5, 58.5, 14.5, 14.5, r=1.5, fc="#CBD5E1", ec="#F8FAFC", lw=1.6, zorder=5)
    ax_left.text(43.7, 65.7, "Existing\nValve", color="#0F172A", fontsize=8, fontweight="bold", ha="center", va="center", zorder=6)
    ax_left.add_patch(Rectangle((51, 64.3), 15, 2.8, facecolor="#E2E8F0", edgecolor="#FFFFFF", lw=1, zorder=5))
    ax_left.add_patch(Circle((66, 65.7), 2.1, facecolor="#F8FAFC", edgecolor="#64748B", lw=1.2, zorder=6))

    round_rect(ax_left, 23, 59.5, 10, 12.5, r=1.2, fc=CYAN, ec="#ECFEFF", lw=1.5, alpha=0.92, zorder=6)
    ax_left.text(28, 65.7, "Clamp\nCollar", color="#07111F", fontsize=7.5, fontweight="bold", ha="center", va="center", zorder=7)

    round_rect(ax_left, 52, 34.5, 42, 23.0, r=2.0, fc="#132A46", ec=CYAN, lw=1.8, zorder=4)
    ax_left.text(78.5, 54.0, "FLUSHIT POD", color=TEXT_LIGHT, fontsize=8.8, fontweight="bold", ha="center", zorder=5)
    round_rect(ax_left, 54.0, 44.5, 16.0, 7.0, r=1.0, fc="#1E3A5F", ec=AMBER, lw=1.2, zorder=5)
    ax_left.text(62.0, 48.0, "Servo / Gear\nMotor", color=AMBER, fontsize=7.0, fontweight="bold", ha="center", va="center", zorder=6)
    round_rect(ax_left, 73.0, 44.5, 18.5, 7.0, r=1.0, fc="#1E3A5F", ec=EMERALD, lw=1.2, zorder=5)
    ax_left.text(82.2, 48.0, "ESP32 +\nCurrent Sense", color=EMERALD, fontsize=7.0, fontweight="bold", ha="center", va="center", zorder=6)
    round_rect(ax_left, 54.0, 36.8, 37.5, 5.4, r=0.8, fc="#091524", ec=BLUE, lw=1.0, zorder=5)
    ax_left.text(72.7, 39.5, "ToF Sensor Window | Manual Override", color=BLUE, fontsize=6.5, fontweight="bold", ha="center", va="center", zorder=6)

    ax_left.plot([62.0, 65.5], [51.5, 64.3], color=AMBER, lw=4.0, solid_capstyle="round", zorder=7)
    ax_left.add_patch(Circle((62.0, 51.5), 1.5, facecolor=AMBER, edgecolor="#FEF3C7", lw=1.0, zorder=8))
    arrow(ax_left, 68.5, 68.5, 68.5, 61.5, color=AMBER, lw=1.8, rad=-0.3, zorder=8)
    ax_left.text(73.5, 70.0, "Cam pushes lever\n(or rotates shaft)", color=AMBER, fontsize=7.8, fontweight="bold", zorder=8)

    ax_left.text(28, 76.8, "1. Zero Wall Teardown\nClips onto existing pipe neck", color=CYAN, fontsize=8.0, fontweight="bold", ha="center")
    arrow(ax_left, 28, 74.0, 28, 72.2, color=CYAN, lw=1.4)

    fund_items = [
        (5, 6.0, CYAN, "Fail-Safe Closed", "Spring return + current cutoff closes valve if power fails or arm jams."),
        (5, 14.0, EMERALD, "Manual Override", "External cam leaves handle accessible so users can still press manually."),
    ]
    for fx, fy, col, ft, fd in fund_items:
        ax_left.add_patch(Circle((fx + 1.5, fy + 2.2), 1.3, facecolor=col, zorder=5))
        ax_left.text(fx + 4.2, fy + 2.4, f"{ft}: ", color=col, fontsize=8.2, fontweight="bold", va="center")
        ax_left.text(fx + 26.5, fy + 2.4, fd, color=TEXT_LIGHT, fontsize=7.6, va="center")

    ax_right = fig.add_axes([0.505, 0.03, 0.48, 0.94], facecolor="#FFFFFF")
    ax_right.set_xlim(0, 16)
    ax_right.set_ylim(-0.45, 4.4)
    ax_right.axis("off")

    ax_right.text(0.2, 4.18, "SENSING LOGIC & FLUSH OPEN TIME (T_open)", color="#0F172A", fontsize=11, fontweight="bold")
    ax_right.text(0.2, 3.92, "Why ToF distance + dwell filtering eliminates false walk-by flushes", color="#475569", fontsize=8.4)

    t = np.linspace(0, 15.5, 500)
    presence = np.zeros_like(t)
    presence[(t >= 1.0) & (t <= 1.8)] = 1.0
    presence[(t >= 3.8) & (t <= 8.8)] = 1.0

    ax_right.axvspan(0.8, 2.0, ymin=0.19, ymax=0.77, color="#FEE2E2", alpha=0.55)
    ax_right.axvspan(3.8, 8.8, ymin=0.19, ymax=0.77, color="#E0F2FE", alpha=0.7)
    ax_right.axvspan(8.8, 10.6, ymin=0.19, ymax=0.77, color="#FEF3C7", alpha=0.75)
    ax_right.axvspan(10.6, 13.4, ymin=0.19, ymax=0.77, color="#D1FAE5", alpha=0.8)

    ax_right.text(0.2, 3.55, "ToF Presence Signal", color="#0369A1", fontsize=8.8, fontweight="bold")
    ax_right.plot(t, 2.48 + 0.68 * presence, color="#0284C7", lw=2.3)
    ax_right.text(1.4, 3.22, "Walk-by (0.8s)\nIGNORED", color="#DC2626", fontsize=7.3, fontweight="bold", ha="center", va="bottom")
    ax_right.text(6.3, 3.22, "Valid Dwell (>3s)\nARMED", color="#0369A1", fontsize=8.0, fontweight="bold", ha="center", va="bottom")

    valve = np.zeros_like(t)
    m1 = (t >= 10.6) & (t < 11.0)
    valve[m1] = (t[m1] - 10.6) / 0.4
    m2 = (t >= 11.0) & (t <= 12.9)
    valve[m2] = 1.0
    m3 = (t > 12.9) & (t <= 13.3)
    valve[m3] = 1.0 - (t[m3] - 12.9) / 0.4

    ax_right.fill_between(t, 0.98, 0.98 + 0.88 * valve, color=EMERALD, alpha=0.25)
    ax_right.plot(t, 0.98 + 0.88 * valve, color="#059669", lw=2.5)
    ax_right.text(0.2, 2.02, "Valve Opening & Water Flow", color="#047857", fontsize=8.8, fontweight="bold")

    ax_right.annotate("", xy=(10.6, 1.98), xytext=(13.3, 1.98),
                      arrowprops=dict(arrowstyle="<->", color="#0F172A", lw=1.6))
    ax_right.text(11.95, 2.08, "T_open (e.g. 2.3s)", color="#0F172A", fontsize=8.3, fontweight="bold", ha="center")
    ax_right.text(9.7, 1.42, "2s Clear\nDelay", color="#B45309", fontsize=7.7, fontweight="bold", ha="center")
    ax_right.text(11.95, 1.34, "V = Q x T_open\n(e.g. 1.4 L)", color="#065F46", fontsize=7.8, fontweight="bold", ha="center")
    ax_right.text(14.5, 1.38, "Cooldown\n& Flash Log", color="#475569", fontsize=7.6, fontweight="bold", ha="center")

    ax_right.plot([0.2, 15.5], [0.72, 0.72], color="#94A3B8", lw=1.2)
    for sec in [0, 2, 4, 6, 8, 10, 12, 14]:
        ax_right.plot([sec + 0.2, sec + 0.2], [0.67, 0.77], color="#64748B", lw=1.0)
        ax_right.text(sec + 0.2, 0.50, f"{sec}s", color="#475569", fontsize=7.5, ha="center")

    round_rect(ax_right, 0.15, -0.35, 15.6, 0.72, r=0.15, fc="#EFF6FF", ec="#BFDBFE", lw=1.0)
    ax_right.text(0.45, 0.01,
                  "Why ToF > IR/PIR: Measures exact centimeter zone (30–90 cm) directly in front\nof the urinal; unaffected by warm air, restroom steam, or hallway foot traffic.",
                  color="#1E3A8A", fontsize=7.9, fontweight="bold", va="center")

    fig.savefig(os.path.join(OUT_DIR, "diag_mechanism_fundamentals.png"), dpi=300, facecolor="#F8FAFC")
    plt.close(fig)


def make_mobile_flow_diagram():
    fig = plt.figure(figsize=(12.5, 5.55), dpi=300, facecolor="#F8FAFC")
    ax = fig.add_axes([0, 0, 1, 1], facecolor="#F8FAFC")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 55.5)
    ax.axis("off")

    phones = [
        (3.5, "01 · Camera Valve Scan", CYAN, "Point iQOO 16 at urinal valve"),
        (27.8, "02 · BLE Calibrate & Test", BLUE, "Set Before/After & T_open"),
        (52.1, "03 · Walk-By BLE Sync", EMERALD, "Zero Wi-Fi offline log pull"),
        (76.4, "04 · Leak AI & Copilot", "#8B5CF6", "Acoustic check + local LLM"),
    ]

    for idx, (px, step_title, accent, subtitle) in enumerate(phones):
        pw, ph = 20.0, 42.5
        py = 5.0
        ax.text(px + pw / 2, 52.3, step_title, color="#0F172A", fontsize=10.0, fontweight="bold", ha="center")
        ax.text(px + pw / 2, 49.5, subtitle, color="#475569", fontsize=8.0, ha="center")

        round_rect(ax, px, py, pw, ph, r=2.0, fc="#09111E", ec="#334155", lw=1.8, zorder=2)
        round_rect(ax, px + 0.85, py + 1.0, pw - 1.7, ph - 2.0, r=1.4, fc="#0F1D32", ec="none", zorder=3)
        ax.add_patch(Circle((px + pw / 2, py + ph - 2.1), 0.42, facecolor="#1E293B", zorder=5))
        ax.text(px + 2.0, py + ph - 2.5, "9:41", color=TEXT_LIGHT, fontsize=6.8, fontweight="bold", zorder=5)
        ax.text(px + pw - 3.2, py + ph - 2.5, "BLE", color=EMERALD, fontsize=6.6, ha="right", fontweight="bold", zorder=5)
        ax.add_patch(Circle((px + pw - 2.3, py + ph - 2.2), 0.35, facecolor=EMERALD, zorder=5))

        if idx == 0:
            round_rect(ax, px + 1.8, py + 14.5, pw - 3.6, 22.0, r=1.0, fc="#091524", ec="#1E3A5F", lw=1.0, zorder=4)
            ax.add_patch(Rectangle((px + 8.5, py + 19.0), 3.0, 12.0, facecolor="#475569", zorder=5))
            ax.add_patch(Rectangle((px + 11.0, py + 24.5), 5.0, 1.5, facecolor="#94A3B8", zorder=5))
            round_rect(ax, px + 5.0, py + 18.0, 11.5, 13.5, r=0.6, fc="none", ec=CYAN, lw=1.8, zorder=6)
            ax.text(px + 10.7, py + 32.7, "Lever Valve · 97%", color=CYAN, fontsize=7.0, fontweight="bold", ha="center", zorder=6)
            ax.text(px + 10.7, py + 16.0, "Tilt: 1.2° · Bracket OK", color=EMERALD, fontsize=7.0, fontweight="bold", ha="center", zorder=6)
            ax.text(px + 2.2, py + 11.2, "Recommended Profile:", color=TEXT_MUTED, fontsize=7.0, zorder=5)
            ax.text(px + 2.2, py + 8.8, "Stroke 28° · T_open 2.2s", color=TEXT_LIGHT, fontsize=7.8, fontweight="bold", zorder=5)
            round_rect(ax, px + 2.2, py + 2.8, pw - 4.4, 4.2, r=0.8, fc=CYAN, ec="none", zorder=5)
            ax.text(px + pw / 2, py + 4.9, "Push Calibration >", color="#07111F", fontsize=7.8, fontweight="bold", ha="center", va="center", zorder=6)

        elif idx == 1:
            ax.text(px + 2.2, py + 36.2, "Unit: Block B · U-01", color=BLUE, fontsize=7.8, fontweight="bold", zorder=5)
            round_rect(ax, px + 2.0, py + 26.5, pw - 4.0, 8.2, r=0.8, fc="#162944", ec="#28476E", lw=1.0, zorder=4)
            ax.text(px + 3.0, py + 32.2, "BEFORE (Classic)", color=TEXT_MUTED, fontsize=6.7, zorder=5)
            ax.text(px + 3.0, py + 28.4, "3.20 L / flush", color=CORAL, fontsize=10.2, fontweight="bold", zorder=5)

            round_rect(ax, px + 2.0, py + 16.8, pw - 4.0, 8.2, r=0.8, fc="#162944", ec=EMERALD, lw=1.1, zorder=4)
            ax.text(px + 3.0, py + 22.5, "AFTER (Flushit T_open)", color=TEXT_MUTED, fontsize=6.7, zorder=5)
            ax.text(px + 3.0, py + 18.7, "1.40 L / flush (2.2s)", color=EMERALD, fontsize=9.8, fontweight="bold", zorder=5)

            ax.text(px + pw / 2, py + 12.6, "Saving 1.80 L per use (56%)", color=CYAN, fontsize=8.0, fontweight="bold", ha="center", zorder=5)
            ax.plot([px + 2.6, px + pw - 2.6], [py + 9.2, py + 9.2], color="#334155", lw=3.0, zorder=5)
            ax.plot([px + 2.6, px + 11.5], [py + 9.2, py + 9.2], color=BLUE, lw=3.0, zorder=6)
            ax.add_patch(Circle((px + 11.5, py + 9.2), 1.0, facecolor=TEXT_LIGHT, zorder=7))
            round_rect(ax, px + 2.2, py + 2.8, pw - 4.4, 4.2, r=0.8, fc=BLUE, ec="none", zorder=5)
            ax.text(px + pw / 2, py + 4.9, "Run 1 Test Flush", color="#07111F", fontsize=7.8, fontweight="bold", ha="center", va="center", zorder=6)

        elif idx == 2:
            ax.text(px + 2.2, py + 36.2, "Restroom Block B", color=TEXT_LIGHT, fontsize=8.2, fontweight="bold", zorder=5)
            round_rect(ax, px + 2.0, py + 25.5, pw - 4.0, 9.2, r=0.9, fc="#0B332C", ec=EMERALD, lw=1.2, zorder=4)
            ax.text(px + 3.0, py + 32.0, "WATER SAVED (THIS WEEK)", color="#A7F3D0", fontsize=6.6, zorder=5)
            ax.text(px + 3.0, py + 27.6, "741.6 L", color=EMERALD, fontsize=13.5, fontweight="bold", zorder=5)
            ax.text(px + pw - 3.0, py + 28.0, "412 uses", color=TEXT_LIGHT, fontsize=7.4, ha="right", zorder=5)

            units = [
                ("U-01", "OK · 1.4L", EMERALD, 20.5),
                ("U-02", "OK · 1.4L", EMERALD, 15.2),
                ("U-03", "Slow close +22%", AMBER, 9.9),
            ]
            for uname, ustat, ucol, uy in units:
                round_rect(ax, px + 2.0, py + uy, pw - 4.0, 4.3, r=0.6, fc="#152842", ec="none", zorder=4)
                ax.text(px + 3.0, py + uy + 2.1, uname, color=TEXT_LIGHT, fontsize=7.6, fontweight="bold", va="center", zorder=5)
                ax.text(px + pw - 3.0, py + uy + 2.1, ustat, color=ucol, fontsize=7.0, fontweight="bold", ha="right", va="center", zorder=5)

            ax.text(px + pw / 2, py + 5.2, "Synced 412 offline logs via\nBLE in 1.4s (zero Wi-Fi)", color=CYAN, fontsize=7.1, ha="center", va="center", zorder=5)

        else:
            ax.text(px + 2.2, py + 36.2, "AI Diagnostics & Copilot", color="#C4B5FD", fontsize=8.0, fontweight="bold", zorder=5)
            round_rect(ax, px + 2.0, py + 26.8, pw - 4.0, 8.0, r=0.8, fc="#162944", ec="#4C1D95", lw=1.1, zorder=4)
            ax.text(px + 3.0, py + 32.6, "5s Acoustic Leak Check", color=TEXT_LIGHT, fontsize=7.2, fontweight="bold", zorder=5)
            xs = np.linspace(px + 3.2, px + pw - 3.2, 16)
            heights = [1.0, 1.4, 2.2, 1.6, 0.9, 1.3, 2.8, 1.8, 1.1, 0.8, 1.5, 2.0, 1.2, 0.9, 1.1, 0.7]
            for bx, bh in zip(xs, heights):
                ax.add_patch(Rectangle((bx, py + 28.2), 0.55, bh, facecolor=CYAN, zorder=5))
            ax.text(px + pw - 2.8, py + 32.6, "SEALED", color=EMERALD, fontsize=6.8, fontweight="bold", ha="right", zorder=5)

            round_rect(ax, px + 2.0, py + 9.2, pw - 4.0, 16.0, r=0.9, fc="#1D1B3A", ec="#7C3AED", lw=1.1, zorder=4)
            ax.text(px + 3.0, py + 22.8, "ON-DEVICE LLM SUMMARY", color="#C4B5FD", fontsize=6.6, fontweight="bold", zorder=5)
            ax.text(px + 3.0, py + 20.4,
                    "Block B saved 741.6 L\n(56.3% below 3.2 L\nbaseline).\n\nAlert: Inspect U-03 seal\nwithin 3 days.",
                    color=TEXT_LIGHT, fontsize=7.1, va="top", zorder=5)

            round_rect(ax, px + 2.0, py + 2.8, pw - 4.0, 4.4, r=1.0, fc="#2E1065", ec="#8B5CF6", lw=1.0, zorder=4)
            ax.text(px + pw / 2, py + 5.0, "VOICE  Ask AI (EN / HI)", color="#DDD6FE", fontsize=7.2, fontweight="bold", ha="center", va="center", zorder=5)

        if idx < 3:
            arrow(ax, px + pw + 0.5, 26.5, px + pw + 3.8, 26.5, color="#0284C7", lw=2.2, zorder=6)

    fig.savefig(os.path.join(OUT_DIR, "diag_mobile_flow.png"), dpi=300, facecolor="#F8FAFC")
    plt.close(fig)


def make_water_savings_chart():
    fig = plt.figure(figsize=(6.3, 5.4), dpi=300, facecolor="#FFFFFF")
    ax = fig.add_axes([0.14, 0.20, 0.82, 0.66], facecolor="#FFFFFF")

    labels = ["Timed Auto-Flush\n(15-min empty cycles)", "Classic Manual\n(3.2 L/use)", "Flushit Retrofit\n(1.4 L/use calibrated)"]
    monthly_liters = [28800, 19200, 8400]
    colors = ["#94A3B8", "#FB7185", "#10B981"]

    bars = ax.bar(labels, monthly_liters, width=0.48, color=colors, edgecolor="none", zorder=3)
    ax.grid(axis="y", color="#E2E8F0", linestyle="--", linewidth=0.9, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.set_xlim(-0.5, 2.65)
    ax.set_ylim(0, 34500)
    ax.set_ylabel("Monthly Water Usage (Liters)", color="#334155", fontsize=9.5, fontweight="bold")
    ax.tick_params(axis="x", labelsize=8.3, colors="#0F172A")
    ax.tick_params(axis="y", labelsize=8.5, colors="#475569")

    for bar, val in zip(bars, monthly_liters):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 650, f"{val:,} L/mo",
                ha="center", va="bottom", fontsize=9.3, fontweight="bold", color="#0F172A")

    ax.plot([1.24, 2.38], [19200, 19200], color="#0284C7", ls=":", lw=1.3, zorder=2)
    ax.plot([2.24, 2.38], [8400, 8400], color="#0284C7", ls=":", lw=1.3, zorder=2)
    ax.annotate("", xy=(2.36, 19200), xytext=(2.36, 8400),
                arrowprops=dict(arrowstyle="<->", color="#0284C7", lw=2.0))
    ax.text(1.70, 24500, "10,800 L saved/mo\nvs. Manual (56% less)\n\n20,400 L saved/mo\nvs. Timed (71% less)",
            fontsize=8.5, fontweight="bold", color="#0369A1", ha="center",
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#E0F2FE", edgecolor="#7DD3FC", lw=1.0))

    fig.text(0.14, 0.92, "Monthly Water Consumption (10-Urinal Commercial Site)",
             fontsize=11.3, fontweight="bold", color="#0F172A")
    fig.text(0.14, 0.875, "Modeled at 200 total uses/day across 10 urinals (30 days) · Excludes leak-loss savings",
             fontsize=7.9, color="#64748B")
    fig.text(0.14, 0.035,
             "Assumption basis: Timed = 4 flushes/hr x 24h x 1.0 L/cycle (96 L/day/unit);\nClassic Manual = 3.2 L/use; Flushit Calibrated = 1.4 L/use (20 uses/urinal/day).",
             fontsize=7.2, color="#64748B")

    fig.savefig(os.path.join(OUT_DIR, "diag_water_savings.png"), dpi=300, facecolor="#FFFFFF")
    plt.close(fig)


def make_economics_chart():
    fig = plt.figure(figsize=(6.2, 4.9), dpi=300, facecolor=BG_DARK)
    ax = fig.add_axes([0.15, 0.18, 0.80, 0.67], facecolor=BG_DARK)

    months = np.arange(0, 13)
    kit_cost = np.full_like(months, 35000, dtype=float)
    cum_savings = months * 5500.0

    ax.plot(months, kit_cost / 1000.0, color=AMBER, lw=2.3, ls="--", label="10-Unit Flushit Retrofit CapEx (~₹35k)")
    ax.plot(months, cum_savings / 1000.0, color=EMERALD, lw=3.0, label="Cumulative Water + Maint. Savings (~₹5.5k/mo)")
    ax.fill_between(months, kit_cost / 1000.0, cum_savings / 1000.0,
                    where=(cum_savings >= kit_cost), color=EMERALD, alpha=0.22)

    be_m = 35000 / 5500
    ax.scatter([be_m], [35.0], color=CYAN, s=75, zorder=6)
    ax.annotate("Break-even\n~6.4 Months", xy=(be_m, 35.0), xytext=(7.2, 22.0),
                color=CYAN, fontsize=8.8, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=CYAN, lw=1.5))

    ax.grid(color="#1E3A5F", linestyle="--", linewidth=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#334155")
    ax.spines["bottom"].set_color("#334155")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 72)
    ax.set_xlabel("Months After Retrofit Installation", color=TEXT_MUTED, fontsize=8.8, fontweight="bold")
    ax.set_ylabel("₹ Thousands (INR)", color=TEXT_MUTED, fontsize=8.8, fontweight="bold")
    ax.tick_params(colors=TEXT_MUTED, labelsize=8.2)
    ax.legend(loc="upper left", frameon=False, fontsize=7.8, labelcolor=TEXT_LIGHT)

    fig.text(0.15, 0.91, "Estimated Commercial Payback (10-Urinal Pilot)",
             fontsize=11.0, fontweight="bold", color=TEXT_LIGHT)
    fig.text(0.15, 0.86, "Target hardware cost ~₹3,500/unit vs. ₹12k–₹25k wall-break sensor systems",
             fontsize=7.8, color=TEXT_MUTED)

    fig.savefig(os.path.join(OUT_DIR, "diag_economics.png"), dpi=300, facecolor=BG_DARK)
    plt.close(fig)


if __name__ == "__main__":
    make_architecture_diagram()
    make_mechanism_diagram()
    make_mobile_flow_diagram()
    make_water_savings_chart()
    make_economics_chart()
    print("Regenerated all 5 diagrams cleanly.")

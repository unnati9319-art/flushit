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
    "/usr/share/fonts/noto/NotoSerifDisplay-Bold.ttf",
    "/usr/share/fonts/noto/NotoSerifDisplay-Regular.ttf",
    "/usr/share/fonts/noto/NotoSerif-Regular.ttf",
    "/usr/share/fonts/noto/NotoSerif-Bold.ttf",
    "/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Regular.ttf",
]:
    if os.path.exists(fpath):
        fm.fontManager.addfont(fpath)

plt.rcParams["font.family"] = "Noto Sans"
plt.rcParams["axes.unicode_minus"] = False

# Warm Editorial Palette (Kinfolk / Stripe Press inspired)
ALABASTER = "#FAF8F5"
LINEN = "#F3EFE8"
PAPER = "#FFFFFF"
ESPRESSO = "#231F20"
TAUPE = "#6B645E"
SAGE = "#5F7A61"
SAGE_SOFT = "#E9EFE9"
TERRACOTTA = "#D96B43"
TERRA_SOFT = "#FBF0EC"
SAND = "#E7E1D7"
HAIRLINE = "#DDD6CC"

FONT_SERIF = "Noto Serif Display"
FONT_SANS = "Noto Sans"


def round_rect(ax, x, y, w, h, r=0.8, fc=PAPER, ec=HAIRLINE, lw=1.0, alpha=1.0, zorder=2):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, alpha=alpha, zorder=zorder
    )
    ax.add_patch(patch)
    return patch


def arrow(ax, x1, y1, x2, y2, color=SAGE, lw=2.0, rad=0.0, style="-|>", ls="-", zorder=5):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle=style,
        mutation_scale=13,
        linewidth=lw,
        linestyle=ls,
        color=color,
        zorder=zorder,
    )
    ax.add_patch(arr)
    return arr


# ---------------------------------------------------------------------------
# 1. EDITORIAL SYSTEM ARCHITECTURE DIAGRAM (Slide 4)
# ---------------------------------------------------------------------------
def make_architecture_diagram():
    fig = plt.figure(figsize=(11.9, 4.95), dpi=300, facecolor=ALABASTER)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=ALABASTER)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 49.5)
    ax.axis("off")

    # Left Column: Flush Unit on the Urinal (x: 1 .. 38)
    round_rect(ax, 1.0, 1.5, 37.5, 46.5, r=1.6, fc=LINEN, ec=HAIRLINE, lw=1.1)
    ax.text(3.0, 44.5, "At the Urinal", color=ESPRESSO, fontsize=12.5, fontweight="bold", fontfamily=FONT_SERIF)
    ax.text(3.0, 42.1, "External pod clipped onto the existing valve", color=TAUPE, fontsize=8.4)
    ax.plot([3.0, 36.5], [40.7, 40.7], color=HAIRLINE, lw=0.9)

    hw_steps = [
        (32.5, SAGE, "Presence Eye (ToF / Radar)",
         "Notices someone walk up, wait (>3s), and step away"),
        (23.5, SAGE, "Microcontroller & Memory (ESP32)",
         "Runs flush timing 24/7 offline and saves each count"),
        (14.5, TERRACOTTA, "Motor & Effort Check",
         "Watches motor pull so a sticking valve is caught early"),
        (3.8, ESPRESSO, "External Clamp & Pipeline Valve",
         "Turns or presses existing handle; spring closes if power fails"),
    ]
    for y, dot_col, title, desc in hw_steps:
        round_rect(ax, 2.8, y, 30.2, 6.8, r=0.9, fc=PAPER, ec=HAIRLINE, lw=0.9)
        ax.add_patch(Circle((4.5, y + 4.5), 0.7, facecolor=dot_col, zorder=4))
        ax.text(6.0, y + 4.5, title, color=ESPRESSO, fontsize=9.2, fontweight="bold", va="center", zorder=4)
        ax.text(4.0, y + 1.8, desc, color=TAUPE, fontsize=7.6, va="center", zorder=4)

    arrow(ax, 17.8, 32.5, 17.8, 30.5, color=SAGE, lw=1.7)
    arrow(ax, 17.8, 23.5, 17.8, 21.5, color=SAGE, lw=1.7)
    arrow(ax, 17.8, 14.5, 17.8, 10.8, color=ESPRESSO, lw=1.7)
    arrow(ax, 33.2, 17.9, 33.2, 26.8, color=TERRACOTTA, lw=1.5, rad=-0.28)
    ax.text(36.0, 22.3, "Jam\nalert", color=TERRACOTTA, fontsize=7.2, fontweight="bold", ha="center", va="center")

    # Center Bridge: Simple Wireless Handshake (x: 39.5 .. 59.5)
    ax.text(49.5, 44.5, "Wireless Bridge", color=ESPRESSO, fontsize=11.5, fontweight="bold", ha="center", fontfamily=FONT_SERIF)
    ax.text(49.5, 42.1, "Bluetooth when walking past", color=TAUPE, fontsize=8.2, ha="center")

    links = [
        (34.5, SAGE, "Setup & Calibration", "Phone sends valve angle &\nflush time (T_open)", "->"),
        (25.0, SAGE, "Live Flush State", "Shows valve moving &\neffort during test", "<-"),
        (15.5, TERRACOTTA, "Offline Log Sync", "Pulls weeks of flush counts\nin <2s (no Wi-Fi needed)", "<-"),
        (6.0, TAUPE, "Optional Wi-Fi", "Sends building totals to\nfacility dashboard", "<->"),
    ]
    for y, col, lbl, sub, dir_flag in links:
        if dir_flag == "->":
            arrow(ax, 59.5, y + 1.2, 39.0, y + 1.2, color=col, lw=2.0)
        elif dir_flag == "<-":
            arrow(ax, 39.0, y + 1.2, 59.5, y + 1.2, color=col, lw=2.0)
        else:
            arrow(ax, 39.0, y + 1.2, 59.5, y + 1.2, color=col, lw=1.6, style="<->", ls="--")
        ax.text(49.2, y + 2.6, lbl, color=col, fontsize=8.3, fontweight="bold", ha="center")
        ax.text(49.2, y - 0.6, sub, color=TAUPE, fontsize=7.4, ha="center", va="top")

    # Right Column: Inside the Mobile App (x: 60.0 .. 99.0)
    round_rect(ax, 60.0, 1.5, 39.0, 46.5, r=1.6, fc=SAGE_SOFT, ec="#C9D6C9", lw=1.1)
    ax.text(62.0, 44.5, "In the Mobile App", color=ESPRESSO, fontsize=12.5, fontweight="bold", fontfamily=FONT_SERIF)
    ax.text(62.0, 42.1, "Guides setup, listens for leaks, and counts savings", color=TAUPE, fontsize=8.4)
    ax.plot([62.0, 97.0], [40.7, 40.7], color="#C9D6C9", lw=0.9)

    app_steps = [
        (32.5, SAGE, "1. Camera Setup Guide",
         "Spots valve style & tilt so plumber calibrates in seconds"),
        (23.5, TERRACOTTA, "2. 5-Second Acoustic Leak Check",
         "Phone mic hears hidden dripping hiss motors cannot feel"),
        (14.5, SAGE, "3. Exact Water-Saved Ledger",
         "Multiplies flushes by (Before - After) using local database"),
        (3.8, ESPRESSO, "4. Plain-Language Staff Brief",
         "On-device AI summarizes savings & answers voice questions"),
    ]
    for y, dot_col, title, desc in app_steps:
        round_rect(ax, 61.8, y, 31.2, 6.8, r=0.9, fc=PAPER, ec="#CFD9CF", lw=0.9)
        ax.add_patch(Circle((63.5, y + 4.5), 0.7, facecolor=dot_col, zorder=4))
        ax.text(65.0, y + 4.5, title, color=ESPRESSO, fontsize=9.2, fontweight="bold", va="center", zorder=4)
        ax.text(63.0, y + 1.8, desc, color=TAUPE, fontsize=7.6, va="center", zorder=4)

    arrow(ax, 77.4, 23.5, 77.4, 21.5, color=TERRACOTTA, lw=1.7)
    arrow(ax, 77.4, 14.5, 77.4, 10.8, color=SAGE, lw=1.7)
    arrow(ax, 93.4, 35.9, 93.4, 17.9, color=SAGE, lw=1.5, rad=0.22)
    ax.text(96.2, 26.8, "Flow\nrate", color=SAGE, fontsize=7.3, fontweight="bold", ha="center", va="center")

    fig.savefig(os.path.join(OUT_DIR, "diag_architecture.png"), dpi=300, facecolor=ALABASTER)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 2. MECHANISM & SENSING FUNDAMENTALS (Slide 5)
# ---------------------------------------------------------------------------
def make_mechanism_diagram():
    fig = plt.figure(figsize=(11.9, 4.9), dpi=300, facecolor=ALABASTER)

    # Left Card: Mechanical Coupling on Warm Linen
    ax_l = fig.add_axes([0.01, 0.03, 0.465, 0.94], facecolor=LINEN)
    ax_l.set_xlim(0, 100)
    ax_l.set_ylim(0, 100)
    ax_l.axis("off")

    round_rect(ax_l, 0.5, 0.5, 99, 99, r=3.0, fc=LINEN, ec=HAIRLINE, lw=1.1, zorder=1)
    ax_l.text(5.5, 92.5, "Outside-the-Pipe Attachment", color=ESPRESSO, fontsize=11.5, fontweight="bold", fontfamily=FONT_SERIF)
    ax_l.text(5.5, 87.5, "Plumbing inside the wall never gets touched", color=TAUPE, fontsize=8.4)

    # Wall & Chrome Pipe
    ax_l.add_patch(Rectangle((6, 26), 6.5, 52, facecolor=SAND, edgecolor="#C7BFB3", lw=1.1, zorder=2))
    ax_l.text(9.2, 52, "TILED WALL\n(Untouched)", color=TAUPE, fontsize=7.2, rotation=90, ha="center", va="center", zorder=3)

    ax_l.add_patch(Rectangle((12.5, 61), 33.5, 7.5, facecolor="#D6D3CD", edgecolor="#A8A29E", lw=1.2, zorder=3))
    ax_l.add_patch(Rectangle((39.5, 24), 7.5, 44.5, facecolor="#D6D3CD", edgecolor="#A8A29E", lw=1.2, zorder=3))
    arrow(ax_l, 15, 64.7, 37, 64.7, color=SAGE, lw=2.0, zorder=4)
    arrow(ax_l, 43.2, 59.5, 43.2, 28, color=SAGE, lw=2.0, zorder=4)
    ax_l.text(43.2, 20.5, "To Urinal Bowl", color=SAGE, fontsize=8.4, fontweight="bold", ha="center")

    # Valve & Handle
    round_rect(ax_l, 36, 57.5, 14.5, 14.5, r=1.5, fc=PAPER, ec="#A8A29E", lw=1.4, zorder=5)
    ax_l.text(43.2, 64.7, "Existing\nValve", color=ESPRESSO, fontsize=8.0, fontweight="bold", ha="center", va="center", zorder=6)
    ax_l.add_patch(Rectangle((50.5, 63.3), 15.5, 2.8, facecolor="#E7E5E4", edgecolor="#A8A29E", lw=1.0, zorder=5))
    ax_l.add_patch(Circle((66, 64.7), 2.1, facecolor=PAPER, edgecolor="#78716C", lw=1.2, zorder=6))

    # Clamp collar
    round_rect(ax_l, 22.5, 58.5, 10, 12.5, r=1.2, fc=SAGE, ec="#485E4A", lw=1.2, zorder=6)
    ax_l.text(27.5, 64.7, "Clamp\nCollar", color=PAPER, fontsize=7.4, fontweight="bold", ha="center", va="center", zorder=7)
    ax_l.text(27.5, 76.2, "10-minute clip-on\nno pipe cut", color=SAGE, fontsize=8.0, fontweight="bold", ha="center")
    arrow(ax_l, 27.5, 73.2, 27.5, 71.2, color=SAGE, lw=1.4)

    # Flushit Pod
    round_rect(ax_l, 52.5, 34.5, 41.5, 22.0, r=2.0, fc=PAPER, ec=SAGE, lw=1.4, zorder=4)
    ax_l.text(78.5, 52.8, "FLUSHIT POD", color=ESPRESSO, fontsize=8.6, fontweight="bold", ha="center", zorder=5)
    round_rect(ax_l, 54.5, 43.2, 16.0, 6.8, r=1.0, fc=TERRA_SOFT, ec=TERRACOTTA, lw=1.1, zorder=5)
    ax_l.text(62.5, 46.6, "Motor +\nReturn Spring", color=TERRACOTTA, fontsize=6.9, fontweight="bold", ha="center", va="center", zorder=6)
    round_rect(ax_l, 73.0, 43.2, 18.5, 6.8, r=1.0, fc=SAGE_SOFT, ec=SAGE, lw=1.1, zorder=5)
    ax_l.text(82.2, 46.6, "ESP32 &\nLoad Sense", color=SAGE, fontsize=7.0, fontweight="bold", ha="center", va="center", zorder=6)
    round_rect(ax_l, 54.5, 36.4, 37.0, 4.8, r=0.8, fc=LINEN, ec=HAIRLINE, lw=0.9, zorder=5)
    ax_l.text(73.0, 38.8, "Presence Eye  |  Manual Button Still Works", color=TAUPE, fontsize=6.7, fontweight="bold", ha="center", va="center", zorder=6)

    # Cam link
    ax_l.plot([62.5, 65.5], [50.0, 63.3], color=TERRACOTTA, lw=3.8, solid_capstyle="round", zorder=7)
    ax_l.add_patch(Circle((62.5, 50.0), 1.5, facecolor=TERRACOTTA, edgecolor=PAPER, lw=1.0, zorder=8))
    arrow(ax_l, 68.5, 68.0, 68.5, 61.0, color=TERRACOTTA, lw=1.7, rad=-0.3, zorder=8)
    ax_l.text(73.8, 69.2, "Arm gently presses\nexisting handle", color=TERRACOTTA, fontsize=7.8, fontweight="bold", zorder=8)

    ax_l.text(6.0, 11.8, "Fail-Safe Closed:", color=TERRACOTTA, fontsize=8.2, fontweight="bold")
    ax_l.text(30.5, 11.8, "Spring shuts valve if battery dies—never floods.", color=ESPRESSO, fontsize=7.8)
    ax_l.text(6.0, 5.5, "Manual Backup:", color=SAGE, fontsize=8.2, fontweight="bold")
    ax_l.text(30.5, 5.5, "Anyone can still press the handle by hand.", color=ESPRESSO, fontsize=7.8)

    # Right Card: Timing & T_open Waveform
    ax_r = fig.add_axes([0.505, 0.03, 0.485, 0.94], facecolor=PAPER)
    ax_r.set_xlim(0, 16)
    ax_r.set_ylim(-0.45, 4.35)
    ax_r.axis("off")
    round_rect(ax_r, 0.05, -0.4, 15.9, 4.7, r=0.35, fc=PAPER, ec=HAIRLINE, lw=1.1, zorder=0)

    ax_r.text(0.6, 3.98, "Presence Logic & Flush Open Time", color=ESPRESSO, fontsize=11.5, fontweight="bold", fontfamily=FONT_SERIF)
    ax_r.text(0.6, 3.70, "How ToF distance sensing avoids false walk-by flushes", color=TAUPE, fontsize=8.4)

    t = np.linspace(0.4, 15.4, 500)
    presence = np.zeros_like(t)
    presence[(t >= 1.2) & (t <= 2.0)] = 1.0
    presence[(t >= 3.8) & (t <= 8.8)] = 1.0

    ax_r.axvspan(1.0, 2.2, ymin=0.20, ymax=0.75, color=TERRA_SOFT, alpha=0.95, zorder=1)
    ax_r.axvspan(3.8, 8.8, ymin=0.20, ymax=0.75, color=SAGE_SOFT, alpha=0.8, zorder=1)
    ax_r.axvspan(8.8, 10.6, ymin=0.20, ymax=0.75, color=LINEN, alpha=0.95, zorder=1)
    ax_r.axvspan(10.6, 13.4, ymin=0.20, ymax=0.75, color="#DFE9DF", alpha=0.85, zorder=1)

    ax_r.text(0.6, 3.35, "Someone Standing in Front (ToF Laser)", color=SAGE, fontsize=8.5, fontweight="bold")
    ax_r.plot(t, 2.38 + 0.65 * presence, color=SAGE, lw=2.2, zorder=3)
    ax_r.text(1.6, 3.08, "Walk-by (0.8s)\nIgnored", color=TERRACOTTA, fontsize=7.4, fontweight="bold", ha="center")
    ax_r.text(6.3, 3.08, "Real Visit (>3s)\nArmed", color=SAGE, fontsize=7.9, fontweight="bold", ha="center")

    valve = np.zeros_like(t)
    m1 = (t >= 10.6) & (t < 11.0)
    valve[m1] = (t[m1] - 10.6) / 0.4
    m2 = (t >= 11.0) & (t <= 12.9)
    valve[m2] = 1.0
    m3 = (t > 12.9) & (t <= 13.3)
    valve[m3] = 1.0 - (t[m3] - 12.9) / 0.4

    ax_r.fill_between(t, 0.96, 0.96 + 0.85 * valve, color=TERRACOTTA, alpha=0.18, zorder=2)
    ax_r.plot(t, 0.96 + 0.85 * valve, color=TERRACOTTA, lw=2.4, zorder=3)
    ax_r.text(0.6, 1.96, "Valve Open Cycle & Water Flow", color=TERRACOTTA, fontsize=8.5, fontweight="bold")

    ax_r.annotate("", xy=(10.6, 1.92), xytext=(13.3, 1.92),
                  arrowprops=dict(arrowstyle="<->", color=ESPRESSO, lw=1.5))
    ax_r.text(11.95, 2.02, "T_open (2.3s)", color=ESPRESSO, fontsize=8.2, fontweight="bold", ha="center")
    ax_r.text(9.7, 1.38, "2s Exit\nWait", color=TAUPE, fontsize=7.6, fontweight="bold", ha="center")
    ax_r.text(11.95, 1.32, "V = Q x T_open\n(1.4 L)", color=TERRACOTTA, fontsize=6.9, fontweight="bold", ha="center")
    ax_r.text(14.4, 1.36, "Saved\nto Log", color=TAUPE, fontsize=7.4, fontweight="bold", ha="center")

    ax_r.plot([0.5, 15.4], [0.70, 0.70], color=HAIRLINE, lw=1.2)
    for sec in [0, 2, 4, 6, 8, 10, 12, 14]:
        ax_r.plot([sec + 0.5, sec + 0.5], [0.65, 0.75], color=TAUPE, lw=0.9)
        ax_r.text(sec + 0.5, 0.48, f"{sec}s", color=TAUPE, fontsize=7.3, ha="center")

    round_rect(ax_r, 0.55, -0.26, 14.9, 0.62, r=0.14, fc=LINEN, ec=HAIRLINE, lw=0.8)
    ax_r.text(0.85, 0.05,
              "Why laser ToF beats standard motion sensors: checks exact distance (30–90 cm) in front\nof the bowl, so warm air, steam, and people walking by in the hallway never trigger it.",
              color=ESPRESSO, fontsize=7.7, va="center")

    fig.savefig(os.path.join(OUT_DIR, "diag_mechanism_fundamentals.png"), dpi=300, facecolor=ALABASTER)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 3. MOBILE APP 4-STEP HUMAN STORYBOARD (Slide 6)
# ---------------------------------------------------------------------------
def make_mobile_flow_diagram():
    fig = plt.figure(figsize=(11.9, 4.85), dpi=300, facecolor=ALABASTER)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=ALABASTER)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 48.5)
    ax.axis("off")

    phones = [
        (3.0, "1. Scan the Valve", "Camera frames valve & tilt"),
        (27.5, "2. Before & After", "Installer sets flush volume"),
        (52.0, "3. Walk-By Sync", "Pulls offline counts via BLE"),
        (76.5, "4. Listen & Ask", "Leak check + local summary"),
    ]

    for idx, (px, step_title, subtitle) in enumerate(phones):
        pw, ph = 20.5, 38.0
        py = 2.0
        ax.text(px + pw / 2, 45.2, step_title, color=ESPRESSO, fontsize=10.5, fontweight="bold", ha="center", fontfamily=FONT_SERIF)
        ax.text(px + pw / 2, 42.3, subtitle, color=TAUPE, fontsize=8.0, ha="center")

        # Warm Charcoal Phone Bezel + Alabaster UI Screen (NO dark blue/neon!)
        round_rect(ax, px, py, pw, ph, r=2.0, fc=ESPRESSO, ec="#3F3A3B", lw=1.4, zorder=2)
        round_rect(ax, px + 0.8, py + 0.9, pw - 1.6, ph - 1.8, r=1.4, fc=ALABASTER, ec="none", zorder=3)
        ax.add_patch(Circle((px + pw / 2, py + ph - 1.9), 0.38, facecolor="#57534E", zorder=5))
        ax.text(px + 2.0, py + ph - 2.3, "9:41", color=ESPRESSO, fontsize=6.8, fontweight="bold", zorder=5)
        ax.text(px + pw - 3.0, py + ph - 2.3, "BLE", color=SAGE, fontsize=6.5, ha="right", fontweight="bold", zorder=5)
        ax.add_patch(Circle((px + pw - 2.1, py + ph - 2.0), 0.33, facecolor=SAGE, zorder=5))

        if idx == 0:
            round_rect(ax, px + 1.6, py + 12.5, pw - 3.2, 20.0, r=1.0, fc=LINEN, ec=HAIRLINE, lw=0.9, zorder=4)
            ax.add_patch(Rectangle((px + 8.6, py + 16.5), 2.8, 11.0, facecolor="#A8A29E", zorder=5))
            ax.add_patch(Rectangle((px + 10.9, py + 21.5), 4.8, 1.4, facecolor="#78716C", zorder=5))
            round_rect(ax, px + 5.0, py + 15.5, 11.4, 12.6, r=0.7, fc="none", ec=SAGE, lw=1.8, zorder=6)
            ax.text(px + 10.7, py + 29.4, "Lever Handle · 97%", color=SAGE, fontsize=7.0, fontweight="bold", ha="center", zorder=6)
            ax.text(px + 10.7, py + 13.7, "Clamp tilt: 1.2° (Good)", color=ESPRESSO, fontsize=6.9, ha="center", zorder=6)
            ax.text(px + 2.1, py + 9.2, "Suggested flush open:", color=TAUPE, fontsize=6.9, zorder=5)
            ax.text(px + 2.1, py + 7.1, "T_open = 2.2 seconds", color=ESPRESSO, fontsize=7.6, fontweight="bold", zorder=5)
            round_rect(ax, px + 2.0, py + 2.3, pw - 4.0, 3.6, r=0.8, fc=SAGE, ec="none", zorder=5)
            ax.text(px + pw / 2, py + 4.1, "Send to Pod", color=PAPER, fontsize=7.6, fontweight="bold", ha="center", va="center", zorder=6)

        elif idx == 1:
            ax.text(px + 2.1, py + 32.0, "Block B · Urinal 1", color=ESPRESSO, fontsize=7.8, fontweight="bold", zorder=5)
            round_rect(ax, px + 1.8, py + 23.0, pw - 3.6, 7.2, r=0.8, fc=TERRA_SOFT, ec="#F0C7B8", lw=0.9, zorder=4)
            ax.text(px + 2.8, py + 28.0, "BEFORE (Classic)", color=TAUPE, fontsize=6.5, zorder=5)
            ax.text(px + 2.8, py + 24.6, "3.20 L / flush", color=TERRACOTTA, fontsize=9.8, fontweight="bold", zorder=5)

            round_rect(ax, px + 1.8, py + 14.5, pw - 3.6, 7.2, r=0.8, fc=SAGE_SOFT, ec="#C9D6C9", lw=0.9, zorder=4)
            ax.text(px + 2.8, py + 19.5, "AFTER (Flushit)", color=TAUPE, fontsize=6.5, zorder=5)
            ax.text(px + 2.8, py + 16.1, "1.40 L / flush", color=SAGE, fontsize=9.8, fontweight="bold", zorder=5)

            ax.text(px + pw / 2, py + 10.7, "Saves 1.80 L every flush", color=TERRACOTTA, fontsize=7.6, fontweight="bold", ha="center", zorder=5)
            ax.plot([px + 2.6, px + pw - 2.6], [py + 7.9, py + 7.9], color=SAND, lw=3.0, zorder=5)
            ax.plot([px + 2.6, px + 11.2], [py + 7.9, py + 7.9], color=SAGE, lw=3.0, zorder=6)
            ax.add_patch(Circle((px + 11.2, py + 7.9), 0.9, facecolor=ESPRESSO, zorder=7))
            round_rect(ax, px + 2.0, py + 2.3, pw - 4.0, 3.6, r=0.8, fc=ESPRESSO, ec="none", zorder=5)
            ax.text(px + pw / 2, py + 4.1, "Test 1 Flush", color=PAPER, fontsize=7.6, fontweight="bold", ha="center", va="center", zorder=6)

        elif idx == 2:
            ax.text(px + 2.1, py + 32.0, "Washroom Block B", color=ESPRESSO, fontsize=8.0, fontweight="bold", zorder=5)
            round_rect(ax, px + 1.8, py + 22.0, pw - 3.6, 8.2, r=0.9, fc=TERRA_SOFT, ec="#F0C7B8", lw=1.0, zorder=4)
            ax.text(px + 2.8, py + 27.9, "SAVED THIS WEEK", color=TAUPE, fontsize=6.5, zorder=5)
            ax.text(px + 2.8, py + 23.9, "741.6 L", color=TERRACOTTA, fontsize=13.0, fontweight="bold", zorder=5)
            ax.text(px + pw - 2.8, py + 24.3, "412 uses", color=ESPRESSO, fontsize=7.2, ha="right", zorder=5)

            for uname, ustat, ucol, uy in [
                ("Urinal 1", "Sealed · 1.4L", SAGE, 17.0),
                ("Urinal 2", "Sealed · 1.4L", SAGE, 12.2),
                ("Urinal 3", "Slow close", TERRACOTTA, 7.4),
            ]:
                round_rect(ax, px + 1.8, py + uy, pw - 3.6, 4.0, r=0.6, fc=LINEN, ec=HAIRLINE, lw=0.8, zorder=4)
                ax.text(px + 2.8, py + uy + 2.0, uname, color=ESPRESSO, fontsize=7.4, fontweight="bold", va="center", zorder=5)
                ax.text(px + pw - 2.8, py + uy + 2.0, ustat, color=ucol, fontsize=6.9, fontweight="bold", ha="right", va="center", zorder=5)

            ax.text(px + pw / 2, py + 4.2, "Synced 412 logs in 1.4s\nwith zero Wi-Fi", color=SAGE, fontsize=7.0, fontweight="bold", ha="center", va="center", zorder=5)

        else:
            ax.text(px + 2.1, py + 32.0, "Leak Check & Notes", color=ESPRESSO, fontsize=7.8, fontweight="bold", zorder=5)
            round_rect(ax, px + 1.8, py + 23.2, pw - 3.6, 7.2, r=0.8, fc=SAGE_SOFT, ec="#C9D6C9", lw=0.9, zorder=4)
            ax.text(px + 2.8, py + 28.4, "5s Mic Check", color=ESPRESSO, fontsize=7.0, fontweight="bold", zorder=5)
            xs = np.linspace(px + 3.0, px + pw - 3.0, 15)
            heights = [0.9, 1.3, 2.0, 1.4, 0.8, 1.2, 2.5, 1.6, 1.0, 0.7, 1.4, 1.8, 1.1, 0.8, 0.9]
            for bx, bh in zip(xs, heights):
                ax.add_patch(Rectangle((bx, py + 24.4), 0.55, bh, facecolor=SAGE, zorder=5))
            ax.text(px + pw - 2.6, py + 28.4, "SEALED", color=SAGE, fontsize=6.7, fontweight="bold", ha="right", zorder=5)

            round_rect(ax, px + 1.8, py + 7.6, pw - 3.6, 14.2, r=0.9, fc=LINEN, ec=HAIRLINE, lw=0.9, zorder=4)
            ax.text(px + 2.8, py + 19.6, "DAILY SUMMARY", color=SAGE, fontsize=6.5, fontweight="bold", zorder=5)
            ax.text(px + 2.8, py + 17.5,
                    "Block B saved 741.6 L\n(56% below classic).\n\nNote: Check Urinal 3\nwasher this week.",
                    color=ESPRESSO, fontsize=7.0, va="top", zorder=5)

            round_rect(ax, px + 2.0, py + 2.3, pw - 4.0, 3.6, r=0.8, fc=LINEN, ec=SAGE, lw=1.0, zorder=4)
            ax.text(px + pw / 2, py + 4.1, "Ask in English / Hindi", color=ESPRESSO, fontsize=7.0, fontweight="bold", ha="center", va="center", zorder=5)

        if idx < 3:
            arrow(ax, px + pw + 0.5, 21.0, px + pw + 3.6, 21.0, color=SAGE, lw=1.9, zorder=6)

    fig.savefig(os.path.join(OUT_DIR, "diag_mobile_flow.png"), dpi=300, facecolor=ALABASTER)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 4. WATER SAVED COMPARISON CHART (Slide 7)
# ---------------------------------------------------------------------------
def make_water_savings_chart():
    fig = plt.figure(figsize=(6.0, 4.75), dpi=300, facecolor=PAPER)
    ax = fig.add_axes([0.14, 0.21, 0.81, 0.63], facecolor=PAPER)

    labels = ["Timed Flusher\n(empty cycles)", "Classic Manual\n(3.2 L / flush)", "Flushit Retrofit\n(1.4 L / flush)"]
    monthly_liters = [28800, 19200, 8400]
    colors = ["#C4BDB3", "#8E867D", SAGE]

    bars = ax.bar(labels, monthly_liters, width=0.46, color=colors, edgecolor="none", zorder=3)
    ax.grid(axis="y", color="#EAE5DC", linestyle="--", linewidth=0.9, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(HAIRLINE)
    ax.spines["bottom"].set_color(HAIRLINE)
    ax.set_xlim(-0.5, 2.65)
    ax.set_ylim(0, 34000)
    ax.set_ylabel("Monthly Water Used (Liters)", color=TAUPE, fontsize=9.0, fontweight="bold")
    ax.tick_params(axis="x", labelsize=8.3, colors=ESPRESSO)
    ax.tick_params(axis="y", labelsize=8.3, colors=TAUPE)

    for idx_b, (bar, val) in enumerate(zip(bars, monthly_liters)):
        col_txt = SAGE if idx_b == 2 else ESPRESSO
        ax.text(bar.get_x() + bar.get_width() / 2, val + 650, f"{val:,} L",
                ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=col_txt)

    ax.plot([1.23, 2.38], [19200, 19200], color=TERRACOTTA, ls=":", lw=1.4, zorder=2)
    ax.plot([2.23, 2.38], [8400, 8400], color=TERRACOTTA, ls=":", lw=1.4, zorder=2)
    ax.annotate("", xy=(2.36, 19200), xytext=(2.36, 8400),
                arrowprops=dict(arrowstyle="<->", color=TERRACOTTA, lw=2.0))
    ax.text(1.70, 24600, "10,800 L saved / mo\nvs. Manual (56% less)\n\n20,400 L saved / mo\nvs. Timed (71% less)",
            fontsize=8.3, fontweight="bold", color=TERRACOTTA, ha="center",
            bbox=dict(boxstyle="round,pad=0.45", facecolor=TERRA_SOFT, edgecolor="#F0C7B8", lw=0.9))

    fig.text(0.14, 0.915, "Monthly Water Use (10-Urinal Restroom)",
             fontsize=11.8, fontweight="bold", color=ESPRESSO, fontfamily=FONT_SERIF)
    fig.text(0.14, 0.868, "Modeled at 200 total visits/day across 10 urinals (30 days)",
             fontsize=8.0, color=TAUPE)
    fig.text(0.14, 0.038,
             "Basis: Timed = 96 L/day/unit empty cycles; Manual = 3.2 L/visit; Flushit = 1.4 L/visit.",
             fontsize=7.3, color=TAUPE)

    fig.savefig(os.path.join(OUT_DIR, "diag_water_savings.png"), dpi=300, facecolor=PAPER)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 5. PAYBACK & EVERYDAY ECONOMICS CHART (Slide 9)
# ---------------------------------------------------------------------------
def make_economics_chart():
    fig = plt.figure(figsize=(6.0, 4.6), dpi=300, facecolor=PAPER)
    ax = fig.add_axes([0.15, 0.19, 0.79, 0.64], facecolor=PAPER)

    months = np.arange(0, 13)
    kit_cost = np.full_like(months, 35000, dtype=float)
    cum_savings = months * 5500.0

    ax.plot(months, kit_cost / 1000.0, color=TAUPE, lw=2.0, ls="--", label="10-Unit Retrofit Cost (~₹35k)")
    ax.plot(months, cum_savings / 1000.0, color=SAGE, lw=2.8, label="Cumulative Water + Maint. Savings")
    ax.fill_between(months, kit_cost / 1000.0, cum_savings / 1000.0,
                    where=(cum_savings >= kit_cost), color=SAGE, alpha=0.16)

    be_m = 35000 / 5500
    ax.scatter([be_m], [35.0], color=TERRACOTTA, s=80, zorder=6)
    ax.annotate("Pays back in\n~6.4 Months", xy=(be_m, 35.0), xytext=(7.2, 20.5),
                color=TERRACOTTA, fontsize=8.8, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=TERRACOTTA, lw=1.6))

    ax.grid(color="#EAE5DC", linestyle="--", linewidth=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(HAIRLINE)
    ax.spines["bottom"].set_color(HAIRLINE)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 72)
    ax.set_xlabel("Months After Installation", color=TAUPE, fontsize=8.8, fontweight="bold")
    ax.set_ylabel("₹ Thousands (INR)", color=TAUPE, fontsize=8.8, fontweight="bold")
    ax.tick_params(colors=TAUPE, labelsize=8.2)
    ax.legend(loc="upper left", frameon=False, fontsize=8.0, labelcolor=ESPRESSO)

    fig.text(0.15, 0.91, "Estimated Payback for a 10-Urinal Building",
             fontsize=11.5, fontweight="bold", color=ESPRESSO, fontfamily=FONT_SERIF)
    fig.text(0.15, 0.86, "~₹3,500 per external pod vs. ₹12k–₹25k for wall-break sensor valves",
             fontsize=7.8, color=TAUPE)

    fig.savefig(os.path.join(OUT_DIR, "diag_economics.png"), dpi=300, facecolor=PAPER)
    plt.close(fig)


if __name__ == "__main__":
    make_architecture_diagram()
    make_mechanism_diagram()
    make_mobile_flow_diagram()
    make_water_savings_chart()
    make_economics_chart()
    print("Generated all 5 warm editorial diagrams cleanly.")

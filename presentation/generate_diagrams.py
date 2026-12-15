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
    "/home/unnati/.local/share/fonts/iqoo/Saira-Regular.ttf",
    "/home/unnati/.local/share/fonts/iqoo/Saira-SemiBold.ttf",
    "/home/unnati/.local/share/fonts/iqoo/Saira-Bold.ttf",
    "/home/unnati/.local/share/fonts/iqoo/Saira-ExtraBold.ttf",
    "/home/unnati/.local/share/fonts/iqoo/SpaceMono-Regular.ttf",
    "/home/unnati/.local/share/fonts/iqoo/SpaceMono-Bold.ttf",
]:
    if os.path.exists(fpath):
        fm.fontManager.addfont(fpath)

plt.rcParams["font.family"] = "Noto Sans"
plt.rcParams["axes.unicode_minus"] = False

# Exact iQOO Builders Cup Palette
BOARD_0 = "#0D0D0E"
BOARD_1 = "#121213"
BLOCK = "#1A1A1C"
BLOCK_2 = "#212124"
RIM = "#2C2C2E"
RIM_2 = "#3C3C3F"
PAD = "#343437"
IVORY = "#F3F2EE"
TEXT_2 = "#C9C9C6"
TEXT_3 = "#A09F9B"
YELLOW = "#ECB71C"
YELLOW_HOT = "#F6C93F"

STONE_BG = "#DAD9D6"
STONE_BLOCK = "#E5E4E0"
STONE_PAPER = "#EFEFED"
STONE_RIM = "#C3C1BC"
STONE_RIM_2 = "#B2B0AB"
STONE_INK = "#141415"
STONE_INK_2 = "#34332F"
STONE_INK_3 = "#57554F"
STONE_MARK = "#B5850A"

FONT_WIDE = "Saira ExtraBold"
FONT_SAIRA = "Saira"
FONT_BODY = "Noto Sans"
FONT_MONO = "Space Mono"


def chip_block(ax, x, y, w, h, fc=BLOCK, ec=RIM, pad_col=PAD, lw=1.1, r=0.45, pad_sz=0.55, zorder=2):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder
    )
    ax.add_patch(patch)
    if pad_col:
        off = pad_sz * 1.1
        for px, py in [
            (x + off, y + off),
            (x + w - off - pad_sz, y + off),
            (x + off, y + h - off - pad_sz),
            (x + w - off - pad_sz, y + h - off - pad_sz),
        ]:
            ax.add_patch(Rectangle((px, py), pad_sz, pad_sz, facecolor=pad_col, edgecolor="none", zorder=zorder + 1))
    return patch


def leader_tag(ax, x, y, num_txt, label_txt, dark=True):
    """Square-tipped callout leader normalized for 0..100 coordinate axes."""
    sq_col = YELLOW if dark else STONE_INK
    line_col = "#8D8D8D" if dark else STONE_RIM_2
    txt_col = TEXT_2 if dark else STONE_INK_2
    ax.add_patch(Rectangle((x, y - 0.55), 1.1, 1.1, facecolor=sq_col, edgecolor="none", zorder=4))
    ax.plot([x + 1.1, x + 4.4], [y, y], color=line_col, lw=1.2, zorder=3)
    ax.text(x + 5.1, y, num_txt, color=YELLOW if dark else STONE_INK, fontsize=8.4, fontweight="bold",
            fontfamily=FONT_MONO, va="center", zorder=4)
    ax.text(x + 8.3, y, f"— {label_txt}", color=txt_col, fontsize=8.2, fontweight="bold",
            fontfamily=FONT_SAIRA, va="center", zorder=4)


def arrow(ax, x1, y1, x2, y2, color=YELLOW, lw=1.9, rad=0.0, style="-|>", ls="-", zorder=5):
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
# 1. DEDICATED SYSTEM ARCHITECTURE DIAGRAM (Slide 4)
# ---------------------------------------------------------------------------
def make_architecture_diagram():
    fig = plt.figure(figsize=(12.2, 5.15), dpi=300, facecolor=BOARD_1)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=BOARD_1)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 51.5)
    ax.axis("off")

    for gx in np.arange(41, 59, 2.2):
        for gy in np.arange(4, 48, 2.2):
            ax.add_patch(Rectangle((gx, gy), 1.4, 1.4, facecolor="#161618", edgecolor="none", zorder=0))

    chip_block(ax, 1.0, 1.5, 37.5, 48.5, fc="#161618", ec=RIM, pad_col=PAD, lw=1.2, r=0.6, pad_sz=0.6)
    leader_tag(ax, 2.8, 46.8, "HW", "EXTERNAL FLUSH UNIT", dark=True)
    ax.text(2.8, 43.8, "Clamps outside existing valve — zero plumbing cut", color=TEXT_3, fontsize=8.0, fontfamily=FONT_BODY)
    ax.plot([2.8, 36.8], [42.2, 42.2], color=RIM, lw=0.9)

    hw_blocks = [
        (33.4, YELLOW, "01", "PRESENCE SENSOR", "ToF Laser (VL53L0X) / mmWave",
         "Ignores <3s walk-bys; triggers after departure"),
        (24.0, TEXT_2, "02", "ESP32 EDGE CORE", "FSM + Flash Ring Buffer + BLE 5.0",
         "Runs flush timing 24/7 offline; logs every cycle"),
        (14.6, YELLOW, "03", "ACTUATION & LOAD SENSE", "Driver + INA219 Current + Endstop",
         "Catches stall or >20% slower valve closing"),
        (3.6, IVORY, "04", "CLAMP & EXISTING VALVE", "High-Torque Servo + Spring Return",
         "External arm moves handle; spring closes on power loss"),
    ]
    for y, dot_c, code, title, spec, desc in hw_blocks:
        chip_block(ax, 2.6, y, 30.2, 7.2, fc=BLOCK, ec=RIM_2, pad_col=PAD, lw=1.0, r=0.4, pad_sz=0.42)
        ax.add_patch(Rectangle((2.6, y), 0.45, 7.2, facecolor=dot_c, zorder=4))
        ax.text(4.0, y + 5.1, f"{code}  {title}", color=IVORY, fontsize=8.8, fontweight="bold", fontfamily=FONT_SAIRA, zorder=4)
        ax.text(4.0, y + 3.1, spec, color=dot_c, fontsize=7.5, fontfamily=FONT_MONO, zorder=4)
        ax.text(4.0, y + 1.1, desc, color=TEXT_3, fontsize=7.4, fontfamily=FONT_BODY, zorder=4)

    arrow(ax, 17.7, 33.4, 17.7, 31.4, color=TEXT_2, lw=1.7)
    arrow(ax, 17.7, 24.0, 17.7, 22.0, color=TEXT_2, lw=1.7)
    arrow(ax, 17.7, 14.6, 17.7, 11.0, color=YELLOW, lw=1.7)
    arrow(ax, 33.1, 18.2, 33.1, 27.4, color=YELLOW, lw=1.5, rad=-0.28)
    ax.text(35.8, 22.8, "Jam /\nLoad", color=YELLOW, fontsize=7.0, fontweight="bold", fontfamily=FONT_MONO, ha="center", va="center")

    ax.text(49.8, 46.8, "DATA BUS", color=YELLOW, fontsize=9.2, fontweight="bold", fontfamily=FONT_MONO, ha="center")
    ax.text(49.8, 44.0, "Offline BLE 5.0 + Wi-Fi", color=TEXT_3, fontsize=7.9, fontfamily=FONT_BODY, ha="center")

    buses = [
        (35.2, YELLOW, "BLE WRITE · CALIBRATE", "open_angle · T_open · Q\nPushed after camera scan", "->"),
        (25.8, IVORY, "BLE NOTIFY · LIVE_STATE", "PRESENT > FLUSH > CLOSED\nLive valve & motor load", "<-"),
        (16.4, YELLOW, "BLE SYNC · LOG_BATCH", "Offline flash logs (<2s)\nZero washroom Wi-Fi needed", "<-"),
        (6.4, TEXT_3, "WIFI · OPTIONAL CLOUD", "Multi-floor remote alerts\nwhen facility Wi-Fi exists", "<->"),
    ]
    for y, col, label, detail, dir_flag in buses:
        if dir_flag == "->":
            arrow(ax, 60.5, y + 1.3, 39.0, y + 1.3, color=col, lw=2.0)
        elif dir_flag == "<-":
            arrow(ax, 39.0, y + 1.3, 60.5, y + 1.3, color=col, lw=2.0)
        else:
            arrow(ax, 39.0, y + 1.3, 60.5, y + 1.3, color=col, lw=1.6, style="<->", ls="--")
        ax.add_patch(Rectangle((49.4, y + 1.0), 0.7, 0.7, facecolor=col, zorder=6))
        ax.text(49.8, y + 2.8, label, color=col, fontsize=7.6, fontweight="bold", fontfamily=FONT_MONO, ha="center")
        ax.text(49.8, y - 0.5, detail, color=TEXT_3, fontsize=7.2, fontfamily=FONT_BODY, ha="center", va="top")

    chip_block(ax, 61.0, 1.5, 38.0, 48.5, fc="#161618", ec=YELLOW, pad_col=YELLOW, lw=1.2, r=0.6, pad_sz=0.6)
    leader_tag(ax, 62.8, 46.8, "APP", "ANDROID / iQOO 16 BRAIN", dark=True)
    ax.text(62.8, 43.8, "Camera AI · Acoustic leak ear · Water-saved engine", color=TEXT_3, fontsize=8.0, fontfamily=FONT_BODY)
    ax.plot([62.8, 97.2], [42.2, 42.2], color=RIM, lw=0.9)

    app_blocks = [
        (33.4, YELLOW, "01", "CAMERAX + NPU VISION", "TFLite Valve & Bracket Classifier",
         "Detects valve type & tilt > computes motor angles"),
        (24.0, YELLOW, "02", "MIC + ACOUSTIC LEAK ML", "AudioRecord + 2–6 kHz FFT Check",
         "Catches hidden seal hiss motors cannot detect"),
        (14.6, IVORY, "03", "SQLITE WATER ENGINE", "Saved = Sum(V_classic - Q x T_open)",
         "Deterministic offline liter & INR math (zero AI guess)"),
        (3.6, TEXT_2, "04", "ON-DEVICE LLM COPILOT", "Gemma / MediaPipe Local Inference",
         "Turns verified logs into Hindi/English staff briefs"),
    ]
    for y, dot_c, code, title, spec, desc in app_blocks:
        chip_block(ax, 62.6, y, 31.2, 7.2, fc=BLOCK, ec=RIM_2, pad_col=PAD, lw=1.0, r=0.4, pad_sz=0.42)
        ax.add_patch(Rectangle((62.6, y), 0.45, 7.2, facecolor=dot_c, zorder=4))
        ax.text(64.0, y + 5.1, f"{code}  {title}", color=IVORY, fontsize=8.8, fontweight="bold", fontfamily=FONT_SAIRA, zorder=4)
        ax.text(64.0, y + 3.1, spec, color=dot_c, fontsize=7.5, fontfamily=FONT_MONO, zorder=4)
        ax.text(64.0, y + 1.1, desc, color=TEXT_3, fontsize=7.4, fontfamily=FONT_BODY, zorder=4)

    arrow(ax, 78.2, 24.0, 78.2, 22.0, color=YELLOW, lw=1.7)
    arrow(ax, 78.2, 14.6, 78.2, 11.0, color=IVORY, lw=1.7)
    arrow(ax, 94.1, 37.0, 94.1, 18.2, color=YELLOW, lw=1.5, rad=0.22)
    ax.text(96.6, 27.6, "Q &\nBase", color=YELLOW, fontsize=7.0, fontweight="bold", fontfamily=FONT_MONO, ha="center", va="center")

    fig.savefig(os.path.join(OUT_DIR, "diag_architecture.png"), dpi=300, facecolor=BOARD_1)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 2. MECHANISM & SENSING FUNDAMENTALS (Slide 5 — Timberwolf Stone Band)
# ---------------------------------------------------------------------------
def make_mechanism_diagram():
    fig = plt.figure(figsize=(12.2, 5.1), dpi=300, facecolor=STONE_BG)

    ax_l = fig.add_axes([0.012, 0.025, 0.465, 0.95], facecolor=BOARD_1)
    ax_l.set_xlim(0, 100)
    ax_l.set_ylim(0, 100)
    ax_l.axis("off")

    chip_block(ax_l, 0.5, 0.5, 99, 99, fc=BOARD_1, ec=RIM_2, pad_col=YELLOW, lw=1.3, r=1.5, pad_sz=1.2, zorder=1)
    # Use consistent square leader in 0..100 x 0..100 coords
    ax_l.add_patch(Rectangle((5.0, 91.6), 1.6, 1.8, facecolor=YELLOW, edgecolor="none", zorder=4))
    ax_l.plot([6.6, 12.0], [92.5, 92.5], color="#8D8D8D", lw=1.2, zorder=3)
    ax_l.text(13.2, 92.5, "01", color=YELLOW, fontsize=8.4, fontweight="bold", fontfamily=FONT_MONO, va="center", zorder=4)
    ax_l.text(18.5, 92.5, "— EXTERNAL COUPLING", color=TEXT_2, fontsize=8.2, fontweight="bold", fontfamily=FONT_SAIRA, va="center", zorder=4)
    ax_l.text(5.0, 86.2, "Actuates legacy valves without touching internal pipes", color=TEXT_3, fontsize=8.1, fontfamily=FONT_BODY)

    ax_l.add_patch(Rectangle((6, 26), 6.5, 52, facecolor=BLOCK_2, edgecolor=RIM_2, lw=1.2, zorder=2))
    ax_l.text(9.2, 52, "WALL\n(UNTOUCHED)", color=TEXT_3, fontsize=7.0, fontfamily=FONT_MONO, rotation=90, ha="center", va="center", zorder=3)

    ax_l.add_patch(Rectangle((12.5, 61), 33.5, 7.5, facecolor="#8E8E93", edgecolor="#C7C7CC", lw=1.2, zorder=3))
    ax_l.add_patch(Rectangle((39.5, 24), 7.5, 44.5, facecolor="#8E8E93", edgecolor="#C7C7CC", lw=1.2, zorder=3))
    arrow(ax_l, 15, 64.7, 37, 64.7, color=YELLOW, lw=2.0, zorder=4)
    arrow(ax_l, 43.2, 59.5, 43.2, 28, color=YELLOW, lw=2.0, zorder=4)
    ax_l.text(43.2, 20.5, "TO URINAL BOWL", color=YELLOW, fontsize=8.0, fontweight="bold", fontfamily=FONT_MONO, ha="center")

    chip_block(ax_l, 36, 57.5, 14.5, 14.5, fc=STONE_PAPER, ec=IVORY, pad_col=None, lw=1.3, r=0.8, zorder=5)
    ax_l.text(43.2, 64.7, "Existing\nValve", color=BOARD_0, fontsize=7.9, fontweight="bold", fontfamily=FONT_BODY, ha="center", va="center", zorder=6)
    ax_l.add_patch(Rectangle((50.5, 63.3), 15.5, 2.8, facecolor="#D1D1D6", edgecolor=IVORY, lw=1.0, zorder=5))
    ax_l.add_patch(Circle((66, 64.7), 2.1, facecolor=IVORY, edgecolor=RIM_2, lw=1.2, zorder=6))

    chip_block(ax_l, 22.5, 58.5, 10, 12.5, fc=YELLOW, ec=YELLOW_HOT, pad_col=None, lw=1.2, r=0.7, zorder=6)
    ax_l.text(27.5, 64.7, "Clamp\nCollar", color=BOARD_0, fontsize=7.4, fontweight="bold", fontfamily=FONT_MONO, ha="center", va="center", zorder=7)
    ax_l.text(27.5, 76.2, "10-MIN CLIP-ON\nZERO PIPE CUT", color=YELLOW, fontsize=7.6, fontweight="bold", fontfamily=FONT_MONO, ha="center")
    arrow(ax_l, 27.5, 73.2, 27.5, 71.2, color=YELLOW, lw=1.4)

    chip_block(ax_l, 52.5, 34.5, 41.5, 22.0, fc=BLOCK, ec=YELLOW, pad_col=PAD, lw=1.4, r=1.0, pad_sz=0.9, zorder=4)
    ax_l.text(78.5, 52.8, "FLUSHIT POD", color=IVORY, fontsize=8.5, fontweight="bold", fontfamily=FONT_SAIRA, ha="center", zorder=5)
    chip_block(ax_l, 54.5, 43.2, 16.0, 6.8, fc=BLOCK_2, ec=YELLOW, pad_col=None, lw=1.0, r=0.6, zorder=5)
    ax_l.text(62.5, 46.6, "Motor +\nReturn Spring", color=YELLOW, fontsize=6.9, fontweight="bold", fontfamily=FONT_BODY, ha="center", va="center", zorder=6)
    chip_block(ax_l, 73.0, 43.2, 18.5, 6.8, fc=BLOCK_2, ec=RIM_2, pad_col=None, lw=1.0, r=0.6, zorder=5)
    ax_l.text(82.2, 46.6, "ESP32 +\nCurrent Sense", color=IVORY, fontsize=6.9, fontweight="bold", fontfamily=FONT_BODY, ha="center", va="center", zorder=6)
    chip_block(ax_l, 54.5, 36.4, 37.0, 4.8, fc=BOARD_0, ec=RIM, pad_col=None, lw=0.9, r=0.5, zorder=5)
    ax_l.text(73.0, 38.8, "ToF Window  |  Manual Handle Accessible", color=TEXT_2, fontsize=6.6, fontfamily=FONT_MONO, ha="center", va="center", zorder=6)

    ax_l.plot([62.5, 65.5], [50.0, 63.3], color=YELLOW, lw=3.8, solid_capstyle="round", zorder=7)
    ax_l.add_patch(Circle((62.5, 50.0), 1.5, facecolor=YELLOW, edgecolor=IVORY, lw=1.0, zorder=8))
    arrow(ax_l, 68.5, 68.0, 68.5, 61.0, color=YELLOW, lw=1.7, rad=-0.3, zorder=8)
    ax_l.text(73.8, 69.2, "Cam presses lever\n(or turns shaft)", color=YELLOW, fontsize=7.6, fontweight="bold", fontfamily=FONT_BODY, zorder=8)

    ax_l.add_patch(Rectangle((5.5, 11.2), 1.3, 1.3, facecolor=YELLOW, zorder=5))
    ax_l.text(8.5, 11.8, "FAIL-SAFE CLOSED:", color=YELLOW, fontsize=7.7, fontweight="bold", fontfamily=FONT_MONO, va="center")
    ax_l.text(36.0, 11.8, "Return spring seals valve if battery dies.", color=IVORY, fontsize=7.7, va="center")
    ax_l.add_patch(Rectangle((5.5, 5.2), 1.3, 1.3, facecolor=IVORY, zorder=5))
    ax_l.text(8.5, 5.8, "MANUAL BACKUP:", color=IVORY, fontsize=7.7, fontweight="bold", fontfamily=FONT_MONO, va="center")
    ax_l.text(36.0, 5.8, "External arm never blocks hand pressing.", color=TEXT_2, fontsize=7.7, va="center")

    # Right Panel: use 0..16 x -0.45..4.35 with properly scaled leader square
    ax_r = fig.add_axes([0.502, 0.025, 0.486, 0.95], facecolor=STONE_PAPER)
    ax_r.set_xlim(0, 16)
    ax_r.set_ylim(-0.45, 4.35)
    ax_r.axis("off")
    chip_block(ax_r, 0.05, -0.4, 15.9, 4.7, fc=STONE_PAPER, ec=STONE_RIM, pad_col=STONE_RIM_2, lw=1.2, r=0.25, pad_sz=0.14, zorder=0)

    # Proportional square leader in (16 x 4.8) box -> width 0.22, height 0.075
    ax_r.add_patch(Rectangle((0.65, 3.93), 0.24, 0.085, facecolor=STONE_INK, edgecolor="none", zorder=4))
    ax_r.plot([0.89, 1.85], [3.97, 3.97], color=STONE_RIM_2, lw=1.2, zorder=3)
    ax_r.text(2.05, 3.97, "02", color=STONE_INK, fontsize=8.4, fontweight="bold", fontfamily=FONT_MONO, va="center", zorder=4)
    ax_r.text(2.68, 3.97, "— PRESENCE & T_OPEN WAVEFORM", color=STONE_INK_2, fontsize=8.2, fontweight="bold", fontfamily=FONT_SAIRA, va="center", zorder=4)
    ax_r.text(0.65, 3.65, "Laser dwell filtering prevents walk-by false flushes", color=STONE_INK_3, fontsize=8.1, fontfamily=FONT_BODY)

    t = np.linspace(0.4, 15.4, 500)
    presence = np.zeros_like(t)
    presence[(t >= 1.2) & (t <= 2.0)] = 1.0
    presence[(t >= 3.8) & (t <= 8.8)] = 1.0

    ax_r.axvspan(1.0, 2.2, ymin=0.20, ymax=0.73, color="#E4DED4", alpha=0.95, zorder=1)
    ax_r.axvspan(3.8, 8.8, ymin=0.20, ymax=0.73, color="#E2E1DC", alpha=0.9, zorder=1)
    ax_r.axvspan(8.8, 10.6, ymin=0.20, ymax=0.73, color="#EBE8DF", alpha=0.9, zorder=1)
    ax_r.axvspan(10.6, 13.4, ymin=0.20, ymax=0.73, color="#F6ECCB", alpha=0.95, zorder=1)

    ax_r.text(0.6, 3.38, "ToF Presence Signal", color=STONE_INK, fontsize=8.2, fontweight="bold", fontfamily=FONT_MONO)
    ax_r.plot(t, 2.30 + 0.60 * presence, color=STONE_INK, lw=2.2, zorder=3)
    ax_r.text(1.6, 2.98, "Walk-by (0.8s)\nIGNORED", color="#9F2A1C", fontsize=7.0, fontweight="bold", fontfamily=FONT_MONO, ha="center")
    ax_r.text(6.3, 2.98, "Valid Dwell (>3s)\nARMED", color=STONE_INK, fontsize=7.4, fontweight="bold", fontfamily=FONT_MONO, ha="center")

    valve = np.zeros_like(t)
    m1 = (t >= 10.6) & (t < 11.0)
    valve[m1] = (t[m1] - 10.6) / 0.4
    m2 = (t >= 11.0) & (t <= 12.9)
    valve[m2] = 1.0
    m3 = (t > 12.9) & (t <= 13.3)
    valve[m3] = 1.0 - (t[m3] - 12.9) / 0.4

    ax_r.fill_between(t, 0.94, 0.94 + 0.82 * valve, color=YELLOW, alpha=0.32, zorder=2)
    ax_r.plot(t, 0.94 + 0.82 * valve, color=STONE_MARK, lw=2.4, zorder=3)
    ax_r.text(0.6, 1.90, "Valve Open & Water Flow", color=STONE_MARK, fontsize=8.2, fontweight="bold", fontfamily=FONT_MONO)

    ax_r.annotate("", xy=(10.6, 1.88), xytext=(13.3, 1.88),
                  arrowprops=dict(arrowstyle="<->", color=STONE_INK, lw=1.6))
    ax_r.text(11.95, 1.98, "T_open (2.3s)", color=STONE_INK, fontsize=7.8, fontweight="bold", fontfamily=FONT_MONO, ha="center")
    ax_r.text(9.7, 1.35, "2s Exit\nWait", color=STONE_INK_3, fontsize=7.4, fontweight="bold", ha="center")
    ax_r.text(11.95, 1.28, "V = Q x T_open\n(1.4 L)", color=STONE_INK, fontsize=6.9, fontweight="bold", fontfamily=FONT_MONO, ha="center")
    ax_r.text(14.4, 1.33, "Flash\nLogged", color=STONE_INK_3, fontsize=7.3, fontweight="bold", ha="center")

    ax_r.plot([0.5, 15.4], [0.68, 0.68], color=STONE_RIM_2, lw=1.1)
    for sec in [0, 2, 4, 6, 8, 10, 12, 14]:
        ax_r.plot([sec + 0.5, sec + 0.5], [0.63, 0.73], color=STONE_INK_3, lw=0.9)
        ax_r.text(sec + 0.5, 0.46, f"{sec}s", color=STONE_INK_3, fontsize=7.1, fontfamily=FONT_MONO, ha="center")

    chip_block(ax_r, 0.55, -0.26, 14.9, 0.60, fc=STONE_BLOCK, ec=STONE_RIM, pad_col=None, lw=0.9, r=0.1, zorder=2)
    ax_r.text(0.85, 0.04,
              "WHY TOF > PIR:  Laser checks exact 30-90 cm stall zone;\nunaffected by steam, warm air, or hallway foot traffic.",
              color=STONE_INK, fontsize=7.0, fontweight="bold", fontfamily=FONT_BODY, va="center")

    fig.savefig(os.path.join(OUT_DIR, "diag_mechanism_fundamentals.png"), dpi=300, facecolor=STONE_BG)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 3. MOBILE APP 4-STEP FLOW (Slide 6)
# ---------------------------------------------------------------------------
def make_mobile_flow_diagram():
    fig = plt.figure(figsize=(12.2, 5.05), dpi=300, facecolor=BOARD_1)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=BOARD_1)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50.5)
    ax.axis("off")

    phones = [
        (3.0, "01", "SCAN VALVE", "iQOO camera detects type"),
        (27.5, "02", "CALIBRATE", "Set Before & After T_open"),
        (52.0, "03", "WALK-BY SYNC", "Offline BLE pull in <2s"),
        (76.5, "04", "LEAK & COPILOT", "5s mic test + local LLM"),
    ]

    for idx, (px, pnum, ptitle, psub) in enumerate(phones):
        pw, ph = 20.5, 39.2
        py = 2.0
        ax.text(px + pw / 2, 47.0, f"{pnum} > {ptitle}", color=YELLOW if idx in (0, 3) else IVORY,
                fontsize=9.5, fontweight="bold", fontfamily=FONT_MONO, ha="center")
        ax.text(px + pw / 2, 44.0, psub, color=TEXT_3, fontsize=7.9, fontfamily=FONT_BODY, ha="center")

        chip_block(ax, px, py, pw, ph, fc=BOARD_0, ec=RIM_2, pad_col=None, lw=1.6, r=1.8, zorder=2)
        chip_block(ax, px + 0.75, py + 0.85, pw - 1.5, ph - 1.7, fc="#161618", ec=RIM, pad_col=None, lw=0.8, r=1.2, zorder=3)
        ax.add_patch(Circle((px + pw / 2, py + ph - 1.8), 0.38, facecolor=RIM_2, zorder=5))
        ax.text(px + 2.0, py + ph - 2.2, "9:41", color=IVORY, fontsize=6.7, fontfamily=FONT_MONO, fontweight="bold", zorder=5)
        ax.text(px + pw - 3.0, py + ph - 2.2, "BLE", color=YELLOW, fontsize=6.5, fontfamily=FONT_MONO, ha="right", fontweight="bold", zorder=5)
        ax.add_patch(Circle((px + pw - 2.1, py + ph - 1.9), 0.33, facecolor=YELLOW, zorder=5))

        if idx == 0:
            chip_block(ax, px + 1.5, py + 13.0, pw - 3.0, 20.2, fc=BOARD_0, ec=RIM_2, pad_col=None, lw=0.9, r=0.6, zorder=4)
            ax.add_patch(Rectangle((px + 8.6, py + 17.2), 2.8, 11.2, facecolor=RIM_2, zorder=5))
            ax.add_patch(Rectangle((px + 10.9, py + 22.2), 4.8, 1.4, facecolor=TEXT_3, zorder=5))
            chip_block(ax, px + 5.0, py + 16.2, 11.4, 12.6, fc="none", ec=YELLOW, pad_col=None, lw=1.7, r=0.4, zorder=6)
            ax.text(px + 10.7, py + 30.1, "LEVER VALVE · 97%", color=YELLOW, fontsize=6.8, fontfamily=FONT_MONO, fontweight="bold", ha="center", zorder=6)
            ax.text(px + 10.7, py + 14.3, "Tilt: 1.2° · Clamp OK", color=IVORY, fontsize=6.8, fontfamily=FONT_BODY, ha="center", zorder=6)
            ax.text(px + 2.1, py + 9.6, "Recommended Profile:", color=TEXT_3, fontsize=6.8, zorder=5)
            ax.text(px + 2.1, py + 7.4, "Stroke 28° · T_open 2.2s", color=IVORY, fontsize=7.2, fontfamily=FONT_BODY, fontweight="bold", zorder=5)
            chip_block(ax, px + 2.0, py + 2.4, pw - 4.0, 3.6, fc=YELLOW, ec="none", pad_col=None, lw=0, r=1.5, zorder=5)
            ax.text(px + pw / 2, py + 4.2, "PUSH CALIBRATION >", color=BOARD_0, fontsize=7.1, fontfamily=FONT_MONO, fontweight="bold", ha="center", va="center", zorder=6)

        elif idx == 1:
            ax.text(px + 2.1, py + 33.2, "UNIT: BLOCK B · U-01", color=YELLOW, fontsize=7.3, fontfamily=FONT_MONO, fontweight="bold", zorder=5)
            chip_block(ax, px + 1.7, py + 23.8, pw - 3.4, 7.4, fc=BLOCK, ec=RIM_2, pad_col=None, lw=0.9, r=0.5, zorder=4)
            ax.text(px + 2.7, py + 29.0, "BEFORE (CLASSIC)", color=TEXT_3, fontsize=6.3, fontfamily=FONT_MONO, zorder=5)
            ax.text(px + 2.7, py + 25.5, "3.20 L / flush", color=TEXT_2, fontsize=9.8, fontweight="bold", zorder=5)

            chip_block(ax, px + 1.7, py + 15.0, pw - 3.4, 7.4, fc=BLOCK, ec=YELLOW, pad_col=None, lw=1.0, r=0.5, zorder=4)
            ax.text(px + 2.7, py + 20.2, "AFTER (FLUSHIT T_OPEN)", color=YELLOW, fontsize=6.3, fontfamily=FONT_MONO, zorder=5)
            ax.text(px + 2.7, py + 16.7, "1.40 L / flush", color=IVORY, fontsize=9.8, fontweight="bold", zorder=5)

            ax.text(px + pw / 2, py + 11.2, "Saves 1.80 L / flush (56%)", color=YELLOW, fontsize=7.4, fontweight="bold", ha="center", zorder=5)
            ax.plot([px + 2.6, px + pw - 2.6], [py + 8.3, py + 8.3], color=RIM_2, lw=3.0, zorder=5)
            ax.plot([px + 2.6, px + 11.2], [py + 8.3, py + 8.3], color=YELLOW, lw=3.0, zorder=6)
            ax.add_patch(Circle((px + 11.2, py + 8.3), 0.9, facecolor=IVORY, zorder=7))
            chip_block(ax, px + 2.0, py + 2.4, pw - 4.0, 3.6, fc=IVORY, ec="none", pad_col=None, lw=0, r=1.5, zorder=5)
            ax.text(px + pw / 2, py + 4.2, "RUN TEST CYCLE", color=BOARD_0, fontsize=7.2, fontfamily=FONT_MONO, fontweight="bold", ha="center", va="center", zorder=6)

        elif idx == 2:
            ax.text(px + 2.1, py + 33.2, "WASHROOM BLOCK B", color=IVORY, fontsize=7.5, fontfamily=FONT_MONO, fontweight="bold", zorder=5)
            chip_block(ax, px + 1.7, py + 22.8, pw - 3.4, 8.4, fc=BLOCK_2, ec=YELLOW, pad_col=YELLOW, lw=1.0, r=0.5, pad_sz=0.35, zorder=4)
            ax.text(px + 2.9, py + 28.9, "WATER SAVED (WEEK)", color=TEXT_3, fontsize=6.2, fontfamily=FONT_MONO, zorder=5)
            ax.text(px + 2.9, py + 24.8, "741.6 L", color=YELLOW, fontsize=13.0, fontweight="bold", zorder=5)
            ax.text(px + pw - 2.8, py + 25.2, "412 uses", color=TEXT_2, fontsize=7.0, ha="right", zorder=5)

            for uname, ustat, ucol, uy in [
                ("U-01", "SEALED · 1.4L", IVORY, 17.6),
                ("U-02", "SEALED · 1.4L", IVORY, 12.6),
                ("U-03", "SLOW CLOSE +22%", YELLOW, 7.6),
            ]:
                chip_block(ax, px + 1.7, py + uy, pw - 3.4, 4.1, fc=BLOCK, ec=RIM, pad_col=None, lw=0.8, r=0.4, zorder=4)
                ax.text(px + 2.7, py + uy + 2.0, uname, color=IVORY, fontsize=7.2, fontfamily=FONT_MONO, fontweight="bold", va="center", zorder=5)
                ax.text(px + pw - 2.7, py + uy + 2.0, ustat, color=ucol, fontsize=6.5, fontfamily=FONT_MONO, fontweight="bold", ha="right", va="center", zorder=5)

            ax.text(px + pw / 2, py + 4.3, "412 offline logs pulled via\nBLE in 1.4s (zero Wi-Fi)", color=TEXT_2, fontsize=6.9, ha="center", va="center", zorder=5)

        else:
            ax.text(px + 2.1, py + 33.2, "LEAK CHECK & AI", color=YELLOW, fontsize=7.4, fontfamily=FONT_MONO, fontweight="bold", zorder=5)
            chip_block(ax, px + 1.7, py + 24.0, pw - 3.4, 7.4, fc=BOARD_0, ec=RIM_2, pad_col=None, lw=0.9, r=0.5, zorder=4)
            ax.text(px + 2.7, py + 29.2, "5s Mic Check", color=IVORY, fontsize=6.9, fontweight="bold", zorder=5)
            xs = np.linspace(px + 3.0, px + pw - 3.0, 15)
            heights = [0.9, 1.3, 2.0, 1.4, 0.8, 1.2, 2.5, 1.6, 1.0, 0.7, 1.4, 1.8, 1.1, 0.8, 0.9]
            for bx, bh in zip(xs, heights):
                ax.add_patch(Rectangle((bx, py + 25.2), 0.55, bh, facecolor=YELLOW, zorder=5))
            ax.text(px + pw - 2.6, py + 29.2, "SEALED", color=YELLOW, fontsize=6.5, fontfamily=FONT_MONO, fontweight="bold", ha="right", zorder=5)

            chip_block(ax, px + 1.7, py + 7.8, pw - 3.4, 14.6, fc=BLOCK, ec=RIM_2, pad_col=PAD, lw=0.9, r=0.5, pad_sz=0.35, zorder=4)
            ax.text(px + 2.8, py + 20.2, "ON-DEVICE LLM BRIEF", color=YELLOW, fontsize=6.3, fontfamily=FONT_MONO, fontweight="bold", zorder=5)
            ax.text(px + 2.8, py + 17.8,
                    "Block B saved 741.6 L\n(56% below 3.2 L).\n\nFlag: Inspect U-03\nseal within 3 days.",
                    color=TEXT_2, fontsize=6.9, va="top", zorder=5)

            chip_block(ax, px + 2.0, py + 2.4, pw - 4.0, 3.6, fc=BOARD_0, ec=YELLOW, pad_col=None, lw=1.1, r=1.5, zorder=4)
            ax.text(px + pw / 2, py + 4.2, "VOICE  ASK (EN / HI)", color=YELLOW, fontsize=7.0, fontfamily=FONT_MONO, fontweight="bold", ha="center", va="center", zorder=5)

        if idx < 3:
            arrow(ax, px + pw + 0.5, 21.5, px + pw + 3.6, 21.5, color=YELLOW, lw=1.9, zorder=6)

    fig.savefig(os.path.join(OUT_DIR, "diag_mobile_flow.png"), dpi=300, facecolor=BOARD_1)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 4. WATER SAVED COMPARISON CHART (Slide 7 — Timberwolf Stone Paper)
# ---------------------------------------------------------------------------
def make_water_savings_chart():
    fig = plt.figure(figsize=(6.0, 4.7), dpi=300, facecolor=STONE_PAPER)
    ax = fig.add_axes([0.14, 0.22, 0.81, 0.62], facecolor=STONE_PAPER)

    labels = ["Timed Flusher\n(empty cycles)", "Classic Manual\n(3.2 L / use)", "Flushit Retrofit\n(1.4 L / use)"]
    monthly_liters = [28800, 19200, 8400]
    colors = ["#9E9C96", "#4A4945", YELLOW]

    bars = ax.bar(labels, monthly_liters, width=0.46, color=colors, edgecolor=STONE_INK, linewidth=0.8, zorder=3)
    ax.grid(axis="y", color=STONE_RIM, linestyle="--", linewidth=0.8, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(STONE_RIM_2)
    ax.spines["bottom"].set_color(STONE_RIM_2)
    ax.set_xlim(-0.5, 2.65)
    ax.set_ylim(0, 34500)
    ax.set_ylabel("Monthly Water Used (Liters)", color=STONE_INK_2, fontsize=8.8, fontweight="bold")
    ax.tick_params(axis="x", labelsize=8.1, colors=STONE_INK)
    ax.tick_params(axis="y", labelsize=8.1, colors=STONE_INK_3)

    for idx_b, (bar, val) in enumerate(zip(bars, monthly_liters)):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 650, f"{val:,} L",
                ha="center", va="bottom", fontsize=9.0, fontweight="bold", fontfamily=FONT_MONO,
                color=STONE_MARK if idx_b == 2 else STONE_INK)

    ax.plot([1.23, 2.38], [19200, 19200], color=STONE_INK, ls=":", lw=1.4, zorder=2)
    ax.plot([2.23, 2.38], [8400, 8400], color=STONE_INK, ls=":", lw=1.4, zorder=2)
    ax.annotate("", xy=(2.36, 19200), xytext=(2.36, 8400),
                arrowprops=dict(arrowstyle="<->", color=STONE_INK, lw=2.0))
    ax.text(1.70, 24600, "10,800 L saved / mo\nvs. Manual (56% less)\n\n20,400 L saved / mo\nvs. Timed (71% less)",
            fontsize=8.0, fontweight="bold", fontfamily=FONT_MONO, color=STONE_INK, ha="center",
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#F6ECCB", edgecolor=STONE_MARK, lw=1.1))

    fig.text(0.14, 0.915, "MONTHLY WATER USE (10-URINAL SITE)",
             fontsize=11.0, color=STONE_INK, fontfamily=FONT_WIDE)
    fig.text(0.14, 0.868, "Modeled at 200 total visits/day across 10 urinals (30 days)",
             fontsize=7.9, color=STONE_INK_3)
    fig.text(0.14, 0.035,
             "Basis: Timed = 96 L/day/unit empty cycles;\nManual = 3.2 L/visit; Flushit = 1.4 L/visit.",
             fontsize=7.1, fontfamily=FONT_MONO, color=STONE_INK_3)

    fig.savefig(os.path.join(OUT_DIR, "diag_water_savings.png"), dpi=300, facecolor=STONE_PAPER)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 5. PAYBACK & UNIT ECONOMICS CHART (Slide 9 — Obsidian Board)
# ---------------------------------------------------------------------------
def make_economics_chart():
    fig = plt.figure(figsize=(6.0, 4.7), dpi=300, facecolor=BLOCK)
    ax = fig.add_axes([0.15, 0.19, 0.79, 0.64], facecolor=BLOCK)

    months = np.arange(0, 13)
    kit_cost = np.full_like(months, 35000, dtype=float)
    cum_savings = months * 5500.0

    ax.plot(months, kit_cost / 1000.0, color=TEXT_3, lw=2.0, ls="--", label="10-Unit Retrofit CapEx (~₹35k)")
    ax.plot(months, cum_savings / 1000.0, color=YELLOW, lw=2.8, label="Cumulative Water + Maint. Savings")
    ax.fill_between(months, kit_cost / 1000.0, cum_savings / 1000.0,
                    where=(cum_savings >= kit_cost), color=YELLOW, alpha=0.16)

    be_m = 35000 / 5500
    ax.scatter([be_m], [35.0], color=IVORY, edgecolor=YELLOW, linewidth=2.2, s=85, zorder=6)
    ax.annotate("PAYBACK\n~6.4 MONTHS", xy=(be_m, 35.0), xytext=(7.2, 20.5),
                color=YELLOW, fontsize=8.4, fontweight="bold", fontfamily=FONT_MONO,
                arrowprops=dict(arrowstyle="->", color=YELLOW, lw=1.6))

    ax.grid(color=RIM, linestyle="--", linewidth=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(RIM_2)
    ax.spines["bottom"].set_color(RIM_2)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 72)
    ax.set_xlabel("Months After Retrofit", color=TEXT_3, fontsize=8.6, fontweight="bold")
    ax.set_ylabel("₹ Thousands (INR)", color=TEXT_3, fontsize=8.6, fontweight="bold")
    ax.tick_params(colors=TEXT_3, labelsize=8.1)
    ax.legend(loc="upper left", frameon=False, fontsize=7.9, labelcolor=IVORY)

    fig.text(0.15, 0.91, "10-URINAL PAYBACK CURVE",
             fontsize=11.0, color=IVORY, fontfamily=FONT_WIDE)
    fig.text(0.15, 0.86, "Target ~₹3,500/unit vs. ₹12k–₹25k wall-break sensor systems",
             fontsize=7.7, color=TEXT_3)

    fig.savefig(os.path.join(OUT_DIR, "diag_economics.png"), dpi=300, facecolor=BLOCK)
    plt.close(fig)


if __name__ == "__main__":
    make_architecture_diagram()
    make_mechanism_diagram()
    make_mobile_flow_diagram()
    make_water_savings_chart()
    make_economics_chart()
    print("Regenerated all 5 iQOO Builders Cup style diagrams cleanly.")

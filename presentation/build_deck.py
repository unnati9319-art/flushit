import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from PIL import Image

BASE_DIR = "/home/unnati/Work/flushit/presentation"
ASSETS = os.path.join(BASE_DIR, "assets")
OUT_PPTX = os.path.join(BASE_DIR, "Flushit_iQOO_Builders_Cup_Deck.pptx")

# Colors
C_DARK = RGBColor(0x07, 0x11, 0x1F)
C_DARK_ALT = RGBColor(0x0D, 0x1C, 0x30)
C_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_INK = RGBColor(0x0F, 0x17, 0x2A)
C_SLATE = RGBColor(0x47, 0x55, 0x69)
C_MUTED = RGBColor(0x94, 0xA3, 0xB8)
C_CYAN = RGBColor(0x22, 0xD3, 0xEE)
C_BLUE = RGBColor(0x02, 0x84, 0xC7)
C_BLUE_LT = RGBColor(0x38, 0xBD, 0xF8)
C_EMERALD = RGBColor(0x10, 0xB9, 0x81)
C_EMERALD_DK = RGBColor(0x04, 0x78, 0x57)
C_CORAL = RGBColor(0xFB, 0x71, 0x85)
C_CORAL_DK = RGBColor(0xE1, 0x1D, 0x48)
C_AMBER = RGBColor(0xF5, 0x9E, 0x0B)
C_PURPLE = RGBColor(0xA7, 0x8B, 0xFA)
C_LINE_DARK = RGBColor(0x1E, 0x3A, 0x5F)
C_LINE_LIGHT = RGBColor(0xCB, 0xD5, 0xE1)

FONT_MAIN = "Noto Sans"
FONT_MONO = "JetBrainsMono NF"

W = Inches(13.333)
H = Inches(7.5)


def disable_shadow(shape):
    shape.shadow.inherit = False
    spPr = shape._element.spPr
    for child in list(spPr):
        if child.tag.endswith("effectLst"):
            spPr.remove(child)
    spPr.append(parse_xml(f"<a:effectLst {nsdecls('a')}/>"))


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color, line_color=None, line_pt=0):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color and line_pt > 0:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_pt)
    else:
        shape.line.fill.background()
    disable_shadow(shape)
    return shape


def add_circle(slide, cx, cy, r, fill_color, line_color=None, line_pt=0):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(cx - r), Inches(cy - r), Inches(2 * r), Inches(2 * r)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color and line_pt > 0:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_pt)
    else:
        shape.line.fill.background()
    disable_shadow(shape)
    return shape


def add_text(
    slide, x, y, w, h, text, size=14, color=C_INK, bold=False, italic=False,
    font=FONT_MAIN, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.18
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor

    lines = text.split("\n")
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        run = p.add_run()
        run.text = line
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = color
    return tb


def add_rich_line(slide, x, y, w, h, spans, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.15):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    for sp in spans:
        txt, sz, col, bld = sp[0], sp[1], sp[2], sp[3]
        fnt = sp[4] if len(sp) > 4 else FONT_MAIN
        r = p.add_run()
        r.text = txt
        r.font.name = fnt
        r.font.size = Pt(sz)
        r.font.color.rgb = col
        r.font.bold = bld
    return tb


def add_picture_cover(slide, img_path, x, y, box_w, box_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio_img = iw / ih
    ratio_box = box_w / box_h
    if ratio_img > ratio_box:
        w = box_w
        h = box_w / ratio_img
        px = x
        py = y + (box_h - h) / 2
    else:
        h = box_h
        w = box_h * ratio_img
        px = x + (box_w - w) / 2
        py = y
    slide.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(w), height=Inches(h))


def add_picture_fill(slide, img_path, x, y, box_w, box_h, crop_align="center"):
    with Image.open(img_path) as im:
        iw, ih = im.size
    target_ratio = box_w / box_h
    img_ratio = iw / ih
    pic = slide.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(box_w), height=Inches(box_h))
    if img_ratio > target_ratio:
        keep_frac = target_ratio / img_ratio
        crop_total = 1.0 - keep_frac
        if crop_align == "right":
            pic.crop_left = crop_total * 0.85
            pic.crop_right = crop_total * 0.15
        elif crop_align == "left":
            pic.crop_left = crop_total * 0.15
            pic.crop_right = crop_total * 0.85
        else:
            pic.crop_left = crop_total / 2
            pic.crop_right = crop_total / 2
    elif img_ratio < target_ratio:
        keep_frac = img_ratio / target_ratio
        crop_total = 1.0 - keep_frac
        pic.crop_top = crop_total / 2
        pic.crop_bottom = crop_total / 2
    return pic


def add_slide_header(slide, kicker, title, dark=True, page_num=""):
    accent = C_CYAN if dark else C_BLUE
    title_col = C_WHITE if dark else C_INK
    line_col = C_LINE_DARK if dark else C_LINE_LIGHT
    muted_col = C_MUTED if dark else C_SLATE

    add_text(slide, 0.48, 0.24, 10.6, 0.28, kicker.upper(), size=10.5, color=accent, bold=True, font=FONT_MONO)
    add_text(slide, 0.48, 0.50, 12.37, 0.48, title, size=22.5, color=title_col, bold=True)
    if page_num:
        add_text(slide, 11.9, 0.24, 0.95, 0.28, page_num, size=10.5, color=muted_col, bold=True,
                 font=FONT_MONO, align=PP_ALIGN.RIGHT)
    add_rect(slide, 0.48, 1.03, 12.37, 0.018, line_col)


def build():
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: FULL-BLEED COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_DARK)
    add_picture_fill(s1, os.path.join(ASSETS, "hero_flushit.jpg"), 0, 0, 13.333, 7.5)

    add_rect(s1, 0.58, 0.58, 0.55, 0.06, C_CYAN)
    add_text(s1, 1.25, 0.46, 6.8, 0.32,
             "iQOO BUILDERS CUP 2026  ·  SMART LIVING TRACK",
             size=11.5, color=C_CYAN, bold=True, font=FONT_MONO)

    add_text(s1, 0.58, 1.25, 6.6, 1.15, "Flushit", size=60, color=C_WHITE, bold=True)
    add_text(s1, 0.58, 2.48, 6.6, 0.95,
             "External Retrofit Smart Urinal Flush\n& On-Device AI Water Intelligence",
             size=23, color=C_BLUE_LT, bold=True, line_spacing=1.2)

    add_text(s1, 0.58, 3.65, 6.3, 1.35,
             "Clamps onto any existing urinal valve from the outside—zero wall tearing or plumbing replacement. Powered by presence sensing, motorized valve control, and an iQOO 16 AI mobile co-pilot that verifies every liter saved.",
             size=13.5, color=C_MUTED, line_spacing=1.35)

    add_rect(s1, 0.58, 5.55, 6.9, 0.015, C_LINE_DARK)
    hero_stats = [
        ("< 10 min", "External clamp install\nZero plumbing cuts", C_CYAN, 0.58),
        ("56% – 71%", "Water reduction vs.\nmanual & timed flushes", C_EMERALD, 2.38),
        ("Offline AI", "Camera calibration &\nacoustic leak checks", C_BLUE_LT, 4.35),
    ]
    for big_v, cap_v, col_v, sx in hero_stats:
        add_text(s1, sx, 5.75, 1.75, 0.45, big_v, size=20, color=col_v, bold=True, font=FONT_MONO)
        add_text(s1, sx, 6.24, 1.85, 0.55, cap_v, size=10.5, color=C_MUTED, line_spacing=1.18)

    add_text(s1, 0.58, 6.95, 7.2, 0.30,
             "github.com/unnati9319-art/flushit   ·   Startup & Hackathon Deck",
             size=10.5, color=C_MUTED, font=FONT_MONO)

    # =========================================================================
    # SLIDE 2: THE PROBLEM (FULL-BLEED PHOTO + OPEN EDITORIAL STATS)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, C_LIGHT)
    add_picture_fill(s2, os.path.join(ASSETS, "commercial_urinals.jpg"), 7.83, 0, 5.503, 7.5, crop_align="left")
    add_rect(s2, 7.83, 6.25, 5.503, 1.25, C_DARK)
    add_text(s2, 8.10, 6.38, 4.95, 1.0,
             "Commercial restrooms across malls, campuses, offices & railways waste millions of liters yearly to blind timers, manual over-flushes, and undetected valve leaks.",
             size=11.0, color=C_WHITE, line_spacing=1.25)

    add_text(s2, 0.52, 0.30, 6.8, 0.28, "01 · THE PROBLEM", size=11, color=C_BLUE, bold=True, font=FONT_MONO)
    add_text(s2, 0.52, 0.58, 7.0, 0.85,
             "Commercial Urinals Waste Water—\nAnd Automation Costs Too Much to Retrofit",
             size=23, color=C_INK, bold=True, line_spacing=1.12)
    add_rect(s2, 0.52, 1.52, 6.9, 0.02, C_LINE_LIGHT)

    add_text(s2, 0.52, 1.66, 3.0, 0.65, "100+ L/day", size=34, color=C_CORAL_DK, bold=True, font=FONT_MONO)
    add_text(s2, 3.55, 1.75, 3.85, 0.55,
             "wasted per urinal by blind timed flushers\nthat cycle every 10–15 min even when empty",
             size=11.5, color=C_SLATE, bold=True, line_spacing=1.2)
    add_rect(s2, 0.52, 2.48, 6.9, 0.015, C_LINE_LIGHT)

    problems = [
        ("01", "Manual Valves Over-Flush & Stick", C_CORAL_DK,
         "Push/lever valves dump 3.0–4.0 L per use, often stick partially open, or go unflushed—triggering odor complaints and frequent water hose-downs."),
        ("02", "Existing Smart Retrofits Require Wall-Breaking", C_AMBER,
         "Replacing legacy plumbing with concealed sensor flushometers costs ₹12,000–₹25,000+ per urinal in hardware, masonry, plumbing labor, and restroom shutdowns."),
        ("03", "Zero Visibility Into Leaks or Savings", C_BLUE,
         "Facility teams cannot hear slow valve-seat leaks or prove ROI—no non-invasive system logs exact water used without cutting pipes for inline flow meters."),
    ]
    py = 2.68
    for num, p_title, p_col, p_desc in problems:
        add_text(s2, 0.52, py, 0.55, 0.45, num, size=18, color=p_col, bold=True, font=FONT_MONO)
        add_text(s2, 1.15, py, 6.25, 0.34, p_title, size=14.5, color=C_INK, bold=True)
        add_text(s2, 1.15, py + 0.34, 6.25, 0.72, p_desc, size=11.3, color=C_SLATE, line_spacing=1.22)
        if num != "03":
            add_rect(s2, 0.52, py + 1.16, 6.9, 0.012, C_LINE_LIGHT)
        py += 1.32

    add_rect(s2, 0.52, 6.62, 6.9, 0.62, C_DARK)
    add_text(s2, 0.72, 6.68, 6.5, 0.50,
             "Gap: Buildings want automated hygiene + water savings without replacing pipes.",
             size=11.6, color=C_CYAN, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # SLIDE 3: THE FLUSHIT SOLUTION (PHOTO LEFT + OPEN 3-PILLAR STORY RIGHT)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, C_DARK)
    add_slide_header(s3, "02 · The Flushit Solution",
                     "External Clamp-On Hardware + iQOO 16 On-Device AI Co-Pilot", dark=True, page_num="03 / 10")

    add_picture_fill(s3, os.path.join(ASSETS, "phone_scan_valve.jpg"), 0.48, 1.24, 5.55, 5.05)
    add_rect(s3, 0.48, 6.29, 5.55, 0.85, C_DARK_ALT)
    add_text(s3, 0.68, 6.38, 5.15, 0.68,
             "Phone camera scans the existing valve; the Flushit pod clamps outside the pipe—leaving wall and internal plumbing 100% untouched.",
             size=11.0, color=C_CYAN, line_spacing=1.2)

    pillars = [
        ("PILLAR 01 · EXTERNAL HARDWARE", "Mounts Outside in Under 10 Minutes", C_CYAN,
         "Universal clamp collar + motorized cam/gear arm attaches directly onto existing manual lever, push-button, or rotary urinal valves. Zero wall cutting, zero plumbing shutdown, and manual override stays usable."),
        ("PILLAR 02 · PRESENCE & EXACT VALVE CONTROL", "Senses Departure, Controls Flush Open Time", C_EMERALD,
         "Time-of-Flight (ToF) laser sensing ignores quick hallway walk-bys (<3s) and triggers one calibrated flush after departure. Controls exact T_open (e.g., 2.2s = 1.4 L instead of 3.2 L classic discharge)."),
        ("PILLAR 03 · MOBILE & ON-DEVICE AI BRAIN", "Phone Does Setup, Leak Audio AI & Water Math", C_BLUE_LT,
         "iQOO 16 camera identifies valve type and bracket tilt for instant BLE calibration. Walk-by BLE sync pulls offline flush logs, phone mic catches silent seal leaks, and an on-device LLM briefs staff."),
    ]
    ry = 1.24
    for tag, phead, pcol, pbody in pillars:
        add_rect(s3, 6.32, ry + 0.05, 0.06, 1.55, pcol)
        add_text(s3, 6.55, ry, 6.3, 0.25, tag, size=10.0, color=pcol, bold=True, font=FONT_MONO)
        add_text(s3, 6.55, ry + 0.26, 6.3, 0.36, phead, size=16.0, color=C_WHITE, bold=True)
        add_text(s3, 6.55, ry + 0.64, 6.3, 1.00, pbody, size=11.6, color=C_MUTED, line_spacing=1.25)
        if tag != pillars[-1][0]:
            add_rect(s3, 6.32, ry + 1.80, 6.5, 0.014, C_LINE_DARK)
        ry += 1.98

    # =========================================================================
    # SLIDE 4: DEDICATED ARCHITECTURE SLIDE (SOLELY SYSTEM + MOBILE ARCHITECTURE)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, C_DARK)
    add_slide_header(s4, "03 · System Architecture (Hardware + Wireless Bus + Mobile AI)",
                     "End-to-End Flushit Architecture: Edge Actuation Meets On-Device AI", dark=True, page_num="04 / 10")

    add_picture_cover(s4, os.path.join(ASSETS, "diag_architecture.png"), 0.35, 1.12, 12.63, 5.70)

    add_rect(s4, 0.48, 6.86, 12.37, 0.44, C_DARK_ALT)
    add_text(s4, 0.68, 6.91, 12.0, 0.34,
             "Architecture Principle:  Edge unit operates autonomously 24/7 offline  |  Phone acts as Camera Calibrator, BLE Data Mule, Acoustic Leak Detector & AI Copilot",
             size=11.0, color=C_CYAN, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # SLIDE 5: MECHANISM & ENGINEERING FUNDAMENTALS
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, C_LIGHT)
    add_slide_header(s5, "04 · Mechanism & Physics Fundamentals",
                     "External Mechanical Coupling, Fail-Safe Valve Control & Sensing", dark=False, page_num="05 / 10")

    add_picture_cover(s5, os.path.join(ASSETS, "diag_mechanism_fundamentals.png"), 0.35, 1.14, 12.63, 5.62)

    add_rect(s5, 0.48, 6.84, 12.37, 0.48, C_INK)
    add_rich_line(s5, 0.62, 6.89, 12.1, 0.38, [
        ("LAW: ", 9.8, C_CYAN, True, FONT_MONO),
        ("Water V = Q × T_open", 10.5, C_WHITE, True, FONT_MAIN),
        ("   |   ", 10.0, C_SLATE, False, FONT_MAIN),
        ("Jam Sense: ", 9.8, C_AMBER, True, FONT_MONO),
        ("INA219 current spike or close > +20%", 10.2, C_WHITE, False, FONT_MAIN),
        ("   |   ", 10.0, C_SLATE, False, FONT_MAIN),
        ("Fail-Safe: ", 9.8, C_EMERALD, True, FONT_MONO),
        ("Spring return closes on power loss", 10.2, C_WHITE, False, FONT_MAIN),
    ], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # SLIDE 6: HOW THE MOBILE APP WORKS (4-STEP WORKFLOW)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, C_LIGHT)
    add_slide_header(s6, "05 · Mobile App Workflow (Android / iQOO 16)",
                     "From 30-Second Camera Calibration to Offline Walk-By Sync & AI Alerts", dark=False, page_num="06 / 10")

    add_picture_cover(s6, os.path.join(ASSETS, "diag_mobile_flow.png"), 0.35, 1.14, 12.63, 5.62)

    add_rect(s6, 0.48, 6.84, 12.37, 0.48, C_DARK)
    add_text(s6, 0.65, 6.90, 12.0, 0.36,
             "Why Offline-First BLE Matters:  Commercial restrooms & basements rarely have reliable Wi-Fi. Any supervisor walking past syncs weeks of flush logs in <2s.",
             size=11.0, color=C_WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # SLIDE 7: WATER-SAVED MATH & SUMMARISATION (BEFORE vs AFTER + CHART)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, C_WHITE)
    add_slide_header(s7, "06 · Water-Saved Proof & AI Summarisation",
                     "Before-vs-After Commissioning & Deterministic Savings Engine", dark=False, page_num="07 / 10")

    add_rect(s7, 0.72, 1.48, 0.04, 4.95, C_LINE_LIGHT)
    steps_math = [
        ("1", "Measure Classic Baseline (Before)", C_CORAL_DK,
         "Installer triggers 1 classic flush into a marked container (or logs timed-system L/hr) in the app → saves V_classic (e.g., 3.2 L/flush)."),
        ("2", "Calibrate Flushit Volume (After)", C_BLUE,
         "After clamping Flushit, app sets valve angle & flush open time T_open over BLE; installer measures 1 test flush → saves V_flushit = Q × T_open (e.g., 1.4 L)."),
        ("3", "Count Every Real Flush Offline", C_EMERALD_DK,
         "ESP32 logs each presence-verified flush (N), exact T_open, and slow-close warnings to onboard flash—plus eliminates blind empty-room timer flushes."),
        ("4", "Deterministic Math -> On-Device LLM Brief", C_INK,
         "App SQLite computes exact ΔV = Σ(V_classic − V_flushit) & INR saved (zero LLM guessing), then Gemma LLM turns that verified JSON into a plain summary."),
    ]
    sy = 1.32
    for idx_s, stitle, scol, sdesc in steps_math:
        add_circle(s7, 0.74, sy + 0.22, 0.19, scol)
        add_text(s7, 0.55, sy + 0.06, 0.38, 0.32, idx_s, size=11, color=C_WHITE, bold=True,
                 font=FONT_MONO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        add_text(s7, 1.12, sy + 0.02, 5.45, 0.32, stitle, size=14.0, color=C_INK, bold=True)
        add_text(s7, 1.12, sy + 0.34, 5.45, 0.88, sdesc, size=11.0, color=C_SLATE, line_spacing=1.2)
        sy += 1.38

    add_rect(s7, 0.52, 6.72, 6.10, 0.52, C_DARK)
    add_text(s7, 0.65, 6.78, 5.85, 0.40,
             "Saved = N × (V_classic − Q×T_open) + Eliminated Timer Waste",
             size=10.0, color=C_CYAN, bold=True, font=FONT_MONO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    add_picture_cover(s7, os.path.join(ASSETS, "diag_water_savings.png"), 6.78, 1.16, 6.15, 5.45)
    add_rect(s7, 6.85, 6.72, 6.00, 0.52, RGBColor(0xEC, 0xFD, 0xF5))
    add_text(s7, 7.00, 6.78, 5.70, 0.40,
             "Result: App shows Liters Saved, % Reduction, INR Saved & Unit Health per urinal.",
             size=10.5, color=C_EMERALD_DK, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # SLIDE 8: iQOO BUILDERS CUP & HACKTRACKER ALIGNMENT (OPEN EDITORIAL ROWS)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, C_DARK)
    add_slide_header(s8, "07 · Hackathon Fit · iQOO Builders Cup (Smart Living)",
                     "iQOO 16 Centrality: Built to Maximize 60/100 On-Device Final Points", dark=True, page_num="08 / 10")

    add_text(s8, 0.52, 1.28, 4.3, 0.35, "NOT A DUMB REMOTE APP", size=11, color=C_AMBER, bold=True, font=FONT_MONO)
    add_text(s8, 0.52, 1.62, 4.3, 0.85,
             "Real NPU, Camera, Mic &\nHardware-in-the-Loop", size=22, color=C_WHITE, bold=True, line_spacing=1.15)
    add_text(s8, 0.52, 2.58, 4.3, 1.95,
             "60 of 100 Finale points are scored on what executes natively on the iQOO 16—monitored by HackTracker across CPU, GPU/NPU, RAM, battery, thermal load, phone sensors, and AI agent steps.\n\nFlushit pushes real on-device AI work onto the phone so low-cost retrofit nodes stay cheap in every washroom.",
             size=11.8, color=C_MUTED, line_spacing=1.3)

    add_rect(s8, 0.52, 4.78, 4.3, 0.015, C_LINE_DARK)
    add_text(s8, 0.52, 4.92, 4.3, 0.28, "FINAL SCORING TARGETS", size=10, color=C_CYAN, bold=True, font=FONT_MONO)
    score_lines = [
        ("60 / 100", "On-Phone Execution (Build 30 + AI 20 + HackTracker 10)", C_CYAN),
        ("30 / 100", "Innovation & Smart Living Fit (15) + Business Viability (15)", C_EMERALD),
        ("10 / 100", "Live Hardware + iQOO 16 Jury Pitch", C_BLUE_LT),
    ]
    sly = 5.26
    for spts, slabel, scol in score_lines:
        add_text(s8, 0.52, sly, 1.05, 0.35, spts, size=13, color=scol, bold=True, font=FONT_MONO)
        add_text(s8, 1.62, sly + 0.02, 3.25, 0.45, slabel, size=10.3, color=C_WHITE, line_spacing=1.15)
        sly += 0.56

    # Right column: 4 clean open editorial rows separated by hairlines (NO box clutter)
    caps = [
        ("01  CameraX + NPU Vision AI", "Valve Classifier & Pose", C_CYAN,
         "Runs quantized TFLite/LiteRT model on GPU/NPU delegate to detect valve type + fiducial tilt angle and auto-generate motor stroke parameters."),
        ("02  Phone Mic + DSP Acoustic ML", "Silent Seal Leak Audio ML", C_CORAL,
         "Captures 5s restroom audio via AudioRecord, runs FFT spectral analysis (2–6 kHz water hiss), and flags concealed seat leaks ESP32 cannot sense."),
        ("03  On-Device LLM (Gemma / MediaPipe)", "Offline Briefs & Voice Q&A", C_PURPLE,
         "Runs locally on iQOO 16 with zero internet dependency in basements; converts SQLite savings JSON into English/Hindi spoken & text actions."),
        ("04  BLE 5.0 + Live Valve Rig", "HackTracker-Tuned Runtime", C_EMERALD,
         "Event-driven BLE GATT keeps CPU/battery lean during idle and bursts cleanly during Camera AI + live physical actuation demo on Bengaluru stage."),
    ]
    cy = 1.28
    for idx_c, (ctitle, csub, ccol, cbody) in enumerate(caps):
        add_rect(s8, 5.15, cy + 0.08, 0.07, 1.15, ccol)
        add_text(s8, 5.40, cy + 0.04, 4.3, 0.32, ctitle, size=14.0, color=C_WHITE, bold=True)
        add_text(s8, 9.75, cy + 0.06, 3.10, 0.28, csub, size=10.0, color=ccol, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT)
        add_text(s8, 5.40, cy + 0.42, 7.45, 0.80, cbody, size=11.4, color=C_MUTED, line_spacing=1.24)
        if idx_c < 3:
            add_rect(s8, 5.15, cy + 1.38, 7.70, 0.014, C_LINE_DARK)
        cy += 1.50

    # =========================================================================
    # SLIDE 9: STARTUP BUSINESS MODEL & UNIT ECONOMICS
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, C_DARK)
    add_slide_header(s9, "08 · Startup Viability & Unit Economics",
                     "B2B Unit Economics: Low Retrofit CapEx & ~6.4-Month Payback", dark=True, page_num="09 / 10")

    kpis = [
        ("~₹3,500", "Target unit kit vs.\n₹12k–₹25k wall-break", C_CYAN, 0.52),
        ("< 10 min", "Install time per urinal\nZero downtime", C_EMERALD, 2.55),
        ("~6.4 mo", "Estimated payback on\n10-urinal site", C_AMBER, 4.55),
    ]
    for kv, kl, kc, kx in kpis:
        add_text(s9, kx, 1.28, 1.9, 0.48, kv, size=23, color=kc, bold=True, font=FONT_MONO)
        add_text(s9, kx, 1.78, 1.9, 0.50, kl, size=10.3, color=C_MUTED, line_spacing=1.18)

    add_rect(s9, 0.52, 2.45, 5.95, 0.015, C_LINE_DARK)

    add_text(s9, 0.52, 2.60, 5.95, 0.30, "HIGH-URGENCY B2B CUSTOMERS", size=11, color=C_CYAN, bold=True, font=FONT_MONO)
    add_text(s9, 0.52, 2.94, 5.95, 1.25,
             "•  IT Parks, Corporate Campuses & Co-Working Spaces\n•  Shopping Malls, Airports, Metro & Railway Stations\n•  Universities, Schools, Hospitals & Stadiums\n    (Facilities paying high commercial/tanker water rates + ESG goals)",
             size=11.8, color=C_WHITE, line_spacing=1.35)

    add_rect(s9, 0.52, 4.35, 5.95, 0.015, C_LINE_DARK)

    add_text(s9, 0.52, 4.50, 5.95, 0.30, "DUAL HARDWARE + SAAS REVENUE MODEL", size=11, color=C_EMERALD, bold=True, font=FONT_MONO)
    add_text(s9, 0.52, 4.84, 5.95, 1.50,
             "1. Retrofit Hardware Kit Margin:  Universal external pod (ESP32 + ToF + motorized actuator + modular clamp) sold per urinal.\n2. Facility Analytics SaaS (Optional Fleet Tier):  Multi-building water-saved dashboards, leak alerts, & automated Green Building / ESG PDF audits.",
             size=11.5, color=C_MUTED, line_spacing=1.3)

    add_rect(s9, 0.52, 6.52, 5.95, 0.58, C_DARK_ALT)
    add_text(s9, 0.70, 6.58, 5.60, 0.46,
             "Defensibility: Modular external clamps + valve-calibration dataset + zero-downtime B2B install.",
             size=10.6, color=C_BLUE_LT, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    add_picture_cover(s9, os.path.join(ASSETS, "diag_economics.png"), 6.65, 1.24, 6.25, 5.15)
    add_text(s9, 6.80, 6.50, 5.95, 0.60,
             "Modeled on 10 urinals saving ~₹5,500/mo combined commercial water tariff/tanker costs & valve maintenance overhead.",
             size=10.0, color=C_MUTED, line_spacing=1.2)

    # =========================================================================
    # SLIDE 10: EXECUTION ROADMAP & LIVE PROTOTYPE PLAN
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, C_DARK)
    add_slide_header(s10, "09 · Execution Roadmap & Prototype Plan",
                     "Execution Roadmap: Tonight's Round 1 to Bengaluru Finale & Pilot", dark=True, page_num="10 / 10")

    add_rect(s10, 0.90, 2.02, 11.40, 0.04, C_LINE_DARK)
    milestones = [
        ("ROUND 1 · DEC 15", "Idea & Architecture", C_CYAN, 0.52,
         "Submit Smart Living proposal + public GitHub repo (flushit) + architecture & ROI deck before 23:59 IST."),
        ("ROUND 2 · DEC 16–20", "Working Rig + APK", C_BLUE_LT, 3.65,
         "Assemble ESP32 + VL53L0X ToF + high-torque servo on demo valve rig; ship Kotlin BLE + Camera AI + Audio leak APK + 2-min video."),
        ("FINALE · DEC 26–27", "30h on iQOO 16 (BLR)", C_EMERALD, 6.78,
         "Port & tune NPU vision + Gemma local copilot natively on loaned iQOO 16; run live physical valve rig + HackTracker demo."),
        ("POST-CUP · Q1 2027", "Campus Pilot & IP", C_AMBER, 9.91,
         "File provisional mechanical clamp patent; deploy 10-urinal campus/office pilot to validate real 60-day water reduction."),
    ]
    for mdate, mtitle, mcol, mx, mdesc in milestones:
        add_circle(s10, mx + 0.38, 2.04, 0.14, mcol)
        add_text(s10, mx, 1.32, 2.95, 0.28, mdate, size=10.0, color=mcol, bold=True, font=FONT_MONO)
        add_text(s10, mx, 1.58, 2.95, 0.34, mtitle, size=14.0, color=C_WHITE, bold=True)
        add_text(s10, mx, 2.32, 2.92, 1.45, mdesc, size=11.0, color=C_MUTED, line_spacing=1.25)

    add_rect(s10, 0.52, 4.05, 12.30, 0.02, C_LINE_DARK)

    add_text(s10, 0.52, 4.25, 6.0, 0.30, "PORTABLE FINALE BENCH DEMO BOM (DRY & SAFE)", size=11, color=C_CYAN, bold=True, font=FONT_MONO)
    add_text(s10, 0.52, 4.60, 6.0, 1.55,
             "•  ESP32 DevKit (BLE 5.0 + Wi-Fi + Flash logging)\n"
             "•  VL53L0X Time-of-Flight Laser Sensor (30–90 cm stall zone)\n"
             "•  High-Torque Metal-Gear Servo + Universal 3D-Printed Clamp\n"
             "•  INA219 Shunt Current Sensor + Mechanical Endstop Switch\n"
             "•  Visible Brass/PVC Lever Urinal Valve Rig (dry mechanical action)",
             size=11.5, color=C_WHITE, line_spacing=1.32)

    add_text(s10, 6.85, 4.25, 6.0, 0.30, "OPEN REPO & SUBMISSION READINESS", size=11, color=C_EMERALD, bold=True, font=FONT_MONO)
    add_text(s10, 6.85, 4.60, 6.0, 1.55,
             "•  Public Repo:  github.com/unnati9319-art/flushit\n"
             "•  Track:  Smart Living (Connected Devices + Everyday AI)\n"
             "•  Core Differentiation:  Zero plumbing teardown + verified water math\n"
             "•  Mobile Value:  Camera valve ID + offline audio leak AI + BLE log mule\n"
             "•  Ready to build firmware + Kotlin app immediately upon Round 1 pass",
             size=11.5, color=C_WHITE, line_spacing=1.32)

    add_rect(s10, 0.48, 6.48, 12.37, 0.62, C_DARK_ALT)
    add_text(s10, 0.68, 6.54, 8.6, 0.50,
             "Flushit: Turning manual urinals into water-saving smart assets—in 10 minutes.",
             size=12.6, color=C_CYAN, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s10, 9.3, 6.54, 3.35, 0.50,
             "github.com/unnati9319-art/flushit",
             size=11.0, color=C_WHITE, bold=True, font=FONT_MONO, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

    prs.save(OUT_PPTX)
    print("Saved polished presentation:", OUT_PPTX)


if __name__ == "__main__":
    build()

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from PIL import Image

BASE_DIR = "/home/unnati/Work/flushit/presentation"
ASSETS = os.path.join(BASE_DIR, "assets")
OUT_PPTX = os.path.join(BASE_DIR, "Flushit_iQOO_Builders_Cup_Deck.pptx")

# Warm Editorial Palette (Kinfolk / Stripe Press inspired)
C_ALABASTER = RGBColor(0xFA, 0xF8, 0xF5)   # Primary background #FAF8F5
C_LINEN = RGBColor(0xF3, 0xEF, 0xE8)       # Subtle warm bento card fill
C_PAPER = RGBColor(0xFF, 0xFF, 0xFF)       # Crisp paper bento card fill
C_ESPRESSO = RGBColor(0x23, 0x1F, 0x20)    # Primary text #231F20
C_TAUPE = RGBColor(0x6B, 0x64, 0x5E)       # Secondary caption text
C_SAGE = RGBColor(0x5F, 0x7A, 0x61)        # Supporting element sage #5F7A61
C_SAGE_SOFT = RGBColor(0xE9, 0xEF, 0xE9)   # Soft sage wash
C_TERRA = RGBColor(0xD9, 0x6B, 0x43)       # Key metrics & callouts #D96B43
C_TERRA_SOFT = RGBColor(0xFB, 0xF0, 0xEC)  # Soft terracotta wash
C_HAIRLINE = RGBColor(0xDD, 0xD6, 0xCC)    # Thin hairline dividers

FONT_SERIF = "Noto Serif Display"
FONT_SANS = "Noto Sans"

W = Inches(13.333)
H = Inches(7.5)


def disable_shadow(shape):
    shape.shadow.inherit = False
    el = shape._element
    spPr = el.spPr
    for child in list(spPr):
        if child.tag.endswith("effectLst"):
            spPr.remove(child)
    spPr.append(parse_xml(f"<a:effectLst {nsdecls('a')}/>"))
    style = el.find(qn("p:style"))
    if style is not None:
        eff_ref = style.find(qn("a:effectRef"))
        if eff_ref is not None:
            eff_ref.set("idx", "0")


def set_bg(slide, color=C_ALABASTER):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_line(slide, x, y, w, h, color=C_HAIRLINE):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    disable_shadow(shape)
    return shape


def add_bento(slide, x, y, w, h, fill_color=C_PAPER, border_color=C_HAIRLINE, radius=0.04):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.adjustments[0] = radius
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(0.85)
    else:
        shape.line.fill.background()
    disable_shadow(shape)
    return shape


def add_circle(slide, cx, cy, r, fill_color):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(cx - r), Inches(cy - r), Inches(2 * r), Inches(2 * r)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    disable_shadow(shape)
    return shape


def add_text(
    slide, x, y, w, h, text, size=13, color=C_ESPRESSO, bold=False, italic=False,
    font=FONT_SANS, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.28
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


def add_editorial_header(slide, section_label, headline, page_num):
    add_text(slide, 0.72, 0.44, 8.5, 0.25, section_label.upper(),
             size=9.5, color=C_SAGE, bold=True, font=FONT_SANS)
    add_text(slide, 11.4, 0.44, 1.2, 0.25, page_num,
             size=9.5, color=C_TAUPE, font=FONT_SANS, align=PP_ALIGN.RIGHT)
    add_text(slide, 0.72, 0.70, 11.88, 0.52, headline,
             size=21.5, color=C_ESPRESSO, bold=True, font=FONT_SERIF, line_spacing=1.1)
    add_line(slide, 0.72, 1.32, 11.88, 0.012, C_HAIRLINE)


def build():
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: EDITORIAL COVER (SUNLIT ALABASTER + SERIF HERO + AMPLE AIR)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_ALABASTER)
    add_picture_fill(s1, os.path.join(ASSETS, "hero_editorial.jpg"), 0, 0, 13.333, 7.5)

    # Kicker
    add_line(s1, 0.80, 0.88, 0.45, 0.025, C_SAGE)
    add_text(s1, 1.38, 0.76, 6.0, 0.26,
             "FLUSHIT  ·  SMART LIVING  ·  iQOO BUILDERS CUP",
             size=10.0, color=C_SAGE, bold=True)

    # Editorial Display Headline (Serif)
    add_text(s1, 0.80, 1.38, 6.2, 1.80,
             "Cleaner restrooms,\nwithout breaking\na single wall.",
             size=34, color=C_ESPRESSO, bold=True, font=FONT_SERIF, line_spacing=1.10)

    add_text(s1, 0.80, 3.60, 5.65, 1.20,
             "Flushit clips onto existing urinal valves from the outside, saves thousands of liters of water, and turns an everyday phone into a quiet setup and leak-checking companion.",
             size=13.0, color=C_TAUPE, line_spacing=1.42)

    # Two calm key metrics with burnt terracotta ONLY for the numbers
    add_line(s1, 0.80, 5.25, 5.6, 0.012, C_HAIRLINE)
    add_text(s1, 0.80, 5.45, 2.3, 0.48, "< 10 min", size=24, color=C_TERRA, bold=True, font=FONT_SERIF)
    add_text(s1, 0.80, 5.96, 2.4, 0.48, "Clip-on install outside\nthe existing pipe", size=10.5, color=C_TAUPE, line_spacing=1.25)

    add_text(s1, 3.55, 5.45, 2.3, 0.48, "56% – 71%", size=24, color=C_TERRA, bold=True, font=FONT_SERIF)
    add_text(s1, 3.55, 5.96, 2.7, 0.48, "Less water per month than\nmanual or timed valves", size=10.5, color=C_TAUPE, line_spacing=1.25)

    add_text(s1, 0.80, 6.78, 6.2, 0.28,
             "github.com/unnati9319-art/flushit",
             size=10.0, color=C_TAUPE)

    # =========================================================================
    # SLIDE 2: THE HUMAN PROBLEM FIRST (ASYMMETRIC GRID + BENTO CARDS)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, C_ALABASTER)
    add_editorial_header(s2, "01 · Why This Matters", "Public restrooms waste water quietly—and fixes feel disruptive", "02 / 10")

    # Left asymmetric column: Editorial documentary photo + calm caption
    add_picture_fill(s2, os.path.join(ASSETS, "problem_editorial.jpg"), 0.72, 1.62, 5.15, 4.35)
    add_text(s2, 0.72, 6.10, 5.15, 0.65,
             "In malls, offices, colleges, and stations, old flush handles stick open or go un-flushed—leaving caretakers choosing between bad odors and wasted water.",
             size=11.0, color=C_TAUPE, italic=True, line_spacing=1.35)

    # Right asymmetric column: Storytelling prose + 2 subtle rounded bento metric cards
    add_text(s2, 6.32, 1.65, 6.25, 0.34,
             "The trouble hides behind tiled walls",
             size=18, color=C_ESPRESSO, bold=True, font=FONT_SERIF)
    add_text(s2, 6.32, 2.10, 6.25, 1.35,
             "People want clean, hands-free washrooms. Yet most automatic flushers require shutting down water lines, breaking wall tiles, and replacing internal plumbing—so buildings stick with wasteful manual levers or blind timers that flush empty stalls all night.",
             size=12.2, color=C_TAUPE, line_spacing=1.42)

    # Two clean bento cards side-by-side (terracotta reserved strictly for key metrics)
    add_bento(s2, 6.32, 3.68, 2.98, 1.72, fill_color=C_PAPER, border_color=C_HAIRLINE, radius=0.06)
    add_text(s2, 6.56, 3.88, 2.50, 0.50, "100+ L/day", size=24, color=C_TERRA, bold=True, font=FONT_SERIF)
    add_text(s2, 6.56, 4.42, 2.50, 0.80,
             "Wasted per urinal by blind timed valves flushing empty rooms.",
             size=10.8, color=C_TAUPE, line_spacing=1.3)

    add_bento(s2, 9.58, 3.68, 3.00, 1.72, fill_color=C_PAPER, border_color=C_HAIRLINE, radius=0.06)
    add_text(s2, 9.82, 3.88, 2.52, 0.50, "₹12k–₹25k", size=24, color=C_TERRA, bold=True, font=FONT_SERIF)
    add_text(s2, 9.82, 4.42, 2.52, 0.80,
             "Typical per-urinal cost when retrofitting requires wall masonry.",
             size=10.8, color=C_TAUPE, line_spacing=1.3)

    # Quiet bottom bento note (Sage tint)
    add_bento(s2, 6.32, 5.64, 6.26, 1.08, fill_color=C_SAGE_SOFT, border_color=None, radius=0.08)
    add_text(s2, 6.58, 5.80, 5.75, 0.78,
             "And even when a valve drips silently all weekend, facility teams never know until the water tanker bill arrives.",
             size=11.8, color=C_ESPRESSO, bold=False, line_spacing=1.32, anchor=MSO_ANCHOR.MIDDLE)

    # =========================================================================
    # SLIDE 3: INTRODUCING FLUSHIT (ASYMMETRIC PHOTO + 3 CALM BENTO CARDS)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, C_ALABASTER)
    add_editorial_header(s3, "02 · Meet Flushit", "Smart automation from the outside, guided by any Android phone", "03 / 10")

    # Left: Warm editorial phone scan photo
    add_picture_fill(s3, os.path.join(ASSETS, "phone_editorial.jpg"), 0.72, 1.62, 5.15, 4.35)
    add_text(s3, 0.72, 6.10, 5.15, 0.65,
             "Point any Android phone at the existing lever or button. The app identifies the valve and guides a ten-minute clip-on install.",
             size=11.0, color=C_TAUPE, italic=True, line_spacing=1.35)

    # Right: 3 clean rounded bento cards with generous spacing (35%+ total whitespace)
    pillars = [
        ("Clips onto the outside", C_SAGE,
         "A motorized pod clamps directly around the existing flush pipe. Zero tile breaking, zero plumbing teardown, and manual pushing still works."),
        ("Knows when someone leaves", C_SAGE,
         "A gentle laser presence eye waits until a person stands and steps away—never misfiring as someone walks past in the hallway."),
        ("Guided & audited by your phone", C_TERRA,
         "Your phone sets the flush open time, pulls weeks of counts over Bluetooth with no Wi-Fi, listens for drips, and writes clear daily notes."),
    ]
    py = 1.62
    for idx_p, (ptitle, dot_col, pbody) in enumerate(pillars):
        add_bento(s3, 6.28, py, 6.32, 1.54, fill_color=C_PAPER, border_color=C_HAIRLINE, radius=0.06)
        add_circle(s3, 6.62, py + 0.40, 0.10, dot_col)
        add_text(s3, 6.84, py + 0.22, 5.45, 0.36, ptitle, size=15.5, color=C_ESPRESSO, bold=True, font=FONT_SERIF)
        add_text(s3, 6.56, py + 0.64, 5.75, 0.76, pbody, size=11.5, color=C_TAUPE, line_spacing=1.32)
        py += 1.76

    # =========================================================================
    # SLIDE 4: DEDICATED ARCHITECTURE SLIDE (SOLELY SYSTEM & MOBILE ARCHITECTURE)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, C_ALABASTER)
    add_editorial_header(s4, "03 · System Architecture", "How the flush hardware and the mobile app work together", "04 / 10")

    add_picture_cover(s4, os.path.join(ASSETS, "diag_architecture.png"), 0.72, 1.54, 11.88, 4.95)

    add_line(s4, 0.72, 6.62, 11.88, 0.012, C_HAIRLINE)
    add_text(s4, 0.72, 6.72, 11.88, 0.36,
             "The urinal unit runs independently 24/7 offline; your phone acts as its camera installer, Bluetooth collector, leak ear, and narrator.",
             size=11.2, color=C_TAUPE, align=PP_ALIGN.CENTER)

    # =========================================================================
    # SLIDE 5: MECHANISM & FUNDAMENTALS
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, C_ALABASTER)
    add_editorial_header(s5, "04 · Mechanism & Fundamentals", "How it grips the valve, times each flush, and stays fail-safe", "05 / 10")

    add_picture_cover(s5, os.path.join(ASSETS, "diag_mechanism_fundamentals.png"), 0.72, 1.54, 11.88, 4.90)

    add_line(s5, 0.72, 6.62, 11.88, 0.012, C_HAIRLINE)
    add_text(s5, 0.72, 6.72, 11.88, 0.36,
             "Every flush follows one physical rule: Water Used = Flow Rate (Q) × Flush Open Time (T_open). If power drops, a return spring seals the valve.",
             size=11.2, color=C_TAUPE, align=PP_ALIGN.CENTER)

    # =========================================================================
    # SLIDE 6: HOW THE MOBILE APP WORKS
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, C_ALABASTER)
    add_editorial_header(s6, "05 · Inside the App", "Built for real plumbers—even in washrooms with no signal", "06 / 10")

    add_picture_cover(s6, os.path.join(ASSETS, "diag_mobile_flow.png"), 0.72, 1.56, 11.88, 4.88)

    add_line(s6, 0.72, 6.62, 11.88, 0.012, C_HAIRLINE)
    add_text(s6, 0.72, 6.72, 11.88, 0.36,
             "Because basement restrooms rarely have Wi-Fi, anyone walking past with the app open pulls weeks of stored counts in under two seconds.",
             size=11.2, color=C_TAUPE, align=PP_ALIGN.CENTER)

    # =========================================================================
    # SLIDE 7: WATER SAVED — BEFORE vs AFTER & CHART
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, C_ALABASTER)
    add_editorial_header(s7, "06 · Measuring Water Saved", "Simple before-and-after proof without cutting a pipe for a meter", "07 / 10")

    # Left asymmetric column: 3 human-readable steps with hairline dividers
    steps_w = [
        ("01", "Measure the old flush first", C_TAUPE,
         "During setup, the installer flushes the old valve once into a marked jug (or logs timed cycles) so the app records the real starting baseline."),
        ("02", "Set Flushit and measure again", C_SAGE,
         "After clipping Flushit on, the app tunes valve open angle and flush open time (T_open). One quick test confirms the new volume per visit."),
        ("03", "Let the code do the math, and AI tell the story", C_TERRA,
         "Every visit logged offline is multiplied by (Before − After). Local SQLite calculates exact liters and rupees saved; on-device AI writes the daily note."),
    ]
    sy = 1.62
    for snum, stitle, scol, sdesc in steps_w:
        add_text(s7, 0.72, sy + 0.02, 0.55, 0.42, snum, size=18, color=scol, bold=True, font=FONT_SERIF)
        add_text(s7, 1.35, sy + 0.04, 4.95, 0.34, stitle, size=14.5, color=C_ESPRESSO, bold=True, font=FONT_SERIF)
        add_text(s7, 1.35, sy + 0.42, 4.95, 0.92, sdesc, size=11.3, color=C_TAUPE, line_spacing=1.32)
        if snum != "03":
            add_line(s7, 0.72, sy + 1.44, 5.58, 0.012, C_HAIRLINE)
        sy += 1.62

    # Calm terracotta formula pill at bottom left
    add_bento(s7, 0.72, 6.28, 5.58, 0.64, fill_color=C_TERRA_SOFT, border_color=None, radius=0.08)
    add_text(s7, 0.92, 6.34, 5.18, 0.52,
             "Saved = Real Visits × (Before − After) + Avoided Empty Flushes",
             size=10.8, color=C_TERRA, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # Right bento card holding the clean chart
    add_bento(s7, 6.58, 1.62, 6.02, 5.30, fill_color=C_PAPER, border_color=C_HAIRLINE, radius=0.04)
    add_picture_cover(s7, os.path.join(ASSETS, "diag_water_savings.png"), 6.72, 1.78, 5.74, 4.98)

    # =========================================================================
    # SLIDE 8: WHY THIS FITS iQOO BUILDERS CUP (SMART LIVING BENTO GRID)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, C_ALABASTER)
    add_editorial_header(s8, "07 · iQOO Builders Cup Fit · Smart Living", "Putting heavy intelligence on the phone keeps the pod affordable", "08 / 10")

    # Left asymmetric narrative card (4.35" wide)
    add_bento(s8, 0.72, 1.62, 4.35, 5.26, fill_color=C_LINEN, border_color=C_HAIRLINE, radius=0.05)
    add_text(s8, 1.02, 1.92, 3.75, 0.75,
             "Why the phone\nis truly essential",
             size=22, color=C_ESPRESSO, bold=True, font=FONT_SERIF, line_spacing=1.15)
    add_text(s8, 1.02, 2.82, 3.75, 2.15,
             "If every urinal needed a high-end camera, microphone, and screen, retrofit hardware would cost too much.\n\nInstead, the phone carries the intelligence during quick visits—making full use of the iQOO 16's camera, mic, and local AI without heating up or cluttering the wall.",
             size=11.6, color=C_TAUPE, line_spacing=1.38)
    add_line(s8, 1.02, 5.20, 3.75, 0.012, C_HAIRLINE)
    add_text(s8, 1.02, 5.38, 1.5, 0.45, "60 / 100", size=22, color=C_TERRA, bold=True, font=FONT_SERIF)
    add_text(s8, 2.48, 5.42, 2.30, 0.55,
             "Final points scored right\non the iQOO 16 handset",
             size=10.5, color=C_ESPRESSO, line_spacing=1.25)

    # Right 2x2 Bento Grid (clean rounded cards, generous gaps, calm whitespace)
    bento_items = [
        (5.38, 1.62, C_PAPER, C_SAGE, "Camera Setup",
         "Spots manual lever or button valves and checks clamp angle on-device so installers finish in minutes."),
        (9.12, 1.62, C_PAPER, C_TERRA, "Acoustic Leak Ear",
         "A 5-second mic test hears hidden water-seat hisses that mechanical sensors on the pipe miss."),
        (5.38, 4.38, C_PAPER, C_SAGE, "Offline Local AI",
         "Turns verified liters-saved logs into clear summaries and answers caretakers in Hindi or English."),
        (9.12, 4.38, C_SAGE_SOFT, C_SAGE, "Live Bluetooth Rig",
         "Calibrates and triggers the physical bench valve live on stage while staying cool and battery-lean."),
    ]
    for bx, by, bfill, bcol, btitle, bdesc in bento_items:
        add_bento(s8, bx, by, 3.48, 2.50, fill_color=bfill, border_color=C_HAIRLINE, radius=0.05)
        add_circle(s8, bx + 0.36, by + 0.40, 0.10, bcol)
        add_text(s8, bx + 0.58, by + 0.22, 2.65, 0.38, btitle, size=15.0, color=C_ESPRESSO, bold=True, font=FONT_SERIF)
        add_text(s8, bx + 0.28, by + 0.78, 2.92, 1.45, bdesc, size=11.4, color=C_TAUPE, line_spacing=1.35)

    # =========================================================================
    # SLIDE 9: EVERYDAY ECONOMICS & REAL-WORLD BUYERS
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, C_ALABASTER)
    add_editorial_header(s9, "08 · Startup Path", "Built for real buildings that pay commercial water bills every month", "09 / 10")

    # Left asymmetric column: Two terracotta KPIs + two calm prose blocks
    add_text(s9, 0.72, 1.65, 2.5, 0.48, "~₹3,500", size=26, color=C_TERRA, bold=True, font=FONT_SERIF)
    add_text(s9, 0.72, 2.18, 2.6, 0.48, "Target external pod cost\n(vs. ₹12k–₹25k wall work)", size=10.5, color=C_TAUPE, line_spacing=1.25)

    add_text(s9, 3.55, 1.65, 2.5, 0.48, "~6.4 mo", size=26, color=C_TERRA, bold=True, font=FONT_SERIF)
    add_text(s9, 3.55, 2.18, 2.7, 0.48, "Estimated payback on a\n10-urinal campus restroom", size=10.5, color=C_TAUPE, line_spacing=1.25)

    add_line(s9, 0.72, 2.86, 5.50, 0.012, C_HAIRLINE)

    add_text(s9, 0.72, 3.08, 5.50, 0.32, "Who buys Flushit first", size=15.5, color=C_ESPRESSO, bold=True, font=FONT_SERIF)
    add_text(s9, 0.72, 3.46, 5.50, 1.15,
             "IT parks, universities, malls, hospitals, and railway stations—places with high footfall, expensive water tankers, and zero time to shut down washrooms for masonry.",
             size=11.6, color=C_TAUPE, line_spacing=1.38)

    add_line(s9, 0.72, 4.78, 5.50, 0.012, C_HAIRLINE)

    add_text(s9, 0.72, 5.00, 5.50, 0.32, "Simple, sustainable business model", size=15.5, color=C_ESPRESSO, bold=True, font=FONT_SERIF)
    add_text(s9, 0.72, 5.38, 5.50, 1.25,
             "We sell the modular clip-on kit per urinal, paired with an optional building ledger subscription for multi-floor leak alerts and monthly sustainability reports.",
             size=11.6, color=C_TAUPE, line_spacing=1.38)

    # Right bento card holding economics chart
    add_bento(s9, 6.58, 1.62, 6.02, 5.26, fill_color=C_PAPER, border_color=C_HAIRLINE, radius=0.04)
    add_picture_cover(s9, os.path.join(ASSETS, "diag_economics.png"), 6.74, 1.82, 5.70, 4.86)

    # =========================================================================
    # SLIDE 10: ROADMAP & NEXT STEPS (CLEAN 4-COLUMN EDITORIAL BENTO)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, C_ALABASTER)
    add_editorial_header(s10, "09 · Road Ahead", "From tonight's submission to a live valve rig and campus pilot", "10 / 10")

    roadmap = [
        ("TONIGHT · DEC 15", "Submit Round 1", C_TERRA, C_TERRA_SOFT,
         "Share our Smart Living pitch, clear problem story, and public GitHub repo before 23:59 IST."),
        ("DEC 16 – 20", "Working Bench Rig", C_SAGE, C_PAPER,
         "Connect ESP32, ToF laser eye, and servo clamp on a real brass urinal valve paired with our Android APK."),
        ("DEC 26 – 27 · 30H", "Bengaluru Finale", C_SAGE, C_PAPER,
         "Tune camera calibration, acoustic leak detection, and local AI summaries live on the iQOO 16 handset."),
        ("EARLY 2027", "First Campus Pilot", C_ESPRESSO, C_LINEN,
         "Protect the universal clamp design and install a 10-urinal pilot to validate 60-day water savings."),
    ]
    rx = 0.72
    for rdate, rtitle, rcol, rfill, rdesc in roadmap:
        add_bento(s10, rx, 1.72, 2.76, 3.25, fill_color=rfill, border_color=C_HAIRLINE, radius=0.05)
        add_text(s10, rx + 0.24, 1.98, 2.28, 0.26, rdate, size=9.5, color=rcol, bold=True)
        add_text(s10, rx + 0.24, 2.30, 2.28, 0.58, rtitle, size=15.5, color=C_ESPRESSO, bold=True, font=FONT_SERIF, line_spacing=1.15)
        add_line(s10, rx + 0.24, 3.00, 2.28, 0.012, C_HAIRLINE)
        add_text(s10, rx + 0.24, 3.20, 2.28, 1.55, rdesc, size=11.2, color=C_TAUPE, line_spacing=1.36)
        rx += 3.04

    # Bottom calm editorial summary strip (ample breathing room above and below)
    add_line(s10, 0.72, 5.42, 11.88, 0.012, C_HAIRLINE)
    add_text(s10, 0.72, 5.66, 7.6, 0.85,
             "Every existing manual urinal deserves smart water savings—without tearing down a single wall.",
             size=17.5, color=C_ESPRESSO, bold=True, font=FONT_SERIF, line_spacing=1.22)
    add_text(s10, 8.6, 5.74, 4.0, 0.60,
             "github.com/unnati9319-art/flushit\nBuilt for iQOO Builders Cup · Dec 2026",
             size=11.0, color=C_SAGE, bold=True, align=PP_ALIGN.RIGHT, line_spacing=1.35)

    prs.save(OUT_PPTX)
    print("Saved warm editorial presentation:", OUT_PPTX)


if __name__ == "__main__":
    build()

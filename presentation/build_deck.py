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

# Exact iQOO Builders Cup Brand Tokens (brand.css & chapters.css)
C_BOARD_0 = RGBColor(0x0D, 0x0D, 0x0E)
C_BOARD_1 = RGBColor(0x12, 0x12, 0x13)
C_BLOCK = RGBColor(0x1A, 0x1A, 0x1C)
C_BLOCK_2 = RGBColor(0x21, 0x21, 0x24)
C_RIM = RGBColor(0x2C, 0x2C, 0x2E)
C_RIM_2 = RGBColor(0x3C, 0x3C, 0x3F)
C_PAD = RGBColor(0x34, 0x34, 0x37)
C_IVORY = RGBColor(0xF3, 0xF2, 0xEE)
C_TEXT_2 = RGBColor(0xC9, 0xC9, 0xC6)
C_TEXT_3 = RGBColor(0xA0, 0x9F, 0x9B)
C_YELLOW = RGBColor(0xEC, 0xB7, 0x1C)
C_YELLOW_SOFT = RGBColor(0x2A, 0x23, 0x11)

# iQOO 16 Timberwolf Stone Band Tokens (chapters.css .band--stone)
C_STONE_BG = RGBColor(0xDA, 0xD9, 0xD6)
C_STONE_BLOCK = RGBColor(0xE5, 0xE4, 0xE0)
C_STONE_PAPER = RGBColor(0xEF, 0xEF, 0xED)
C_STONE_RIM = RGBColor(0xC3, 0xC1, 0xBC)
C_STONE_PAD = RGBColor(0xB2, 0xB0, 0xAB)
C_STONE_INK = RGBColor(0x14, 0x14, 0x15)
C_STONE_INK_2 = RGBColor(0x34, 0x33, 0x2F)
C_STONE_INK_3 = RGBColor(0x57, 0x55, 0x4F)
C_STONE_MARK = RGBColor(0xB5, 0x85, 0x0A)
C_STONE_YEL_BG = RGBColor(0xF3, 0xEC, 0xCF)

FONT_WIDE = "Saira ExtraBold"
FONT_SAIRA = "Saira"
FONT_BODY = "Noto Sans"
FONT_MONO = "Space Mono"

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


def add_pill(slide, x, y, w, h, text, fill_color, text_color, border_color=None, border_pt=1.3, size=9.5):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.adjustments[0] = 0.5
    if fill_color is not None:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    if border_color and border_pt > 0:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(border_pt)
    else:
        shape.line.fill.background()
    disable_shadow(shape)
    tf = shape.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT_MONO
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = text_color
    return shape


def add_chip_panel(slide, x, y, w, h, dark=True, accent_top=False, accent_color=C_YELLOW, pad=True):
    """Machined iQOO Builders Cup chip panel: hairline rim, tiny corner pads, optional top lit stripe."""
    fc = C_BLOCK if dark else C_STONE_BLOCK
    ec = C_RIM if dark else C_STONE_RIM
    pc = C_PAD if dark else C_STONE_PAD
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.adjustments[0] = 0.02
    shape.fill.solid()
    shape.fill.fore_color.rgb = fc
    shape.line.color.rgb = ec
    shape.line.width = Pt(1.0)
    disable_shadow(shape)
    if pad:
        psz = 0.055
        off = 0.065
        for px, py in [
            (x + off, y + off),
            (x + w - off - psz, y + off),
            (x + off, y + h - off - psz),
            (x + w - off - psz, y + h - off - psz),
        ]:
            add_rect(slide, px, py, psz, psz, pc)
    if accent_top:
        add_rect(slide, x, y, min(w * 0.28, 1.35), 0.032, accent_color)
    return shape


def add_text(
    slide, x, y, w, h, text, size=13, color=C_IVORY, bold=False, italic=False,
    font=FONT_BODY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.22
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


def add_rich_line(slide, x, y, w, h, spans, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.2):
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
        fnt = sp[4] if len(sp) > 4 else FONT_BODY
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


def add_iqoo_header(slide, num_str, section_name, headline, dark=True, page_num=""):
    """Exact iQOO Builders Cup chapter header: [■]──── 01 — SECTION  + wide uppercase Saira headline."""
    sq_col = C_YELLOW if dark else C_STONE_INK
    ldr_col = C_RIM_2 if dark else C_STONE_PAD
    rule_col = C_RIM if dark else C_STONE_RIM
    title_col = C_IVORY if dark else C_STONE_INK
    num_col = C_YELLOW if dark else C_STONE_INK
    sec_col = C_TEXT_2 if dark else C_STONE_INK_2
    muted_col = C_TEXT_3 if dark else C_STONE_INK_3

    # Top hairline + subtle corner pads (screws motif)
    add_rect(slide, 0.56, 0.24, 12.21, 0.012, rule_col)
    add_rect(slide, 0.56, 0.20, 0.08, 0.08, C_PAD if dark else C_STONE_PAD)
    add_rect(slide, 12.69, 0.20, 0.08, 0.08, C_PAD if dark else C_STONE_PAD)

    # Leader callout
    add_rect(slide, 0.56, 0.42, 0.09, 0.09, sq_col)
    add_rect(slide, 0.65, 0.46, 0.46, 0.016, ldr_col)
    add_rich_line(slide, 1.22, 0.34, 8.8, 0.26, [
        (f"{num_str} ", 10.0, num_col, True, FONT_MONO),
        (f"— {section_name.upper()}", 10.0, sec_col, True, FONT_MONO),
    ])
    if page_num:
        add_text(slide, 11.4, 0.34, 1.37, 0.26, page_num, size=9.8, color=muted_col, bold=True,
                 font=FONT_MONO, align=PP_ALIGN.RIGHT)

    # Wide Display Title
    add_text(slide, 0.56, 0.64, 12.21, 0.50, headline.upper(),
             size=21.5, color=title_col, bold=False, font=FONT_WIDE, line_spacing=1.05)
    add_rect(slide, 0.56, 1.18, 12.21, 0.014, rule_col)


def add_iqoo_rule_bar(slide, x, y, w, h, spans, dark=True):
    """Yellow-bordered rule callout bar from chapters.css .rule"""
    fc = C_YELLOW_SOFT if dark else C_STONE_YEL_BG
    ec = C_YELLOW if dark else C_STONE_MARK
    sq = C_YELLOW if dark else C_STONE_MARK
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.adjustments[0] = 0.08
    shape.fill.solid()
    shape.fill.fore_color.rgb = fc
    shape.line.color.rgb = ec
    shape.line.width = Pt(1.0)
    disable_shadow(shape)

    add_rect(slide, x + 0.20, y + h / 2 - 0.045, 0.09, 0.09, sq)
    add_rect(slide, x + 0.29, y + h / 2 - 0.008, 0.22, 0.016, sq)
    add_rich_line(slide, x + 0.62, y + 0.04, w - 0.78, h - 0.08, spans, anchor=MSO_ANCHOR.MIDDLE)


def build():
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: COVER — iQOO SILICON BOARD + FLAGSHIP POD HERO
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_BOARD_1)
    add_picture_fill(s1, os.path.join(ASSETS, "iqoo_hero.jpg"), 0, 0, 13.333, 7.5)

    # Top corner screws + leader line
    add_rect(s1, 0.62, 0.30, 0.09, 0.09, C_PAD)
    add_rect(s1, 0.62, 0.56, 0.10, 0.10, C_YELLOW)
    add_rect(s1, 0.72, 0.60, 0.48, 0.016, C_RIM_2)
    add_text(s1, 1.30, 0.49, 6.2, 0.26,
             "iQOO BUILDERS CUP  ·  SMART LIVING TRACK",
             size=10.0, color=C_TEXT_2, bold=True, font=FONT_MONO)

    # Signature Lockup: FLUSHIT. (with yellow dot)
    add_rich_line(s1, 0.58, 1.18, 6.6, 1.15, [
        ("FLUSHIT", 54, C_IVORY, False, FONT_WIDE),
        (".", 54, C_YELLOW, False, FONT_WIDE),
    ], line_spacing=1.0)

    # Measure line bus motif under lockup
    add_text(s1, 0.62, 2.28, 3.2, 0.30, "EXTERNAL RETROFIT EDITION", size=10.5, color=C_TEXT_2, bold=True, font=FONT_MONO)
    add_rect(s1, 3.65, 2.42, 1.85, 0.018, C_RIM_2)
    add_rect(s1, 5.50, 2.34, 0.03, 0.17, C_YELLOW)

    # Signature Pill Row (exact og-hero.jpg motif!)
    add_pill(s1, 0.62, 2.86, 1.75, 0.42, "SMART LIVING", C_YELLOW, C_BOARD_0, border_color=None, size=9.2)
    add_pill(s1, 2.50, 2.86, 1.85, 0.42, "< 10 MIN INSTALL", None, C_IVORY, border_color=C_IVORY, border_pt=1.3, size=8.8)
    add_pill(s1, 4.48, 2.86, 1.85, 0.42, "ZERO PIPE CUTS", None, C_IVORY, border_color=C_IVORY, border_pt=1.3, size=8.8)

    add_text(s1, 0.62, 3.62, 6.2, 1.35,
             "Automatic, water-saving urinal control that clamps onto existing valves from the outside—paired with an iQOO 16 AI mobile co-pilot for instant calibration, offline leak checks, and verified water math.",
             size=13.0, color=C_TEXT_2, line_spacing=1.38)

    # Bottom open telemetry strip
    add_rect(s1, 0.62, 5.38, 6.2, 0.015, C_RIM)
    for k_val, k_lbl, kx in [
        ("56% - 71%", "Monthly water cut\nvs manual & timed", 0.62),
        ("OFFLINE BLE", "No washroom Wi-Fi\nneeded to sync logs", 2.75),
        ("BEFORE / AFTER", "Installer-calibrated\nLiters saved proof", 4.88),
    ]:
        add_text(s1, kx, 5.56, 2.0, 0.36, k_val, size=14.5, color=C_YELLOW, bold=True, font=FONT_MONO)
        add_text(s1, kx, 5.96, 2.0, 0.52, k_lbl, size=10.2, color=C_TEXT_3, line_spacing=1.2)

    add_rich_line(s1, 0.62, 6.82, 6.5, 0.30, [
        ("> ", 10.5, C_YELLOW, True, FONT_MONO),
        ("github.com/unnati9319-art/flushit", 10.5, C_TEXT_2, False, FONT_MONO),
    ])

    # =========================================================================
    # SLIDE 2: THE PROBLEM (TIMBERWOLF STONE BAND —chapters.css .band--stone)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, C_STONE_BG)
    add_iqoo_header(s2, "01", "The Problem", "Restrooms waste water quietly — fixes feel disruptive", dark=False, page_num="02 / 10")

    # Left: Photo inside machined Timberwolf block
    add_chip_panel(s2, 0.56, 1.44, 5.35, 4.95, dark=False, accent_top=True, accent_color=C_STONE_INK)
    add_picture_fill(s2, os.path.join(ASSETS, "iqoo_problem.jpg"), 0.72, 1.62, 5.03, 3.85)
    add_text(s2, 0.72, 5.58, 5.03, 0.68,
             "In malls, offices, campuses & stations, manual valves stick or go un-flushed — leaving staff trapped between odor complaints and wasted water.",
             size=10.6, color=C_STONE_INK_2, line_spacing=1.28)

    # Right: Storytelling + 2 Machined Stat Blocks + Rule Callout
    add_text(s2, 6.22, 1.48, 6.55, 0.34, "THE TROUBLE HIDES BEHIND TILED WALLS",
             size=13.5, color=C_STONE_INK, bold=True, font=FONT_SAIRA)
    add_text(s2, 6.22, 1.86, 6.55, 1.25,
             "Everyone wants clean, touch-free washrooms. Yet traditional sensor flushometers force buildings to shut down water lines, break masonry tiles, and replace internal plumbing — so most stick with wasteful manual handles or blind timer valves.",
             size=11.8, color=C_STONE_INK_2, line_spacing=1.35)

    # Two Timberwolf stat chip blocks
    add_chip_panel(s2, 6.22, 3.30, 3.16, 1.85, dark=False, accent_top=True, accent_color=C_YELLOW)
    add_text(s2, 6.46, 3.52, 2.68, 0.50, "100+ L/DAY", size=24, color=C_STONE_INK, bold=False, font=FONT_WIDE)
    add_text(s2, 6.46, 4.10, 2.68, 0.85,
             "Wasted per urinal by blind timed flushers cycling empty rooms every 10–15 min.",
             size=10.6, color=C_STONE_INK_3, line_spacing=1.28)

    add_chip_panel(s2, 9.61, 3.30, 3.16, 1.85, dark=False, accent_top=True, accent_color=C_STONE_MARK)
    add_text(s2, 9.85, 3.52, 2.68, 0.50, "₹12K–₹25K", size=24, color=C_STONE_INK, bold=False, font=FONT_WIDE)
    add_text(s2, 9.85, 4.10, 2.68, 0.85,
             "Typical per-urinal cost when retrofitting requires wall breaking and plumbing labor.",
             size=10.6, color=C_STONE_INK_3, line_spacing=1.28)

    add_iqoo_rule_bar(s2, 6.22, 5.42, 6.55, 0.97, [
        ("The hidden gap: ", 11.2, C_STONE_INK, True, FONT_BODY),
        ("Silent valve-seat drips waste water all weekend while facility teams cannot measure savings without cutting pipes for inline flow meters.", 11.0, C_STONE_INK_2, False, FONT_BODY),
    ], dark=False)

    # =========================================================================
    # SLIDE 3: THE FLUSHIT SOLUTION (OBSIDIAN SILICON BOARD)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, C_BOARD_1)
    add_iqoo_header(s3, "02", "The Solution", "External clip-on pod + iQOO 16 AI mobile brain", dark=True, page_num="03 / 10")

    # Left: Phone scan photo inside dark machined chip panel
    add_chip_panel(s3, 0.56, 1.44, 5.35, 5.55, dark=True, accent_top=True, accent_color=C_YELLOW)
    add_picture_fill(s3, os.path.join(ASSETS, "iqoo_phone.jpg"), 0.72, 1.62, 5.03, 4.30)
    add_rich_line(s3, 0.72, 6.08, 5.03, 0.72, [
        ("> CAMERA SETUP: ", 9.8, C_YELLOW, True, FONT_MONO),
        ("Point an everyday Android phone at the existing lever or button. The app spots the valve type and calibrates the external clip-on pod in minutes.", 10.6, C_TEXT_2, False, FONT_BODY),
    ], line_spacing=1.28)

    # Right: 3 Machined Track-Style Chip Blocks (exact .tracklist li style)
    sol_cards = [
        ("CLIPS OUTSIDE IN UNDER 10 MIN",
         "Universal clamp collar + motorized arm attaches outside existing push, lever, or rotary valves. Zero wall breaking, zero plumbing shutdown, and manual hand-pressing still works."),
        ("SENSES DEPARTURE & EXACT T_OPEN",
         "A laser Time-of-Flight (ToF) eye ignores hallway walk-bys (<3s) and triggers one calibrated flush after departure. Controls exact flush open time (e.g., 2.2s = 1.4 L vs 3.2 L classic)."),
        ("PHONE DOES VISION, LEAK AI & LEDGER",
         "iQOO 16 camera sets motor angles over BLE, walk-by sync pulls weeks of offline counts without Wi-Fi, 5s phone mic check hears silent leaks, and local AI writes plain reports."),
    ]
    sy = 1.44
    for stitle, sbody in sol_cards:
        add_chip_panel(s3, 6.22, sy, 6.55, 1.68, dark=True, accent_top=True, accent_color=C_YELLOW)
        add_rich_line(s3, 6.46, sy + 0.22, 6.05, 0.34, [
            ("> ", 13.0, C_YELLOW, True, FONT_MONO),
            (stitle, 13.0, C_IVORY, True, FONT_SAIRA),
        ])
        add_text(s3, 6.46, sy + 0.64, 6.05, 0.88, sbody, size=11.3, color=C_TEXT_3, line_spacing=1.28)
        sy += 1.93

    # =========================================================================
    # SLIDE 4: DEDICATED ARCHITECTURE SLIDE (SOLELY SYSTEM & MOBILE ARCHITECTURE)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, C_BOARD_1)
    add_iqoo_header(s4, "03", "System Architecture", "Inside the flush pod, wireless bridge & mobile brain", dark=True, page_num="04 / 10")

    add_picture_cover(s4, os.path.join(ASSETS, "diag_architecture.png"), 0.52, 1.32, 12.29, 5.18)

    add_iqoo_rule_bar(s4, 0.56, 6.62, 12.21, 0.56, [
        ("ARCHITECTURE PRINCIPLE: ", 9.8, C_YELLOW, True, FONT_MONO),
        ("The urinal pod runs autonomously 24/7 offline; your phone serves as camera calibrator, walk-by Bluetooth data mule, acoustic leak ear, and local AI narrator.", 10.6, C_IVORY, False, FONT_BODY),
    ], dark=True)

    # =========================================================================
    # SLIDE 5: MECHANISM & FUNDAMENTALS (TIMBERWOLF STONE BAND)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, C_STONE_BG)
    add_iqoo_header(s5, "04", "Mechanism & Fundamentals", "External valve grip, dwell timing & fail-safe spring", dark=False, page_num="05 / 10")

    add_picture_cover(s5, os.path.join(ASSETS, "diag_mechanism_fundamentals.png"), 0.52, 1.32, 12.29, 5.14)

    add_iqoo_rule_bar(s5, 0.56, 6.60, 12.21, 0.58, [
        ("FUNDAMENTAL LAW: ", 9.8, C_STONE_INK, True, FONT_MONO),
        ("Water per Flush = Flow Rate (Q) × Flush Open Time (T_open)   |   ", 10.8, C_STONE_INK, True, FONT_BODY),
        ("Jam Alert: ", 9.8, C_STONE_MARK, True, FONT_MONO),
        ("INA219 spike or >20% slower close   |   Spring seals valve if power fails.", 10.5, C_STONE_INK_2, False, FONT_BODY),
    ], dark=False)

    # =========================================================================
    # SLIDE 6: HOW THE MOBILE APP WORKS (OBSIDIAN SILICON BOARD)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, C_BOARD_1)
    add_iqoo_header(s6, "05", "Inside the Mobile App", "Built for plumbers & caretakers — even with zero signal", dark=True, page_num="06 / 10")

    add_picture_cover(s6, os.path.join(ASSETS, "diag_mobile_flow.png"), 0.52, 1.34, 12.29, 5.10)

    add_iqoo_rule_bar(s6, 0.56, 6.60, 12.21, 0.58, [
        ("OFFLINE-FIRST BLE: ", 9.8, C_YELLOW, True, FONT_MONO),
        ("Basement restrooms rarely have reliable Wi-Fi. Any supervisor walking past with the app open pulls weeks of flush logs in under 2 seconds.", 10.7, C_IVORY, False, FONT_BODY),
    ], dark=True)

    # =========================================================================
    # SLIDE 7: WATER-SAVED PROOF & CHART (TIMBERWOLF STONE BAND)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, C_STONE_BG)
    add_iqoo_header(s7, "06", "Measuring Water Saved", "Before-vs-after commissioning without cutting pipes", dark=False, page_num="07 / 10")

    # Left: 3 crisp machined Timberwolf step cards + rule formula
    w_steps = [
        ("01", "MEASURE OLD FLUSH (BEFORE)",
         "Installer triggers one classic flush into a marked jug (or logs blind timer cycles) -> saves real starting baseline V_classic (e.g., 3.2 L/flush)."),
        ("02", "CALIBRATE FLUSHIT (AFTER)",
         "After clamping the pod, app sets valve angle & T_open over BLE; one test cycle confirms V_flushit = Q × T_open (e.g., 1.4 L/flush)."),
        ("03", "CODE DOES MATH -> AI SUMMARISES",
         "ESP32 counts every real visit offline. App SQLite calculates exact Liters & INR saved (zero AI guessing); Gemma LLM writes plain daily notes."),
    ]
    wy = 1.42
    for wnum, wtitle, wdesc in w_steps:
        add_chip_panel(s7, 0.56, wy, 5.85, 1.48, dark=False, accent_top=True, accent_color=C_STONE_INK if wnum != "03" else C_YELLOW)
        add_rich_line(s7, 0.80, wy + 0.16, 5.40, 0.30, [
            (f"{wnum}  ", 11.5, C_STONE_MARK if wnum == "03" else C_STONE_INK, True, FONT_MONO),
            (wtitle, 11.5, C_STONE_INK, True, FONT_SAIRA),
        ])
        add_text(s7, 0.80, wy + 0.52, 5.40, 0.84, wdesc, size=10.6, color=C_STONE_INK_2, line_spacing=1.26)
        wy += 1.66

    add_iqoo_rule_bar(s7, 0.56, 6.46, 5.85, 0.64, [
        ("SAVED = ", 9.8, C_STONE_INK, True, FONT_MONO),
        ("N × (V_classic - Q×T_open) + Avoided Empty Flushes", 10.0, C_STONE_MARK, True, FONT_MONO),
    ], dark=False)

    # Right: Paper panel holding Water Savings Chart
    add_chip_panel(s7, 6.66, 1.42, 6.11, 5.68, dark=False, accent_top=True, accent_color=C_YELLOW)
    add_picture_cover(s7, os.path.join(ASSETS, "diag_water_savings.png"), 6.80, 1.60, 5.83, 5.32)

    # =========================================================================
    # SLIDE 8: iQOO BUILDERS CUP ALIGNMENT + SIGNATURE TERMINAL BLOCK
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, C_BOARD_1)
    add_iqoo_header(s8, "07", "Smart Living · iQOO 16 Fit", "Putting heavy AI on the phone keeps the pod affordable", dark=True, page_num="08 / 10")

    # Left: Signature iQOO .term Terminal Panel (from chapters.css §03!)
    add_chip_panel(s8, 0.56, 1.44, 5.45, 4.18, dark=True, accent_top=False, pad=True)
    # Terminal top bar with 3 dots (yellow + 2 gray)
    add_rect(s8, 0.56, 1.88, 5.45, 0.012, C_RIM)
    for dx, dcol in [(0.82, C_YELLOW), (1.02, C_RIM_2), (1.22, C_RIM_2)]:
        add_rect(s8, dx, 1.63, 0.09, 0.09, dcol)
    add_text(s8, 3.60, 1.56, 2.20, 0.24, "flushit-app · iQOO 16", size=8.5, color=C_TEXT_3, font=FONT_MONO, align=PP_ALIGN.RIGHT)

    term_rows = [
        ("01", "> camera_scan", "Valve ID + clamp tilt on NPU", False),
        ("02", "> calibrate_ble", "Push T_open & stroke angles", False),
        ("03", "> audio_leak", "5s mic FFT catches silent hiss", False),
        ("04", "> copilot_brief", "Offline Gemma Hindi/EN report", True),
    ]
    ty = 2.04
    for tnum, tcmd, tdesc, is_last in term_rows:
        add_text(s8, 0.78, ty, 0.35, 0.28, tnum, size=9.2, color=C_YELLOW if is_last else C_RIM_2, bold=True, font=FONT_MONO)
        add_text(s8, 1.20, ty, 1.85, 0.28, tcmd, size=10.0, color=C_YELLOW, bold=True, font=FONT_MONO)
        add_text(s8, 3.12, ty, 2.75, 0.32, tdesc, size=10.3, color=C_TEXT_2, font=FONT_BODY)
        if not is_last:
            add_rect(s8, 0.78, ty + 0.54, 5.0, 0.010, C_RIM)
        ty += 0.84

    # Bottom left scoring pill block
    add_chip_panel(s8, 0.56, 5.82, 5.45, 1.20, dark=True, accent_top=True, accent_color=C_YELLOW)
    add_text(s8, 0.82, 6.02, 1.65, 0.65, "60 / 100", size=24, color=C_YELLOW, bold=False, font=FONT_WIDE)
    add_text(s8, 2.55, 6.04, 3.25, 0.78,
             "Final points scored on the iQOO 16 handset (Working Build 30 + AI & Phone 20 + HackTracker 10) — zero cloud dependency.",
             size=10.2, color=C_TEXT_2, line_spacing=1.25)

    # Right: 2x2 Machined Chip Grid
    grid_cards = [
        (6.28, 1.44, "CAMERAX + NPU VISION", "Quantized TFLite model classifies lever, push, or rotary valves and reads bracket alignment live."),
        (9.64, 1.44, "ACOUSTIC LEAK EAR", "5-second phone mic capture analyzes 2-6 kHz hiss spectrum to spot hidden valve-seat drips."),
        (6.28, 4.32, "ON-DEVICE GEMMA LLM", "Turns verified SQLite liters-saved logs into plain alerts & voice answers in Hindi or English."),
        (9.64, 4.32, "HACKTRACKER LEAN", "Event-driven BLE GATT keeps CPU, battery & thermals minimal until live camera or demo bursts."),
    ]
    for gx, gy, gtitle, gbody in grid_cards:
        add_chip_panel(s8, gx, gy, 3.13, 2.70, dark=True, accent_top=True, accent_color=C_YELLOW)
        add_rich_line(s8, gx + 0.24, gy + 0.26, 2.65, 0.34, [
            ("> ", 11.5, C_YELLOW, True, FONT_MONO),
            (gtitle, 11.5, C_IVORY, True, FONT_SAIRA),
        ])
        add_text(s8, gx + 0.24, gy + 0.76, 2.65, 1.65, gbody, size=11.0, color=C_TEXT_3, line_spacing=1.34)

    # =========================================================================
    # SLIDE 9: STARTUP UNIT ECONOMICS (OBSIDIAN SILICON BOARD)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, C_BOARD_1)
    add_iqoo_header(s9, "08", "Startup Viability", "Low retrofit CapEx & ~6.4-month commercial payback", dark=True, page_num="09 / 10")

    # Left: Two KPI chip blocks + Two Business Strategy blocks
    add_chip_panel(s9, 0.56, 1.44, 2.82, 1.48, dark=True, accent_top=True, accent_color=C_YELLOW)
    add_text(s9, 0.78, 1.62, 2.40, 0.45, "~₹3,500", size=24, color=C_YELLOW, bold=False, font=FONT_WIDE)
    add_text(s9, 0.78, 2.15, 2.40, 0.62, "Target external kit BOM\nvs. ₹12k-₹25k wall work", size=10.2, color=C_TEXT_3, line_spacing=1.22)

    add_chip_panel(s9, 3.58, 1.44, 2.82, 1.48, dark=True, accent_top=True, accent_color=C_YELLOW)
    add_text(s9, 3.80, 1.62, 2.40, 0.45, "~6.4 MO", size=24, color=C_YELLOW, bold=False, font=FONT_WIDE)
    add_text(s9, 3.80, 2.15, 2.40, 0.62, "Estimated payback on\n10-urinal commercial site", size=10.2, color=C_TEXT_3, line_spacing=1.22)

    add_chip_panel(s9, 0.56, 3.16, 5.84, 1.78, dark=True, accent_top=True, accent_color=C_IVORY)
    add_rich_line(s9, 0.80, 3.36, 5.35, 0.30, [
        ("> ", 11.5, C_YELLOW, True, FONT_MONO),
        ("HIGH-URGENCY B2B CUSTOMERS", 12.0, C_IVORY, True, FONT_SAIRA),
    ])
    add_text(s9, 0.80, 3.74, 5.35, 1.05,
             "IT parks, universities, shopping malls, hospitals, and railway stations — paying high commercial water/tanker bills with zero tolerance for washroom shutdowns.",
             size=11.0, color=C_TEXT_3, line_spacing=1.32)

    add_chip_panel(s9, 0.56, 5.16, 5.84, 1.84, dark=True, accent_top=True, accent_color=C_YELLOW)
    add_rich_line(s9, 0.80, 5.36, 5.35, 0.30, [
        ("> ", 11.5, C_YELLOW, True, FONT_MONO),
        ("DUAL HARDWARE + FLEET LEDGER MODEL", 12.0, C_IVORY, True, FONT_SAIRA),
    ])
    add_text(s9, 0.80, 5.74, 5.35, 1.12,
             "Modular clip-on retrofit kit sold per urinal, paired with an optional multi-floor SaaS water-audit subscription for leak alerts and ESG compliance PDFs.",
             size=11.0, color=C_TEXT_3, line_spacing=1.32)

    # Right: Machined Chart Panel
    add_chip_panel(s9, 6.66, 1.44, 6.11, 5.56, dark=True, accent_top=True, accent_color=C_YELLOW)
    add_picture_cover(s9, os.path.join(ASSETS, "diag_economics.png"), 6.80, 1.62, 5.83, 4.65)
    add_text(s9, 6.84, 6.32, 5.75, 0.56,
             "Modeled on 10 urinals saving ~₹5,500/mo in commercial water tariffs, tanker costs & plumber maintenance.",
             size=9.8, color=C_TEXT_3, line_spacing=1.22)

    # =========================================================================
    # SLIDE 10: EXECUTION ROADMAP (ONLINE -> BENGALURU ROUTE + DEMO BOM)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, C_BOARD_1)
    add_iqoo_header(s10, "09", "Execution Roadmap", "From tonight's submission to Bengaluru 30h Finale", dark=True, page_num="10 / 10")

    # Online vs Bengaluru route header (exact chapters.css §01 Programme style!)
    add_pill(s10, 0.56, 1.44, 1.35, 0.34, "ONLINE", C_YELLOW, C_BOARD_0, border_color=None, size=8.8)
    add_rect(s10, 2.02, 1.60, 4.40, 0.016, C_RIM_2)
    add_text(s10, 6.42, 1.44, 0.28, 0.34, ">", size=12, color=C_RIM_2, bold=True, font=FONT_MONO, anchor=MSO_ANCHOR.MIDDLE)

    add_pill(s10, 6.80, 1.44, 2.35, 0.34, "OFFLINE · BENGALURU", C_BOARD_1, C_YELLOW, border_color=C_YELLOW, border_pt=1.2, size=8.6)
    add_rect(s10, 9.26, 1.60, 3.26, 0.016, C_YELLOW)
    add_text(s10, 12.52, 1.44, 0.28, 0.34, ">", size=12, color=C_YELLOW, bold=True, font=FONT_MONO, anchor=MSO_ANCHOR.MIDDLE)

    # 4 Phase Chip Blocks
    phases = [
        ("01 · DEC 15", "ROUND 1 IDEA", C_YELLOW,
         "Submit Smart Living pitch, architecture deck & public GitHub repo before 23:59 IST."),
        ("02 · DEC 16–20", "BENCH RIG + APK", C_IVORY,
         "Wire ESP32 + VL53L0X ToF + high-torque servo onto valve rig; ship BLE + Camera AI APK & 2m video."),
        ("03 · DEC 26–27", "30H ON iQOO 16", C_YELLOW,
         "Tune NPU valve scan, mic leak FFT & Gemma local brief natively on loaned iQOO 16 with live rig."),
        ("04 · Q1 2027", "CAMPUS PILOT", C_TEXT_2,
         "File provisional universal clamp patent and run a 10-urinal 60-day water-saving pilot."),
    ]
    px = 0.56
    for pdate, phead, pcol, pdesc in phases:
        add_chip_panel(s10, px, 1.98, 2.90, 2.65, dark=True, accent_top=True, accent_color=pcol)
        add_text(s10, px + 0.22, 2.18, 2.46, 0.26, pdate, size=9.2, color=pcol, bold=True, font=FONT_MONO)
        add_text(s10, px + 0.22, 2.50, 2.46, 0.34, phead, size=13.5, color=C_IVORY, bold=True, font=FONT_SAIRA)
        add_rect(s10, px + 0.22, 2.94, 2.46, 0.012, C_RIM)
        add_text(s10, px + 0.22, 3.08, 2.46, 1.38, pdesc, size=10.6, color=C_TEXT_3, line_spacing=1.28)
        px += 3.10

    # Bottom Portable Bench Demo Rig Specs + CTA Pill
    add_chip_panel(s10, 0.56, 4.92, 12.21, 1.32, dark=True, accent_top=True, accent_color=C_YELLOW)
    add_text(s10, 0.82, 5.10, 11.7, 0.26, "PORTABLE FINALE BENCH RIG BOM (DRY & VENUE-SAFE)", size=9.6, color=C_YELLOW, bold=True, font=FONT_MONO)
    add_text(s10, 0.82, 5.42, 11.7, 0.68,
             "ESP32 DevKit (BLE 5.0 + Flash logs)   ·   VL53L0X Laser ToF Sensor   ·   High-Torque Servo + 3D-Printed External Clamp   ·   INA219 Current Sense + Endstop   ·   Visible Brass Lever Urinal Valve",
             size=11.0, color=C_IVORY, line_spacing=1.3)

    # Bottom Closing CTA Row
    add_text(s10, 0.56, 6.50, 7.6, 0.52,
             "FLUSHIT: SMART WATER SAVINGS FOR EVERY EXISTING URINAL.",
             size=15.0, color=C_IVORY, bold=False, font=FONT_WIDE, anchor=MSO_ANCHOR.MIDDLE)
    add_pill(s10, 8.75, 6.50, 4.02, 0.52, "GITHUB.COM/UNNATI9319-ART/FLUSHIT >",
             C_YELLOW, C_BOARD_0, border_color=None, size=9.2)

    prs.save(OUT_PPTX)
    print("Saved iQOO Builders Cup inspired presentation:", OUT_PPTX)


if __name__ == "__main__":
    build()

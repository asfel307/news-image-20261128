#!/usr/bin/env python3
"""Render the front page of 'The World Today' for Saturday 28 November 2026.

Draws a single 1024x1024 newspaper front page with six verified stories
from 28 November 2026 and saves it as entry.png next to this script.
Deterministic: fixed fonts, fixed layout, no timestamps, no randomness.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
RIGHT = W - MARGIN

PAPER = (250, 246, 236)
INK = (24, 24, 24)
NAVY = (31, 58, 95)
RED = (163, 30, 34)
GREY = (90, 88, 82)
LIGHT_RULE = (180, 175, 162)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` pixels."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, lines, fnt, x, y, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, x0=MARGIN, x1=RIGHT, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, text, x, y, size=19):
    fnt = font(SANS_BOLD, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + size + 10


def headline(draw, text, x, y, width, size, leading=None):
    fnt = font(SERIF_BOLD, size)
    leading = leading or int(size * 1.18)
    lines = wrap(draw, text, fnt, width)
    return draw_lines(draw, lines, fnt, x, y, INK, leading)


def summary(draw, text, x, y, width, size=19, leading=None):
    fnt = font(SANS, size)
    leading = leading or int(size * 1.32)
    lines = wrap(draw, text, fnt, width)
    return draw_lines(draw, lines, fnt, x, y, INK, leading)


def story_block(draw, x, y, width, kicker_text, head, body,
                head_size, body_size, head_lead=None, body_lead=None):
    y = kicker(draw, kicker_text, x, y, size=17 if width < 340 else 19)
    y = headline(draw, head, x, y, width, head_size, head_lead)
    y += 6
    y = summary(draw, body, x, y, width, size=body_size,
                leading=body_lead or int(body_size * 1.32))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    rule(d, 26, width=3)
    mast = font(SERIF_BOLD, 64)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 38), title, font=mast, fill=NAVY)

    date_fnt = font(SANS_BOLD, 22)
    date = "SATURDAY, 28 NOVEMBER 2026"
    dw = d.textlength(date, font=date_fnt)
    d.text(((W - dw) / 2, 116), date, font=date_fnt, fill=INK)

    side_fnt = font(SANS_BOLD, 14)
    d.text((MARGIN, 120), "THE DAY IN SIX STORIES", font=side_fnt, fill=GREY)
    right_tag = "ONE PAGE  •  WORLD NEWS"
    d.text((RIGHT - d.textlength(right_tag, font=side_fnt), 120),
           right_tag, font=side_fnt, fill=GREY)

    rule(d, 150, width=2)
    rule(d, 155, width=1)

    # ---- Lead story: Afghanistan ---------------------------------------
    y = 176
    y = kicker(d, "AFGHANISTAN  —  LEAD STORY", MARGIN, y, size=20)
    y = headline(d, "Blast beside Afghan school kills 10, wounds 110",
                 MARGIN, y, RIGHT - MARGIN, 42)
    y += 8
    y = summary(d,
                "An explosion at a depot holding mining explosives, beside a "
                "primary and middle school on the outskirts of Asadabad in "
                "Kunar province, killed 10 people \u2014 most of them children "
                "\u2014 and wounded 110 on Saturday morning. Officials said "
                "the blast was caused by negligence at the depot.",
                MARGIN, y, RIGHT - MARGIN, size=20)
    y += 12
    rule(d, y, width=1, fill=LIGHT_RULE)
    y += 10
    stat_fnt = font(SANS_BOLD, 18)
    stats = "10 KILLED      •      110 WOUNDED      •      MOSTLY CHILDREN"
    sw = d.textlength(stats, font=stat_fnt)
    d.text(((W - sw) / 2, y), stats, font=stat_fnt, fill=NAVY)
    y += 22

    # ---- Middle row: Taiwan | Ukraine ----------------------------------
    y_mid = y + 22
    rule(d, y_mid - 16, width=2)
    col_w = (RIGHT - MARGIN - 24) // 2
    x2 = MARGIN + col_w + 24

    end_left = story_block(
        d, MARGIN, y_mid, col_w,
        "TAIWAN",
        "Taiwan votes nuclear power back in; KMT keeps Taipei",
        "Voters backed reviving nuclear power in a referendum, about "
        "7.4 million to 4.6 million, ending the nuclear-free policy. The "
        "opposition KMT held Taipei as Chiang Wan-an beat Puma Shen, while "
        "the ruling DPP gained ground, taking Taichung.",
        head_size=29, body_size=18)

    end_right = story_block(
        d, x2, y_mid, col_w,
        "UKRAINE WAR",
        "Record drone night over Russia and Ukraine",
        "Russia said it shot down 1,246 Ukrainian drones overnight, a "
        "record claim that could not be independently verified. Kyiv said "
        "Russia launched 162 drones, and proposed a Black Sea ceasefire so "
        "grain exports can flow.",
        head_size=29, body_size=18)

    y_mid_end = max(end_left, end_right)
    d.line([(MARGIN + col_w + 12, y_mid), (MARGIN + col_w + 12, y_mid_end)],
           fill=LIGHT_RULE, width=1)

    # ---- Bottom row: Middle East | Australia | Markets -----------------
    y_bot = y_mid_end + 28
    rule(d, y_bot - 16, width=2)
    col3 = (RIGHT - MARGIN - 48) // 3
    x_b = MARGIN + col3 + 24
    x_c = MARGIN + 2 * col3 + 48
    for vx in (MARGIN + col3 + 12, MARGIN + 2 * col3 + 36):
        d.line([(vx, y_bot), (vx, 934)], fill=LIGHT_RULE, width=1)

    story_block(
        d, MARGIN, y_bot, col3,
        "MIDDLE EAST",
        "Houthi missile at Riyadh stopped; two aid workers killed in Gaza",
        "Saudi defences stopped a Houthi missile aimed at Riyadh, the "
        "third weapon fired at the kingdom in 72 hours. An Israeli strike "
        "killed two aid workers of M\u00e9decins Sans Fronti\u00e8res in "
        "Gaza City.",
        head_size=21, body_size=14)

    story_block(
        d, x_b, y_bot, col3,
        "AUSTRALIA",
        "Conservatives sweep Victoria, ending 12 years of Labor rule",
        "Australia's conservatives won a landslide in Victoria's state "
        "election. Jess Wilson is set to become premier, ending Labor's "
        "12-year run.",
        head_size=21, body_size=14)

    story_block(
        d, x_c, y_bot, col3,
        "MARKETS",
        "Stocks rebound as AI fears ease; Germany passes record budget",
        "The S&P 500 rose 1.6% and Shanghai jumped 3.7% as markets "
        "recovered. Germany passed a record \u20ac556bn budget for 2027; "
        "Brent held near $91.",
        head_size=21, body_size=14)

    # ---- Footer ---------------------------------------------------------
    rule(d, 946, width=2)
    rule(d, 951, width=1)
    foot_fnt = font(SERIF, 18)
    foot = "All events reported on 28 November 2026"
    fw = d.textlength(foot, font=foot_fnt)
    d.text(((W - fw) / 2, 962), foot, font=foot_fnt, fill=INK)
    src_fnt = font(SANS, 12)
    src = "Sources: AP  •  Reuters  •  CNN  •  Al Jazeera  •  Taiwan Central Election Commission"
    sw = d.textlength(src, font=src_fnt)
    d.text(((W - sw) / 2, 990), src, font=src_fnt, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()

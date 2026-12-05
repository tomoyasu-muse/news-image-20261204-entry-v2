"""Draw the 4 December 2026 newspaper front page, 1024x1024 PNG.

Fresh code written for the v2 entry. No network, no clock, no random
numbers: the same run always writes the same bytes. Layout is built
top to bottom with measured line heights so nothing overlaps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
RED = (158, 27, 27)
NAVY = (23, 54, 93)
GREY = (90, 83, 72)
ORANGE = (214, 110, 30)
SEA = (28, 84, 120)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def caption_strip(draw, x, y, w, text, bg=(20, 20, 20)):
    draw.rectangle([x, y, x + w, y + 22], fill=bg)
    draw.text((x + 8, y + 4), text, font=font(SANS_B, 13),
              fill=(245, 240, 225))


def draw_lead_art(draw, x, y, w, h):
    """Burning town skyline; caption strip at the bottom."""
    draw.rectangle([x, y, x + w, y + h], fill=(38, 32, 28))
    draw.rectangle([x, y, x + w, y + 22], fill=(120, 52, 32))
    heights = [80, 110, 70, 120, 90, 105, 75, 95]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + i * bw
        by = y + h - 22 - bh
        draw.rectangle([bx + 4, by, bx + bw - 4, y + h - 22], fill=(16, 14, 12))
        for wy in range(by + 12, y + h - 34, 24):
            for wx in (bx + 10, bx + bw - 18):
                draw.rectangle([wx, wy, wx + 6, wy + 8], fill=(240, 190, 90))
    for fx, fh in [(x + 40, 34), (x + 150, 44), (x + 250, 30)]:
        base = y + h - 22 - 70
        draw.polygon([(fx, base), (fx + 22, base - fh), (fx + 44, base)],
                     fill=ORANGE)
        draw.polygon([(fx + 10, base), (fx + 22, base - fh + 18),
                      (fx + 34, base)], fill=(240, 200, 60))
    for sx, sy, sr in [(x + 70, y + 34, 18), (x + 200, y + 30, 20)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 145, 135))
    caption_strip(draw, x, y + h - 22, w, "WAMENA, PAPUA HIGHLANDS")


def draw_boat(draw, x, y, w, h):
    """Small pirogue on waves; caption strip at the bottom."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    for wy in (y + h - 52, y + h - 40):
        for wx in range(x, x + w, 34):
            draw.arc([wx, wy, wx + 34, wy + 16], 0, 180, fill=SEA, width=3)
    draw.polygon([(x + 30, y + 16), (x + w - 30, y + 16),
                  (x + w - 52, y + 36), (x + 52, y + 36)], fill=(120, 72, 32))
    draw.polygon([(x + 60, y + 16), (x + 60, y + 2), (x + 64, y + 16)],
                 fill=(90, 60, 40))
    draw.polygon([(x + 64, y + 2), (x + 96, y + 14), (x + 64, y + 14)],
                 fill=(245, 245, 235))
    caption_strip(draw, x, y + h - 22, w, "BARGNY — CANARY ISLANDS ROUTE",
                  bg=NAVY)


def draw_kyiv(draw, x, y, w, h):
    """Kyiv skyline at dusk; caption strip at the bottom."""
    draw.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    draw.polygon([(x + w // 2, y), (x + w - 20, y + h - 22), (x + 20, y + h - 22)],
                 fill=(120, 125, 140))
    for bx, bh in [(x + 10, 40), (x + 70, 55), (x + 150, 45), (x + 220, 60)]:
        draw.rectangle([bx, y + h - 22 - bh, bx + 56, y + h - 22],
                       fill=(24, 26, 34))
        for wy in range(y + h - 22 - bh + 8, y + h - 30, 16):
            draw.rectangle([bx + 10, wy, bx + 16, wy + 6], fill=(240, 200, 90))
    caption_strip(draw, x, y + h - 22, w, "KYIV, 3–4 DECEMBER")


def draw_chip(draw, x, y, w, h):
    """Microchip on a dark board; caption strip at the bottom."""
    draw.rectangle([x, y, x + w, y + h], fill=(22, 30, 44))
    cx, cy = x + w // 2, y + (h - 22) // 2
    for px in range(cx - 44, cx + 45, 18):
        draw.line([(px, y + 4), (px, cy - 26)], fill=(90, 160, 200), width=3)
        draw.line([(px, cy + 26), (px, y + h - 26)], fill=(90, 160, 200), width=3)
    for py in range(cy - 30, cy + 31, 18):
        draw.line([(x + 4, py), (cx - 44, py)], fill=(90, 160, 200), width=3)
        draw.line([(cx + 44, py), (x + w - 4, py)], fill=(90, 160, 200), width=3)
    draw.rectangle([cx - 44, cy - 26, cx + 44, cy + 26], fill=(200, 210, 220),
                   outline=NAVY, width=3)
    draw.rectangle([cx - 20, cy - 11, cx + 20, cy + 11], fill=NAVY)
    draw.text((cx - 14, cy - 8), "AI", font=font(SANS_B, 16), fill=(255, 255, 255))
    caption_strip(draw, x, y + h - 22, w, "BITCOIN ≈ $52,000")


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28
    rx = W - mx

    # ---- Masthead: 14..~205 ----
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 76)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 12), title, font=tf, fill=INK)
    rule(d, mx, 108, rx, 4)
    rule(d, mx, 114, rx, 1)
    date = "FRIDAY, 4 DECEMBER 2026"
    df = font(SANS_B, 40)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 122), date, font=df, fill=RED)
    sub = "ONE IMAGE  •  THE WORLD'S NEWS  •  FRIDAY 4 DECEMBER 2026"
    sf = font(SANS, 17)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 172), sub, font=sf, fill=GREY)

    # ---- Lead: 210..~505 ----
    y = 210
    d.text((mx, y), "INDONESIA  •  PAPUA", font=font(SANS_B, 21), fill=RED)
    hf = font(SERIF_B, 54)
    d.text((mx, 238), "PAPUA RIOTS KILL", font=hf, fill=INK)
    d.text((mx, 298), "AT LEAST 62", font=hf, fill=INK)
    draw_lead_art(d, 668, 238, 328, 140)
    deck = ("Police confirm 62 dead, 69 hurt and more than 11,000 driven "
            "from their homes, as a false report of 18 student deaths "
            "ignites two days of riots.")
    y = para(d, mx, 386, deck, font(SERIF, 23), rx - mx, 30)
    body = ("Wamena was worst hit, with 39 dead. The violence began after "
            "an attack on a student dormitory in Kendari killed one Papuan "
            "student. About 1,900 extra police were sent in.")
    y = para(d, mx, y + 4, body, font(SANS, 19), rx - mx, 25)
    rule(d, mx, 512, rx, 3)

    # ---- Three panels: 528..822 ----
    panels = [
        ("SENEGAL  •  BARGNY", RED, "224 FEARED MISSING AT SEA",
         "A pirogue bound for the Canary Islands ran aground off "
         "Mauritania. Bargny officials say 395 were aboard, 171 "
         "survived. The IOM counts 176 survivors; the toll is "
         "unconfirmed.", draw_boat),
        ("UKRAINE  •  KYIV", NAVY, "KYIV MOURNS AS STRIKES ENTER THIRD DAY",
         "A drone hit the Oasis mall on 3 Dec, killing four, injuring "
         "31. Friday is a day of mourning. Ukraine fired hundreds of "
         "drones at Russia.", draw_kyiv),
        ("UNITED STATES  •  AI", NAVY, "CHIPS SMUGGLED TO CHINA; BITCOIN SLUMPS",
         "Nvidia chief Jensen Huang told a Senate hearing the firm's "
         "AI chips were smuggled to China. The NSA warns AI threatens "
         "encryption.", draw_chip),
    ]
    for (x, w), (label, color, head, text, art) in zip(
            [(mx, 306), (359, 306), (690, 306)], panels):
        rule(d, x, 528, x + w, 4, color=color)
        d.text((x, 538), label, font=font(SANS_B, 17), fill=color)
        y = para(d, x, 564, head, font(SERIF_B, 28), w, 33)
        y = para(d, x, y + 6, text, font(SANS, 16), w, 21)
        art(d, x, 756, w, 66)

    # ---- Ticker: 838..934 ----
    ty = 838
    d.rectangle([mx, ty, rx, ty + 96], fill=INK)
    tick = ("ALSO TODAY — Yoon 30 to 23 years  •  Abby Choi verdicts  •  "
            "Gonzalez returns  •  Carney drops 2030 target  •  Adani "
            "cleared; RBI 6%  •  Norway fund buys UK malls $1.2bn  •  "
            "Bolton faces 5 years")
    para(d, mx + 14, ty + 12, tick, font(SANS_B, 18), rx - mx - 28, 24,
         color=(245, 240, 225))

    # ---- Footer: 950..1010 ----
    rule(d, mx, 950, rx, 1)
    foot = "4 DECEMBER 2026  —  SUMMING UP THE WORLD'S NEWS IN ONE IMAGE"
    ff = font(SANS_B, 17)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 958), foot, font=ff, fill=GREY)
    src = "Sources: Reuters  •  AP  •  AFP  •  BBC  •  IOM  •  Yonhap"
    sf2 = font(SANS, 14)
    sw2 = d.textlength(src, font=sf2)
    d.text(((W - sw2) / 2, 984), src, font=sf2, fill=GREY)
    return img


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out, exist_ok=True)
    img = draw_page()
    img.save(os.path.join(out, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()

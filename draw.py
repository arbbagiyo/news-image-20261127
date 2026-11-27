#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up the world news of
Friday 27 November 2026, for the make.fun news-image-20261127 bounty.

Run:  python3 draw.py        (writes entry.png beside this file)
Deterministic: no randomness, no network, fixed fonts.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 238)      # warm newsprint
INK = (26, 24, 22)           # near-black
RED = (178, 34, 34)          # masthead accent
GRAY = (96, 92, 86)
RULE = (60, 56, 50)

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
DEJA_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns list of lines that each fit max_w."""
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, s, path, size, max_w, max_lines):
    """Shrink font until the wrapped text fits max_lines."""
    while size > 12:
        f = font(path, size)
        if len(wrap(draw, s, f, max_w)) <= max_lines:
            return f
        size -= 2
    return font(path, size)


def centered(draw, s, f, cx, y, fill):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


# ---------------------------------------------------------------- icons
def icon_drone(d, cx, cy, r):
    """Quadcopter drone seen from the front."""
    body = (52, 58, 66)
    d.rounded_rectangle([cx - r * 0.42, cy - r * 0.16, cx + r * 0.42, cy + r * 0.22],
                        radius=r * 0.14, fill=body)
    for sx in (-1, 1):
        for sy in (-1, 1):
            ax, ay = cx + sx * r * 0.62, cy + sy * r * 0.42
            d.line([cx + sx * r * 0.3, cy + sy * r * 0.1, ax, ay], fill=body, width=int(r * 0.1))
            d.ellipse([ax - r * 0.26, ay - r * 0.1, ax + r * 0.26, ay + r * 0.1], fill=(30, 32, 36))
    d.ellipse([cx - r * 0.11, cy + r * 0.02, cx + r * 0.11, cy + r * 0.24], fill=(200, 40, 40))
    d.ellipse([cx - r * 0.045, cy + r * 0.08, cx + r * 0.045, cy + r * 0.17], fill=(255, 255, 255))


def icon_flag(d, cx, cy, r):
    """White flag on a pole (peace talks)."""
    pole = (90, 70, 50)
    d.rectangle([cx - r * 0.55, cy - r * 0.75, cx - r * 0.42, cy + r * 0.8], fill=pole)
    d.ellipse([cx - r * 0.62, cy - r * 0.88, cx - r * 0.35, cy - r * 0.62], fill=(180, 140, 40))
    flag = [(cx - r * 0.42, cy - r * 0.72), (cx + r * 0.72, cy - r * 0.58),
            (cx + r * 0.58, cy - r * 0.2), (cx + r * 0.72, cy + r * 0.08),
            (cx - r * 0.42, cy - r * 0.02)]
    d.polygon(flag, fill=(255, 255, 255), outline=(150, 150, 150), width=3)


def icon_missile_stop(d, cx, cy, r):
    """Missile with a red no-entry ring over it."""
    body = (70, 80, 92)
    tip = (cx + r * 0.62, cy - r * 0.62)
    d.polygon([(cx - r * 0.5, cy + r * 0.28), (cx + r * 0.3, cy - r * 0.52),
               tip, (cx + r * 0.52, cy - r * 0.3), (cx - r * 0.28, cy + r * 0.5)], fill=body)
    d.polygon([(cx - r * 0.5, cy + r * 0.28), (cx - r * 0.72, cy + r * 0.62),
               (cx - r * 0.28, cy + r * 0.5)], fill=(200, 60, 50))
    d.polygon([(cx - r * 0.28, cy + r * 0.5), (cx - r * 0.3, cy + r * 0.78),
               (cx - r * 0.02, cy + r * 0.6)], fill=(200, 60, 50))
    d.polygon([(cx - r * 0.55, cy + r * 0.55), (cx - r * 0.85, cy + r * 0.85),
               (cx - r * 0.35, cy + r * 0.75)], fill=(240, 150, 40))
    d.ellipse([cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8],
              outline=(205, 35, 35), width=int(r * 0.16))
    d.line([cx - r * 0.56, cy + r * 0.56, cx + r * 0.56, cy - r * 0.56],
           fill=(205, 35, 35), width=int(r * 0.16))


def icon_bank(d, cx, cy, r):
    """Classical bank building with a euro sign."""
    stone = (96, 110, 130)
    d.polygon([(cx - r * 0.78, cy - r * 0.28), (cx + r * 0.78, cy - r * 0.28),
               (cx, cy - r * 0.78)], fill=stone)
    d.rectangle([cx - r * 0.78, cy - r * 0.28, cx + r * 0.78, cy - r * 0.14], fill=stone)
    for i in range(4):
        x = cx - r * 0.66 + i * r * 0.44
        d.rectangle([x, cy - r * 0.06, x + r * 0.2, cy + r * 0.48], fill=stone)
    d.rectangle([cx - r * 0.82, cy + r * 0.52, cx + r * 0.82, cy + r * 0.66], fill=stone)
    d.rectangle([cx - r * 0.7, cy + r * 0.7, cx + r * 0.7, cy + r * 0.82], fill=stone)
    f = font(DEJA_BOLD, int(r * 0.62))
    centered(d, "€", f, cx, cy - r * 0.72, (250, 246, 238))


def icon_virus(d, cx, cy, r):
    """Virus particle with spikes."""
    import math
    col = (150, 60, 140)
    for k in range(8):
        a = k * math.pi / 4
        x1, y1 = cx + math.cos(a) * r * 0.55, cy + math.sin(a) * r * 0.55
        x2, y2 = cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82
        d.line([x1, y1, x2, y2], fill=col, width=int(r * 0.09))
        d.ellipse([x2 - r * 0.11, y2 - r * 0.11, x2 + r * 0.11, y2 + r * 0.11], fill=col)
    d.ellipse([cx - r * 0.58, cy - r * 0.58, cx + r * 0.58, cy + r * 0.58], fill=col)
    for dx, dy, rr in [(-0.22, -0.15, 0.1), (0.18, 0.05, 0.13), (-0.05, 0.28, 0.09), (0.25, -0.3, 0.08)]:
        d.ellipse([cx + (dx - rr) * r, cy + (dy - rr) * r, cx + (dx + rr) * r, cy + (dy + rr) * r],
                  fill=(230, 190, 225))


def icon_storm(d, cx, cy, r):
    """Storm cloud with rain and a lightning bolt."""
    cloud = (86, 98, 116)
    d.ellipse([cx - r * 0.78, cy - r * 0.5, cx - r * 0.05, cy + r * 0.12], fill=cloud)
    d.ellipse([cx - r * 0.35, cy - r * 0.72, cx + r * 0.4, cy + r * 0.1], fill=cloud)
    d.ellipse([cx + r * 0.05, cy - r * 0.48, cx + r * 0.78, cy + r * 0.12], fill=cloud)
    d.rectangle([cx - r * 0.72, cy - r * 0.18, cx + r * 0.72, cy + r * 0.1], fill=cloud)
    for i, dx in enumerate((-0.55, -0.2, 0.45)):
        d.line([cx + dx * r, cy + r * 0.28, cx + (dx - 0.12) * r, cy + r * 0.55],
               fill=(60, 110, 190), width=int(r * 0.09))
    bolt = [(cx + r * 0.18, cy + r * 0.18), (cx - r * 0.08, cy + r * 0.58),
            (cx + r * 0.1, cy + r * 0.58), (cx - r * 0.14, cy + r * 0.92),
            (cx + r * 0.34, cy + r * 0.5), (cx + r * 0.16, cy + r * 0.5)]
    d.polygon(bolt, fill=(245, 180, 30))


STORIES = [
    ("MIDDLE EAST", icon_drone, (250, 232, 220),
     "Drone strike in Kuwait kills two Italians",
     "Two Italian workers die in an Iranian drone attack."),
    ("DIPLOMACY", icon_flag, (224, 238, 250),
     "Trump urges Putin to end the war",
     "US president presses Moscow to stop the fighting."),
    ("ASIA", icon_missile_stop, (250, 226, 226),
     "North Korea halts missiles to Russia",
     "Pyongyang pauses arms shipments amid tensions."),
    ("EUROPE", icon_bank, (226, 234, 246),
     "De Cos to lead ECB as Ukraine loan stalls",
     "EU leaders pick a new central bank chief; aid blocked."),
    ("AFRICA · HEALTH", icon_virus, (244, 228, 244),
     "Congo Ebola cases pass 12,000",
     "Outbreak grows as fighting disrupts aid work."),
    ("AMERICAS · WEATHER", icon_storm, (224, 240, 238),
     "Thanksgiving storm batters US East Coast",
     "Flooding and flight delays hit holiday travel."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    centered(d, "THE WORLD TODAY", font(SERIF_BOLD, 78), W // 2, 26, INK)
    d.rectangle([40, 122, W - 40, 126], fill=RULE)
    d.rectangle([40, 130, W - 40, 132], fill=RULE)

    # --- date band -----------------------------------------------------
    date_s = "Friday, 27 November 2026"
    f_date = fit_font(d, date_s, SANS_BLACK, 58, W - 120, 1)
    centered(d, date_s, f_date, W // 2, 146, RED)
    sub = "The day's world news, summed up on one page"
    centered(d, sub, font(SANS_REG, 24), W // 2, 216, GRAY)
    d.rectangle([40, 256, W - 40, 258], fill=RULE)

    # --- story panels --------------------------------------------------
    margin, gap = 40, 24
    pw = (W - 2 * margin - gap) // 2          # panel width 460
    ph = 222                                   # panel height
    rows_y = [272, 272 + ph + 16, 272 + 2 * (ph + 16)]

    for i, (tag, icon, tint, head, subline) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (pw + gap)
        y = rows_y[row]

        # panel frame + icon tint disc
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=14,
                            fill=(255, 253, 248), outline=(196, 188, 172), width=2)
        icx, icy, ir = x + 92, y + ph // 2 + 6, 62
        d.ellipse([icx - ir - 16, icy - ir - 16, icx + ir + 16, icy + ir + 16], fill=tint)
        icon(d, icx, icy, ir)

        tx = x + 186                     # text column starts here
        tw = x + pw - 16 - tx            # text column width

        # region tag (letterspaced, shrunk to fit the text column)
        tag_s = " ".join(tag)
        tsize = 19
        while tsize > 11 and text_w(d, tag_s, font(SANS_BOLD, tsize)) > tw:
            tsize -= 1
        d.text((tx, y + 14), tag_s, font=font(SANS_BOLD, tsize), fill=RED)

        # headline
        f_head = fit_font(d, head, SANS_BOLD, 33, tw, 3)
        lines = wrap(d, head, f_head, tw)
        ly = y + 44
        for ln in lines:
            d.text((tx, ly), ln, font=f_head, fill=INK)
            ly += int(f_head.size * 1.18)

        # sub-label
        f_sub = fit_font(d, subline, SANS_REG, 21, tw, 2)
        for ln in wrap(d, subline, f_sub, tw):
            d.text((tx, ly + 4), ln, font=f_sub, fill=GRAY)
            ly += int(f_sub.size * 1.2)

    # --- footer --------------------------------------------------------
    foot = "One page, one day: the world's news of 27 November 2026"
    centered(d, foot, font(SANS_REG, 21), W // 2, H - 44, GRAY)

    img.save("/home/hatch/workspace/makefun/news-image-20261127/entry.png", "PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

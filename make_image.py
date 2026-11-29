#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page as entry.png (1024x1024).

Everything is drawn from scratch with PIL: flat panels, simple shapes and
text. No photos, no external assets, no network.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 28, 38)
NAVY = (18, 34, 64)
RED = (178, 34, 44)
GOLD = (201, 138, 20)
TEAL = (16, 105, 110)
GREY = (90, 96, 110)
PANEL = (255, 253, 248)
LINE = (205, 198, 182)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, tag, tag_color, headline, body, head_size=30, body_size=20):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=14, fill=PANEL, outline=LINE, width=2)
    draw.rounded_rectangle((x0, y0, x0 + 190, y0 + 30), radius=8, fill=tag_color)
    draw.text((x0 + 12, y0 + 6), tag, font=font(SANS_B, 17), fill=(255, 255, 255))
    y = y0 + 42
    for line in wrap(draw, headline, font(SERIF_B, head_size), x1 - x0 - 28):
        draw.text((x0 + 14, y), line, font=font(SERIF_B, head_size), fill=INK)
        y += head_size + 5
    y += 4
    for line in wrap(draw, body, font(SANS, body_size), x1 - x0 - 28):
        draw.text((x0 + 14, y), line, font=font(SANS, body_size), fill=(52, 58, 72))
        y += body_size + 6
    return y


def ballot_icon(draw, cx, cy):
    draw.rounded_rectangle((cx - 52, cy - 6, cx + 52, cy + 58), radius=8,
                           fill=(255, 255, 255), outline=NAVY, width=4)
    draw.rectangle((cx - 30, cy - 12, cx + 30, cy - 2), fill=NAVY)
    draw.rectangle((cx - 26, cy - 58, cx + 26, cy - 8), fill=(255, 255, 255),
                   outline=NAVY, width=3)
    draw.line((cx - 14, cy - 34, cx - 4, cy - 22), fill=RED, width=6)
    draw.line((cx - 4, cy - 22, cx + 16, cy - 46), fill=RED, width=6)


def ship_icon(draw, cx, cy):
    draw.polygon([(cx - 58, cy + 18), (cx + 58, cy + 18), (cx + 40, cy + 44),
                  (cx - 40, cy + 44)], fill=TEAL)
    draw.rectangle((cx - 34, cy - 6, cx + 20, cy + 16), fill=NAVY)
    draw.rectangle((cx - 6, cy - 34, cx + 10, cy - 6), fill=RED)
    for dx in (-46, -14, 18):
        draw.arc((cx + dx, cy + 44, cx + dx + 26, cy + 64), 0, 180, fill=TEAL, width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle((0, 0, W, 128), fill=NAVY)
    d.text((36, 18), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 52), fill=(255, 255, 255))
    d.text((38, 84), "Saturday 28 November 2026  ·  the day's world news at a glance",
           font=font(SANS_B, 24), fill=(240, 205, 120))
    d.ellipse((912, 22, 992, 102), outline=(240, 205, 120), width=4)
    d.line((952, 22, 952, 102), fill=(240, 205, 120), width=3)
    d.line((912, 62, 992, 62), fill=(240, 205, 120), width=3)

    # Lead: Taiwan
    panel(d, (24, 142, 612, 458), "LEAD · TAIWAN", RED,
          "Taiwan splits its verdict at the ballot box",
          "The ruling DPP won 10 of 22 local races, its best showing in a "
          "decade, while the KMT held Taipei: Chiang Wan-an beat Puma Shen "
          "53.8% to 45.6%. Voters backed scrapping the nuclear-free policy, "
          "over 7 million voting yes. China sent 33 warplanes and 8 warships "
          "around the island. The last nationwide test before 2028.",
          head_size=36, body_size=20)

    # Ukraine
    panel(d, (632, 142, 1000, 458), "UKRAINE", TEAL,
          "Kyiv offers a Black Sea truce",
          "Ukraine proposed a ceasefire to restart grain exports and awaits "
          "Moscow's reply. Russia says it downed 1,246 Ukrainian drones; "
          "Kyiv says 141 of 162 Russian drones were shot down.",
          head_size=30, body_size=19)
    d.text((646, 424), "Zelensky rebuked Trump's Putin line.",
           font=font(SANS_B, 16), fill=GREY)

    # Middle row
    panel(d, (24, 472, 340, 716), "AFGHANISTAN", GOLD,
          "Blast beside a school kills 7 pupils",
          "An explosion at an explosives depot next to a school in "
          "Asadabad, Kunar, killed seven students and injured up to 99.",
          head_size=26, body_size=18)
    panel(d, (356, 472, 672, 716), "GAZA", RED,
          "Strike kills two MSF medics",
          "An Israeli strike killed two Médecins Sans Frontières staff outside "
          "a Gaza City clinic, the charity says — 17 of its staff have now "
          "died in Gaza.",
          head_size=26, body_size=18)
    panel(d, (688, 472, 1000, 716), "GULF", NAVY,
          "Missile aimed at Riyadh intercepted",
          "Saudi defences destroyed a Houthi cruise missile aimed at Riyadh. "
          "A Saudi strike in Yemen killed 11 people, mostly children.",
          head_size=26, body_size=18)

    # Lower row
    panel(d, (24, 730, 340, 956), "KENYA", TEAL,
          "Cult leader guilty over 123 deaths",
          "A Mombasa court found Paul Mackenzie guilty of manslaughter of 123 "
          "followers told to fast to death in Shakahola forest.",
          head_size=24, body_size=18)
    panel(d, (356, 730, 672, 956), "PERU", GOLD,
          "Helicopter crash kills eight",
          "An air force helicopter crashed in the VRAEM valley, killing "
          "eight; only the pilot survived. El Niño rains flooded cities "
          "in Peru and Ecuador.",
          head_size=24, body_size=18)
    panel(d, (688, 730, 1000, 956), "GERMANY", NAVY,
          "Record €556bn budget passed",
          "The Bundestag approved a record €556 billion budget for 2027, "
          "317 votes to 260, with €210.4 billion in new borrowing.",
          head_size=24, body_size=18)

    # Footer strip
    d.rectangle((0, 968, W, H), fill=NAVY)
    d.text((24, 976), "ALSO TODAY: Victoria's conservatives win in a landslide, ending 12 years of Labor rule",
           font=font(SANS_B, 16), fill=(255, 255, 255))
    d.text((24, 1000), "Spain votes Sunday, PP ahead  ·  Italy reach Davis Cup final  ·  UN warns hunger deepens",
           font=font(SANS_B, 16), fill=(240, 205, 120))

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()

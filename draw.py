#!/usr/bin/env python3
"""Draw the cutest puppy (flat cartoon, 1024x1024) with PIL only.

Original procedural drawing: sky, sun, clouds, garden grass, flowers,
butterfly, and one big puppy front and centre with oversized sparkly eyes,
floppy ears, pink nose, tongue out, and a red collar with a heart tag.
Drawn at 2x then downscaled for smooth edges. Output: entry.png (<1 MiB).
"""
from PIL import Image, ImageDraw

S = 2            # supersample factor
W = H = 1024 * S


def ellipse(d, cx, cy, rx, ry, **kw):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def main():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)

    # ---- sky gradient (soft blue -> pale cream) ----
    top = (168, 216, 246)
    bot = (255, 244, 214)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)],
               fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))

    # ---- sun (top-left) with rays ----
    sx, sy, sr = 170 * S, 150 * S, 78 * S
    for i in range(12):
        import math
        a = math.radians(i * 30)
        x1 = sx + math.cos(a) * (sr + 14 * S)
        y1 = sy + math.sin(a) * (sr + 14 * S)
        x2 = sx + math.cos(a) * (sr + 46 * S)
        y2 = sy + math.sin(a) * (sr + 46 * S)
        d.line([x1, y1, x2, y2], fill=(255, 214, 90), width=10 * S)
    ellipse(d, sx, sy, sr, sr, fill=(255, 214, 90), outline=(244, 183, 40), width=4 * S)

    # ---- clouds ----
    def cloud(cx, cy, s):
        for dx, dy, r in [(-70, 10, 46), (0, -14, 58), (72, 12, 46), (0, 18, 52)]:
            ellipse(d, cx + dx * s, cy + dy * s, r * s, (r * 0.78) * s,
                    fill=(255, 255, 255))
    cloud(760 * S, 120 * S, S)
    cloud(330 * S, 235 * S, 0.7 * S)
    cloud(880 * S, 300 * S, 0.6 * S)

    # ---- grass hills ----
    d.ellipse([-260 * S, 760 * S, 760 * S, 1120 * S], fill=(140, 210, 110))
    d.ellipse([420 * S, 800 * S, 1300 * S, 1160 * S], fill=(120, 198, 96))
    d.rectangle([0, 940 * S, W, H], fill=(104, 188, 88))

    # ---- flowers ----
    def flower(cx, cy, petal, centre):
        for dx, dy in [(0, -16), (15, -5), (9, 13), (-9, 13), (-15, -5)]:
            ellipse(d, cx + dx * S, cy + dy * S, 11 * S, 11 * S, fill=petal)
        ellipse(d, cx, cy, 10 * S, 10 * S, fill=centre)
    flower(120 * S, 900 * S, (255, 150, 180), (255, 214, 90))
    flower(920 * S, 880 * S, (255, 255, 255), (255, 190, 60))
    flower(830 * S, 960 * S, (255, 150, 180), (255, 214, 90))
    flower(210 * S, 980 * S, (255, 255, 255), (255, 190, 60))
    flower(700 * S, 990 * S, (255, 190, 120), (255, 214, 90))

    # ---- butterfly (top-right of puppy) ----
    bx, by = 800 * S, 420 * S
    ellipse(d, bx - 26 * S, by - 18 * S, 26 * S, 20 * S, fill=(186, 140, 240))
    ellipse(d, bx + 26 * S, by - 18 * S, 26 * S, 20 * S, fill=(186, 140, 240))
    ellipse(d, bx - 20 * S, by + 16 * S, 20 * S, 14 * S, fill=(150, 100, 220))
    ellipse(d, bx + 20 * S, by + 16 * S, 20 * S, 14 * S, fill=(150, 100, 220))
    d.line([bx, by - 16 * S, bx, by + 22 * S], fill=(80, 50, 110), width=6 * S)

    # ---- floating hearts ----
    def heart(cx, cy, s, col):
        r = 12 * s
        ellipse(d, cx - r, cy - r * 0.4, r, r, fill=col)
        ellipse(d, cx, cy - r * 0.4, r, r, fill=col)
        d.polygon([(cx - 2 * r, cy), (cx + 2 * r, cy),
                   (cx, cy + 2.2 * r)], fill=col)
    heart(300 * S, 330 * S, S, (255, 120, 150))
    heart(735 * S, 300 * S, 0.8 * S, (255, 150, 175))

    # ---- puppy ----
    cream = (250, 232, 196)
    cream_dark = (238, 214, 168)
    brown = (176, 120, 72)
    brown_dark = (146, 96, 54)
    outline = (120, 82, 52)

    # tail (wagging, right side)
    d.line([690 * S, 700 * S, 760 * S, 640 * S, 800 * S, 560 * S],
           fill=brown, width=34 * S, joint="curve")
    ellipse(d, 800 * S, 550 * S, 34 * S, 30 * S, fill=cream)

    # body
    ellipse(d, 512 * S, 720 * S, 215 * S, 165 * S, fill=cream,
            outline=outline, width=5 * S)
    # belly patch
    ellipse(d, 512 * S, 770 * S, 130 * S, 105 * S, fill=(255, 246, 226))

    # back paws
    ellipse(d, 330 * S, 845 * S, 62 * S, 34 * S, fill=cream_dark,
            outline=outline, width=4 * S)
    ellipse(d, 694 * S, 845 * S, 62 * S, 34 * S, fill=cream_dark,
            outline=outline, width=4 * S)

    # front paws (resting forward)
    ellipse(d, 430 * S, 850 * S, 58 * S, 40 * S, fill=cream,
            outline=outline, width=4 * S)
    ellipse(d, 594 * S, 850 * S, 58 * S, 40 * S, fill=cream,
            outline=outline, width=4 * S)
    for cx in (430 * S, 594 * S):
        d.line([cx - 18 * S, 838 * S, cx - 18 * S, 872 * S],
               fill=outline, width=3 * S)
        d.line([cx + 18 * S, 838 * S, cx + 18 * S, 872 * S],
               fill=outline, width=3 * S)

    # floppy ears (behind head)
    ellipse(d, 330 * S, 430 * S, 62 * S, 128 * S, fill=brown,
            outline=brown_dark, width=4 * S)
    ellipse(d, 694 * S, 430 * S, 62 * S, 128 * S, fill=brown,
            outline=brown_dark, width=4 * S)

    # head
    ellipse(d, 512 * S, 400 * S, 195 * S, 185 * S, fill=cream,
            outline=outline, width=5 * S)

    # brown patch over left eye
    d.pieslice([330 * S, 240 * S, 500 * S, 420 * S], start=180, end=360,
               fill=brown)
    ellipse(d, 415 * S, 330 * S, 82 * S, 78 * S, fill=brown)

    # ---- eyes: big, round, sparkly ----
    for ex, ey in ((428 * S, 395 * S), (600 * S, 395 * S)):
        ellipse(d, ex, ey, 46 * S, 52 * S, fill=(52, 36, 28))
        ellipse(d, ex - 14 * S, ey - 18 * S, 17 * S, 19 * S,
                fill=(255, 255, 255))
        ellipse(d, ex + 16 * S, ey + 16 * S, 7 * S, 8 * S,
                fill=(255, 255, 255))
    # happy eye arcs (eyebrows)
    d.arc([385 * S, 320 * S, 475 * S, 380 * S], start=200, end=340,
          fill=outline, width=5 * S)
    d.arc([555 * S, 320 * S, 645 * S, 380 * S], start=200, end=340,
          fill=outline, width=5 * S)

    # blush cheeks
    ellipse(d, 350 * S, 500 * S, 34 * S, 22 * S, fill=(255, 170, 180))
    ellipse(d, 674 * S, 500 * S, 34 * S, 22 * S, fill=(255, 170, 180))

    # snout + nose + mouth + tongue
    ellipse(d, 512 * S, 510 * S, 88 * S, 62 * S, fill=(255, 246, 226),
            outline=outline, width=4 * S)
    # nose
    d.polygon([(478 * S, 478 * S), (546 * S, 478 * S), (512 * S, 508 * S)],
              fill=(70, 45, 40))
    ellipse(d, 494 * S, 480 * S, 10 * S, 6 * S, fill=(255, 255, 255))
    # mouth
    d.arc([470 * S, 505 * S, 512 * S, 560 * S], start=20, end=160,
          fill=outline, width=5 * S)
    d.arc([512 * S, 505 * S, 554 * S, 560 * S], start=20, end=160,
          fill=outline, width=5 * S)
    # tongue (happy, sticking out)
    d.rounded_rectangle([486 * S, 540 * S, 538 * S, 610 * S], radius=24 * S,
                        fill=(255, 130, 160), outline=outline, width=4 * S)
    d.line([512 * S, 556 * S, 512 * S, 596 * S], fill=(220, 90, 120),
           width=4 * S)

    # ---- red collar + heart tag ----
    d.arc([350 * S, 540 * S, 674 * S, 640 * S], start=10, end=170,
          fill=(214, 48, 64), width=26 * S)
    ellipse(d, 512 * S, 636 * S, 26 * S, 26 * S, fill=(255, 214, 90),
            outline=(200, 150, 30), width=3 * S)
    heart(512 * S, 664 * S, 0.9 * S, (214, 48, 64))

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", optimize=True)
    print("saved entry.png 1024x1024")


if __name__ == "__main__":
    main()

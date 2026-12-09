"""Render an Open Graph card for one project. Style matches the existing cards:
near-black field, warm glow, particle dust, mono labels, condensed title."""
import random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import build as v1

W, H = 1200, 630
INK = (11, 10, 9)
PAPER = (239, 234, 224)
PAPER2 = (207, 200, 187)
DIM = (140, 134, 126)
ACCENT = (255, 90, 31)
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf"

def tracked(d, xy, text, font, fill, tracking=3.0):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + tracking
    return x

def card(p, total):
    base = Image.new("RGB", (W, H), INK)
    # warm glow, right of centre
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.42, -H * 0.35, W * 1.18, H * 1.25], fill=110)
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    warm = Image.new("RGB", (W, H), (72, 30, 12))
    base = Image.composite(warm, base, glow.point(lambda v: int(v * 0.55)))
    # particle dust
    rnd = random.Random(hash(p["slug"]) & 0xFFFF)
    dust = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dust)
    for _ in range(320):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.choice([0.6, 0.9, 1.2, 1.8, 2.6])
        a = rnd.randint(40, 190)
        c = ACCENT if rnd.random() < 0.14 else PAPER
        dd.ellipse([x - r, y - r, x + r, y + r], fill=c + (a,))
    base = Image.alpha_composite(base.convert("RGBA"), dust).convert("RGB")
    d = ImageDraw.Draw(base)
    mono = ImageFont.truetype(MONO, 15)
    mono_s = ImageFont.truetype(MONO, 14)
    title_f = ImageFont.truetype(SANS_B, 74)
    tag_f = ImageFont.truetype(SANS, 31)
    met_f = ImageFont.truetype(SANS_B, 36)
    # brand
    d.ellipse([64, 62, 76, 74], fill=ACCENT)
    tracked(d, (90, 58), "ADHAM TAMER", mono, DIM, 4.2)
    # case index, right aligned
    idx = f"CASE {p['n']} / {total:02d}"
    wtxt = sum(d.textlength(c, font=mono_s) + 4.2 for c in idx)
    tracked(d, (W - 72 - wtxt, 58), idx, mono_s, DIM, 4.2)
    # title
    d.text((62, 196), p["title"].upper(), font=title_f, fill=PAPER)
    # tagline, wrapped
    words, lines, cur = p["tagline"].split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=tag_f) > 880:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    y = 300
    for ln in lines[:3]:
        d.text((64, y), ln, font=tag_f, fill=PAPER2); y += 40
    # metric, bottom right
    m = p["metric"]; ml = p["metric_label"].upper()
    d.text((W - 72 - d.textlength(m, font=met_f), 500), m, font=met_f, fill=ACCENT)
    lab = ml
    wl = sum(d.textlength(c, font=mono_s) + 4.0 for c in lab)
    tracked(d, (W - 72 - wl, 552), lab, mono_s, DIM, 4.0)
    # footer
    tracked(d, (64, 556), "AI ENGINEER · ISMAILIA, EGYPT", mono_s, DIM, 4.2)
    return base

if __name__ == "__main__":
    slug = sys.argv[1]
    p = next(x for x in v1.PROJECTS if x["slug"] == slug)
    card(p, len(v1.PROJECTS)).save(f"og-{slug}.jpg", quality=88, optimize=True)
    print("wrote", f"og-{slug}.jpg")

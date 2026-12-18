#!/usr/bin/env python3
"""Compose a draft 1280x720 YouTube thumbnail from assets + text.

Layouts:
  hero       centre hero image, headline above (or --text-pos bottom)
  versus     two images side by side with red divider, X over right
  face-left  cutout face/person left, hero right, headline top
  data       full-bleed graph, headline top-left

Examples:
  python compose_thumbnail.py --layout hero --bg "#F5F5F5" --hero logo.png \
      --text "i switched" --highlight switched --out thumb.png
  python compose_thumbnail.py --layout versus --hero m1.png --hero2 snap.png \
      --text "100% vs 3%" --out vs.png
"""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1280, 720
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf",
    "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def load_font(path, size):
    for c in ([path] if path else []) + FONT_CANDIDATES:
        try:
            return ImageFont.truetype(c, size)
        except Exception:
            continue
    return ImageFont.load_default()


def fit(img, max_w, max_h):
    img = img.convert("RGBA")
    r = min(max_w / img.width, max_h / img.height)
    return img.resize((int(img.width * r), int(img.height * r)), Image.LANCZOS)


def shadow(canvas, img, pos, blur=24, alpha=110):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.putalpha(img.getchannel("A").point(lambda v: min(v, alpha)))
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(sh, (pos[0], pos[1] + 14))
    canvas.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))


def draw_headline(canvas, text, highlight, hl_color, color, font_path, y, x=None, size=170,
                  stroke=0, stroke_color="black", max_w=None):
    d = ImageDraw.Draw(canvas)
    max_w = max_w or int(W * .92)
    font = load_font(font_path, size)
    while d.textlength(text, font=font) > max_w and size > 40:
        size -= 6
        font = load_font(font_path, size)
    words = text.split(" ")
    space = d.textlength(" ", font=font)
    total = sum(d.textlength(w, font=font) for w in words) + space * (len(words) - 1)
    cx = x if x is not None else (W - total) / 2
    for w in words:
        hit = highlight and highlight.lower() in w.lower()
        d.text((cx, y), w, font=font, fill=hl_color if hit else color,
               stroke_width=stroke, stroke_fill=stroke_color)
        if hit:  # red underline accent
            uw = d.textlength(w, font=font)
            d.line([(cx, y + size * 1.12), (cx + uw, y + size * 1.1)], fill=hl_color, width=max(6, size // 18))
        cx += d.textlength(w, font=font) + space
    return size


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--layout", choices=["hero", "versus", "face-left", "data"], default="hero")
    p.add_argument("--bg", default="#F5F5F5", help="hex colour or image path")
    p.add_argument("--hero"); p.add_argument("--hero2"); p.add_argument("--face")
    p.add_argument("--text", default="")
    p.add_argument("--highlight", default="")
    p.add_argument("--highlight-color", default="#E5322D")
    p.add_argument("--text-color", default="")
    p.add_argument("--text-pos", choices=["top", "bottom"], default="bottom")
    p.add_argument("--font", default="")
    p.add_argument("--arrow", action="store_true", help="red arrow toward hero")
    p.add_argument("--out", default="thumbnail.png")
    a = p.parse_args()

    dark = False
    if a.bg.startswith("#"):
        canvas = Image.new("RGBA", (W, H), a.bg)
        v = a.bg.lstrip("#"); dark = sum(int(v[i:i+2], 16) for i in (0, 2, 4)) < 300
    else:
        canvas = Image.open(a.bg).convert("RGBA").resize((W, H)); dark = True
    tcolor = a.text_color or ("white" if dark else "#111111")
    stroke = 8 if dark else 0
    ty = 40 if a.text_pos == "top" or a.layout in ("data", "face-left") else 455

    if a.layout == "hero" and a.hero:
        h = fit(Image.open(a.hero), 520, 400 if a.text_pos == "bottom" else 520)
        pos = ((W - h.width) // 2, 40 if a.text_pos == "bottom" else H - h.height - 30)
        shadow(canvas, h, pos); canvas.alpha_composite(h, pos)
    elif a.layout == "versus":
        d = ImageDraw.Draw(canvas)
        d.rectangle([W // 2, 0, W, H], fill="#2A0508")
        d.rectangle([0, 0, W // 2, H], fill="#06132B")
        d.line([(W // 2, 0), (W // 2, H)], fill="white", width=4)
        for img, cx in ((a.hero, W // 4), (a.hero2, 3 * W // 4)):
            if img:
                h = fit(Image.open(img), 440, 360)
                canvas.alpha_composite(h, (cx - h.width // 2, 270))
        if a.hero2:  # red X on loser
            d.line([(3 * W // 4 - 180, 250), (3 * W // 4 + 180, 650)], fill="#FF2B2B", width=26)
            d.line([(3 * W // 4 + 180, 250), (3 * W // 4 - 180, 650)], fill="#FF2B2B", width=26)
        ty = 30
    elif a.layout == "face-left":
        if a.face:
            f = fit(Image.open(a.face), 560, 620)
            canvas.alpha_composite(f, (0, H - f.height))
        if a.hero:
            h = fit(Image.open(a.hero), 480, 380)
            pos = (W - h.width - 60, H - h.height - 40)
            shadow(canvas, h, pos); canvas.alpha_composite(h, pos)
    elif a.layout == "data" and a.hero:
        g = Image.open(a.hero).convert("RGBA").resize((W, H))
        canvas.alpha_composite(g)

    if a.arrow:
        d = ImageDraw.Draw(canvas)
        d.line([(900, 330), (780, 420)], fill="#E5322D", width=14)
        d.polygon([(760, 435), (800, 385), (830, 440)], fill="#E5322D")

    if a.text:
        x = 40 if a.layout in ("data", "face-left") else None
        draw_headline(canvas, a.text, a.highlight, a.highlight_color, tcolor, a.font, ty, x=x,
                      size=150 if a.layout != "versus" else 120, stroke=stroke,
                      max_w=int(W * .6) if a.layout == "face-left" else None)
    canvas.convert("RGB").save(a.out, quality=92)
    print("saved", a.out)


if __name__ == "__main__":
    main()

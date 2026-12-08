#!/usr/bin/env python3
"""Finish pass for the scary FLOOR ZERO covers.
usage (repo root): python3 examples/floor-zero-part1/tools/finish_covers.py examples/floor-zero-part1 [out_dir]
reads  <ep>/covers/drafts/scary_raw/raw_<id>.png + positions.json (from skill/vote-loop-series/scripts/render_covers.py)
writes <ep>/covers/cover_<id>_1080x1920.png and cover_<id>_1080x1350.png
Seeded, no gore: darkness, eyes, a half-dead light, a tilt, grain, edge fringing, glitched cracked text.
Safe zones at 1080x1920: 120 px from the sides, nothing above y=270 or below y=1515."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

EP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'series-3d/ep01')
RAW = os.path.join(EP, 'covers', 'drafts', 'scary_raw')
OUT = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(EP, 'covers')   # optional 2nd arg: another output folder
FONT = os.path.join(EP, 'fonts', 'Anton-Regular.ttf')
W, H = 1080, 1920
SAFE = (120, 270, 960, 1515)
os.makedirs(OUT, exist_ok=True)
POS = json.load(open(os.path.join(RAW, 'positions.json')))
COVERS = {   # lines, tilt (deg), crop y0 for 4:5, extras
    'A': {'lines': ["DON'T TURN", 'AROUND'], 'tilt': -2.2, 'crop': 210},
    'B': {'lines': ['NEVER', 'PRESS 0'], 'tilt': 2.0, 'crop': 210},
    'C': {'lines': ["IT'S BELOW", 'YOU'], 'tilt': -3.0, 'crop': 210},
}


def glow_dot(img, xy, r_core, r_glow, col, a_glow):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x, y = xy
    d.ellipse((x - r_glow, y - r_glow * .6, x + r_glow, y + r_glow * .6), fill=col + (a_glow,))
    lay = lay.filter(ImageFilter.GaussianBlur(r_glow * .45))
    d = ImageDraw.Draw(lay); d.ellipse((x - r_core * 1.5, y - r_core * .8, x + r_core * 1.5, y + r_core * .8), fill=(245, 252, 255, 255))
    img.alpha_composite(lay)


def eyes_and_silhouette(img, eyes, scale=1.0, alpha=1.0):
    """Sharp bright eyes + a faint cold rim that suggests the head and shoulders around them."""
    (x1, y1), (x2, y2) = eyes
    sp = abs(x2 - x1); cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    rim = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(rim)
    hw, hh = sp * 1.35, sp * 1.75
    d.ellipse((cx - hw, cy - hh * .62, cx + hw, cy + hh * 1.05), outline=(120, 190, 200, int(70 * alpha)), width=max(2, int(sp * .06)))
    d.arc((cx - sp * 3.4, cy + hh * .9, cx + sp * 3.4, cy + hh * 4.5), 200, 340, fill=(120, 190, 200, int(45 * alpha)), width=max(2, int(sp * .06)))
    img.alpha_composite(rim.filter(ImageFilter.GaussianBlur(max(2, sp * .08))))
    for e in eyes:
        glow_dot(img, e, max(4, sp * .11 * scale), sp * .9 * scale, (200, 235, 255), int(150 * alpha))


def light_streak(img, thresh=225, strength=.55):
    """Anamorphic streak on the brightest light (the half-dead lamp)."""
    a = np.asarray(img.convert('L'), dtype=np.float32)
    m = np.asarray(Image.fromarray(((a > thresh) * 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR), dtype=np.float32)
    k = np.exp(-np.linspace(-3, 3, 41) ** 2); k /= k.sum()                # wide horizontal kernel only
    m = np.apply_along_axis(lambda r: np.convolve(r, k, mode='same'), 1, m) * 3
    s = np.asarray(Image.fromarray(np.clip(m, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), dtype=np.float32) / 255 * strength
    rgb = np.asarray(img.convert('RGB'), dtype=np.float32)
    rgb += s[..., None] * np.array([150, 220, 230])
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert('RGBA')


def counter_glitch(img, xy, rng):
    """C: the -1 tears into RGB slices."""
    x, y = map(int, xy)
    box = (max(0, x - 300), max(0, y - 170), min(W, x + 330), min(H, y + 170))
    reg = img.crop(box).convert('RGB'); r, g, b = reg.split()
    reg = Image.merge('RGB', (ImageChops.offset(r, -14, 0), g, ImageChops.offset(b, 12, 0)))
    for _ in range(6):
        y0 = rng.integers(0, reg.height - 18); hgt = rng.integers(6, 18); dx = int(rng.integers(-40, 40))
        band = reg.crop((0, y0, reg.width, y0 + hgt)); reg.paste(ImageChops.offset(band, dx, 0), (0, y0))
    img.paste(reg.convert('RGBA'), box[:2])


def reflected_eyes(img, center, rng):
    """C: the eyes reflected in the black glass of the counter (it stands behind you)."""
    cx, cy = center
    ghost = Image.new('RGBA', img.size, (0, 0, 0, 0))
    eyes_and_silhouette(ghost, [(cx - 52, cy), (cx + 52, cy)], scale=1.1, alpha=.95)
    ghost = ghost.filter(ImageFilter.GaussianBlur(1.2))
    a = np.asarray(ghost, dtype=np.float32); a[..., 3] *= .85
    img.alpha_composite(Image.fromarray(a.astype(np.uint8)))


def grade(img, rng):
    a = np.asarray(img.convert('RGB'), dtype=np.float32) / 255
    a = np.clip(a, 0, 1) ** 1.12                                       # crush toward near-black
    a = a * np.array([.80, .98, 1.04]) + np.array([0, .006, .012]) * (1 - a)   # cold blue-green, cool shadows
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * .47) / (H / 2)) ** 2)
    a *= np.clip(1.08 - .82 * r ** 1.7, .1, 1)[..., None]               # heavy vignette
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')


def film(img, rng):
    out = img.convert('RGB')
    rr, gg, bb = out.split()                                          # edge fringing (chromatic aberration)
    def zoom(ch, k):
        z = ch.resize((int(W * k), int(H * k)), Image.BICUBIC); ox, oy = (z.width - W) // 2, (z.height - H) // 2
        return z.crop((ox, oy, ox + W, oy + H))
    out = Image.merge('RGB', (zoom(rr, 1.007), gg, zoom(bb, 1.0)))
    g = rng.normal(0, 8.5, (H, W, 1)).astype(np.float32)                # film grain
    a = np.asarray(out, dtype=np.float32) + g
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')


def tilt(img, deg):
    z = img.rotate(deg, resample=Image.BICUBIC, expand=False)
    k = 1.085; z = z.resize((int(W * k), int(H * k)), Image.BICUBIC); ox, oy = (z.width - W) // 2, (z.height - H) // 2
    return z.crop((ox, oy, ox + W, oy + H))


def map_tilt(pt, deg):   # where a point lands after tilt()
    import math
    x, y = pt[0] - W / 2, pt[1] - H / 2; t = math.radians(deg)
    xr, yr = x * math.cos(t) + y * math.sin(t), -x * math.sin(t) + y * math.cos(t)
    return (xr * 1.085 + W / 2, yr * 1.085 + H / 2)


def glitch_text(img, lines, rng):
    """Cracked white letters with a red/green offset, a dark glow and two torn slices."""
    d = ImageDraw.Draw(img); size = 158
    while True:
        f = ImageFont.truetype(FONT, size)
        widths = [d.textbbox((0, 0), s, font=f)[2] for s in lines]
        if max(widths) <= SAFE[2] - SAFE[0] - 60 or size < 80: break
        size -= 6
    lh = int(size * 1.02); top = 300
    mask = Image.new('L', img.size, 0); md = ImageDraw.Draw(mask)
    for i, s in enumerate(lines):
        bb = md.textbbox((0, 0), s, font=f); x = (W - (bb[2] - bb[0])) // 2 - bb[0]
        md.text((x, top + i * lh), s, font=f, fill=255)
    bbox = mask.getbbox()
    assert bbox[0] >= SAFE[0] and bbox[2] <= SAFE[2] and bbox[1] >= SAFE[1] and bbox[3] <= SAFE[3], bbox
    # cracks: thin jagged dark lines, only inside the letters
    cr = Image.new('L', img.size, 0); cd = ImageDraw.Draw(cr)
    for _ in range(4):
        x, y = rng.integers(bbox[0], bbox[2]), rng.integers(bbox[1], bbox[3]); pts = [(x, y)]
        for _ in range(9):
            x += int(rng.integers(-55, 55)); y += int(rng.integers(-28, 34)); pts.append((x, y))
        cd.line(pts, fill=255, width=3)
    letters = ImageChops.subtract(mask, cr)
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0)); shadow.putalpha(mask.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .95)))
    img.alpha_composite(shadow); img.alpha_composite(shadow)
    for col, dx in [((255, 30, 50), -9), ((40, 255, 160), 9)]:
        lay = Image.new('RGBA', img.size, col + (0,)); lay.putalpha(ImageChops.offset(letters, dx, 0).point(lambda v: int(v * .72)))
        img.alpha_composite(lay)
    white = Image.new('RGBA', img.size, (240, 244, 246, 0)); white.putalpha(letters)
    for _ in range(1):   # one torn horizontal slice (shifted, never erased)
        y0 = int(rng.integers(bbox[1] + 20, bbox[3] - 40)); h = int(rng.integers(8, 16)); dx = int(rng.integers(12, 22)) * (1 if rng.random() < .5 else -1)
        band = white.crop((0, y0, W, y0 + h)); white.paste(ImageChops.offset(band, dx, 0), (0, y0))
    img.alpha_composite(white)
    return bbox


PART = 'PART 1'


def part_tag(img, y_bottom):
    """Small glitched PART tag, centred, matching the title letters (red/green offset, dark glow)."""
    f = ImageFont.truetype(FONT, 64)
    mask = Image.new('L', img.size, 0); md = ImageDraw.Draw(mask)
    bb = md.textbbox((0, 0), PART, font=f); x = (W - (bb[2] - bb[0])) // 2 - bb[0]; y = y_bottom - (bb[3] - bb[1]) - bb[1]
    md.text((x, y), PART, font=f, fill=255)
    box = mask.getbbox()
    assert box[0] >= SAFE[0] and box[2] <= SAFE[2] and box[1] >= SAFE[1] and box[3] <= SAFE[3], box
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0)); shadow.putalpha(mask.filter(ImageFilter.GaussianBlur(16)))
    img.alpha_composite(shadow); img.alpha_composite(shadow)
    for col, dx in [((255, 30, 50), -4), ((40, 255, 160), 4)]:
        lay = Image.new('RGBA', img.size, col + (0,)); lay.putalpha(ImageChops.offset(mask, dx, 0).point(lambda v: int(v * .7)))
        img.alpha_composite(lay)
    white = Image.new('RGBA', img.size, (240, 244, 246, 0)); white.putalpha(mask); img.alpha_composite(white)
    ImageDraw.Draw(img).line((box[0] - 26, box[3] + 16, box[2] + 26, box[3] + 16), fill=(225, 35, 45), width=4)   # thin red rule under it
    return (box[0] - 26, box[1], box[2] + 26, box[3] + 18)


for cid, c in COVERS.items():
    rng = np.random.default_rng({'A': 11, 'B': 22, 'C': 33}[cid])
    img = Image.open(os.path.join(RAW, f'raw_{cid}.png')).convert('RGBA')
    p = POS[cid]
    REFL = (p['counter'][0] + 300, p['counter'][1] - 70)                  # C: eyes reflected in the glass, beside the -1
    if cid == 'C':
        counter_glitch(img, p['counter'], rng)
    img = grade(img, rng)                                                # darkness first, then the lights stay bright
    if cid == 'C':
        reflected_eyes(img, REFL, rng)
        red = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(red).ellipse((520, -200, 1300, 520), fill=(255, 30, 20, 80))
        img.alpha_composite(red.filter(ImageFilter.GaussianBlur(120)))          # the emergency light, top right
    else:
        eyes_and_silhouette(img, p['eyes'], scale=1.5 if cid == 'B' else 1.0)
    if cid == 'B':   # the glowing 0 button in front: find it in the raw frame and give its glow back
        raw = np.asarray(Image.open(os.path.join(RAW, 'raw_B.png')).convert('RGB'), dtype=np.float32)
        ys, xs = np.nonzero((raw[1000:, 600:, 1] > 150) & (raw[1000:, 600:, 1] > raw[1000:, 600:, 0] + 25))
        bx, by = 600 + xs.mean(), 1000 + ys.mean()
        g = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((bx - 150, by - 150, bx + 150, by + 150), fill=(70, 255, 150, 120))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
        f0 = ImageFont.truetype(FONT, 120); d0 = ImageDraw.Draw(img); bb0 = d0.textbbox((0, 0), '0', font=f0)
        d0.text((bx - (bb0[2] + bb0[0]) / 2, by - (bb0[3] + bb0[1]) / 2), '0', font=f0, fill=(215, 255, 230, 235))
    img = light_streak(img)
    img = tilt(img, c['tilt'])
    img = film(img, rng)
    bbox = glitch_text(img, c['lines'], rng)
    tag = part_tag(img, 1440)
    img = img.convert('RGB'); img.save(os.path.join(OUT, f'cover_{cid}_1080x1920.png'))
    y0 = c['crop']; crop = img.crop((0, y0, W, y0 + 1350))
    assert bbox[1] - y0 >= 60, (cid, 'text too close to the top of the 4:5 crop')
    assert tag[3] <= y0 + 1350 - 60, (cid, 'PART tag outside the 4:5 crop', tag)
    eyes = [map_tilt(e, -c['tilt']) for e in p['eyes']] if p['eyes'] else [map_tilt(REFL, -c['tilt'])]
    assert all(e[1] > bbox[3] + 40 for e in eyes), (cid, 'the text covers the eyes', bbox, eyes)
    assert all(y0 + 60 <= e[1] <= y0 + 1350 - 60 for e in eyes), (cid, 'eyes outside the 4:5 crop', eyes)
    crop.save(os.path.join(OUT, f'cover_{cid}_1080x1350.png')); print(cid, 'text', bbox, 'part', tag, 'eyes', [tuple(map(int, e)) for e in eyes])

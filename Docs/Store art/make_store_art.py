#!/usr/bin/env python3
"""Draws the Meta Horizon Store art as SVG and exports each PNG at the size the store asks for.

Run: python3 "Docs/Store art/make_store_art.py"   (needs Google Chrome and Swift, both already on this Mac)
"""
import math, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR, PNG_DIR = os.path.join(HERE, "svg"), os.path.join(HERE, "png")
LAUNCHER = os.path.join(HERE, "../../Assets/FloorFracture/Editor/Launcher")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TITLE = "Floor Fracture"  # must match the store title exactly

# Isometric emblem: a 3x3 glass-tile slab split by a glowing crack, the right half dropping away.
C, S, T = math.cos(math.radians(30)), .5, .3
CRACK = [(1.62, 0), (1.36, .55), (1.72, .95), (1.30, 1.55), (1.64, 1.98), (1.40, 2.45), (1.56, 3)]

def iso(x, y, z=0.):
    return ((x - y) * C * 100, ((x + y) * S - z) * 100)

def drop(x, y, z=0.):  # the broken half slides out and sags towards the viewer
    return iso(x + .26, y + .04, z - .12 - .07 * y)

def pts(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)

def poly(points, fill, extra=""):
    return f'<polygon points="{pts(points)}" fill="{fill}" {extra}/>'

def seams(top, proj, uid):
    lines = [(proj(k, 0), proj(k, 3)) for k in (1, 2)] + [(proj(0, k), proj(3, k)) for k in (1, 2)]
    body = "".join(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>' for a, b in lines)
    return (f'<clipPath id="{uid}"><polygon points="{pts(top)}"/></clipPath>'
            f'<g clip-path="url(#{uid})" stroke="#16303a" stroke-width="3.2" opacity=".75">{body}</g>'
            f'<g clip-path="url(#{uid})" stroke="#a9cbd6" stroke-width="1.2" opacity=".55" transform="translate(0,2.2)">{body}</g>')

def emblem(uid):
    """The slab, drawn back to front. Local units: about 560 wide, 520 tall, origin at the back corner."""
    left_top = [(0, 0)] + CRACK + [(0, 3)]
    right_top = [CRACK[-1], (3, 3), (3, 0)] + CRACK[:-1]
    out = [f'''<defs>
      <linearGradient id="{uid}top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cc1cc"/><stop offset=".55" stop-color="#6f97a6"/><stop offset="1" stop-color="#4c7383"/></linearGradient>
      <linearGradient id="{uid}crack" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a"/><stop offset=".35" stop-color="#f08a2a"/><stop offset="1" stop-color="#5a2208"/></linearGradient>
      <linearGradient id="{uid}sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".48" stop-color="#fff" stop-opacity=".18"/><stop offset=".56" stop-color="#fff" stop-opacity="0"/></linearGradient>
      <radialGradient id="{uid}glow"><stop offset="0" stop-color="#ffa448" stop-opacity=".55"/><stop offset=".45" stop-color="#ff8a30" stop-opacity=".22"/><stop offset="1" stop-color="#ff8a30" stop-opacity="0"/></radialGradient>
      <filter id="{uid}soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>
    </defs>''']
    # Light escaping from below the floor, seen through the gap.
    gx, gy = iso(1.55, 2.7, -1.1)
    out.append(f'<ellipse cx="{gx:.0f}" cy="{gy + 40:.0f}" rx="150" ry="170" fill="url(#{uid}glow)"/>')
    # Falling shards under the gap.
    for (x, y, z, r, s, o) in [(1.4, 2.85, -1.05, 18, 1, .95), (1.3, 2.95, -1.45, -24, .8, .85), (1.75, 2.75, -1.8, 40, .6, .7), (1.45, 2.55, -2.2, 10, .45, .5)]:
        cx, cy = iso(x, y, z)
        shard = [(0, -16), (14, 4), (-4, 16), (-15, 2)]
        out.append(f'<g transform="translate({cx:.0f},{cy:.0f}) rotate({r}) scale({s * 2.2})" opacity="{o}">'
                   f'{poly(shard, "#3b5d6b")}{poly([(0, -16), (14, 4), (2, 2)], "#8fb4c0")}'
                   f'<polyline points="0,-16 14,4" stroke="#ffb04a" stroke-width="1.6" fill="none"/></g>')
    # Left half: front side, crack faces, then its top.
    out.append(poly([iso(0, 3), iso(CRACK[-1][0], 3), iso(CRACK[-1][0], 3, -T), iso(0, 3, -T)], "#2a4653"))
    for a, b in zip(CRACK, CRACK[1:]):
        out.append(poly([iso(*a), iso(*b), iso(*b, -T), iso(*a, -T)], f"url(#{uid}crack)"))
    lt = [iso(*p) for p in left_top]
    out.append(poly(lt, f"url(#{uid}top)"))
    out.append(poly(lt, f"url(#{uid}sheen)"))
    out.append(seams(lt, iso, uid + "l"))
    # Glow along the broken edge.
    edge = pts(iso(*p) for p in CRACK)
    out.append(f'<polyline points="{edge}" fill="none" stroke="#ffa040" stroke-width="10" opacity=".8" filter="url(#{uid}soft)"/>')
    out.append(f'<polyline points="{edge}" fill="none" stroke="#ffe2a8" stroke-width="2.5"/>')
    # Right half: its two visible sides, then its top.
    out.append(poly([drop(CRACK[-1][0], 3), drop(3, 3), drop(3, 3, -T), drop(CRACK[-1][0], 3, -T)], "#2a4653"))
    out.append(poly([drop(3, 3), drop(3, 0), drop(3, 0, -T), drop(3, 3, -T)], "#1b3440"))
    rt = [drop(*p) for p in right_top]
    out.append(poly(rt, f"url(#{uid}top)"))
    out.append(poly(rt, f"url(#{uid}sheen)"))
    out.append(seams(rt, drop, uid + "r"))
    redge = pts(drop(*p) for p in CRACK)
    out.append(f'<polyline points="{redge}" fill="none" stroke="#ffb860" stroke-width="2" opacity=".85"/>')
    # Rim light on the outer top edges.
    out.append(f'<polyline points="{pts([iso(0, 3), iso(0, 0), iso(CRACK[0][0], 0)])}" fill="none" stroke="#d4ecf2" stroke-width="2" opacity=".7"/>')
    out.append(f'<polyline points="{pts([drop(CRACK[0][0], 0), drop(3, 0), drop(3, 3)])}" fill="none" stroke="#d4ecf2" stroke-width="2" opacity=".6"/>')
    return "".join(out)

# Emblem bounds in local units, measured from the drawing above.
EX0, EY0, EX1, EY1 = -260, -10, 300, 470

def placed(uid, cx, cy, height):
    s = height / (EY1 - EY0)
    return f'<g transform="translate({cx - s * (EX0 + EX1) / 2:.1f},{cy - s * (EY0 + EY1) / 2:.1f}) scale({s:.4f})">{emblem(uid)}</g>'

def title(x, y, size, anchor="middle", outline=False):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-family="DIN Condensed" font-weight="700" font-size="{size:.0f}" '
            f'letter-spacing="{size * .02:.1f}" text-anchor="{anchor}" fill="#f2f8fa" filter="url(#shadow)"'
            + (f' stroke="#0b1a21" stroke-width="{size * .05:.1f}" stroke-linejoin="round" paint-order="stroke"' if outline else "")
            + f'>{TITLE}</text>')

def backdrop(w, h, cx, cy):
    r = max(w, h) * .75
    grid = []
    step = min(w, h) * .16
    for k in range(-30, 31):  # faint isometric floor lines in both directions
        for sgn in (1, -1):
            x0 = cx + k * step
            grid.append(f'<line x1="{x0 - sgn * 4000 * C:.0f}" y1="{cy - 4000 * S:.0f}" x2="{x0 + sgn * 4000 * C:.0f}" y2="{cy + 4000 * S:.0f}"/>')
    return f'''<defs>
      <radialGradient id="bg" cx="{cx / w:.3f}" cy="{cy / h:.3f}" r="{r / max(w, h):.3f}" gradientTransform="translate({cx / w:.3f},{cy / h:.3f}) scale({max(w, h) / w:.3f},{max(w, h) / h:.3f}) translate({-cx / w:.3f},{-cy / h:.3f})">
        <stop offset="0" stop-color="#21495a"/><stop offset=".45" stop-color="#132a35"/><stop offset="1" stop-color="#070f14"/></radialGradient>
      <radialGradient id="fade" cx="{cx / w:.3f}" cy="{cy / h:.3f}" r=".6"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
      <mask id="gridmask"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
      <filter id="shadow" x="-10%" y="-30%" width="120%" height="160%"><feDropShadow dx="0" dy="{h * .004:.1f}" stdDeviation="{h * .006:.1f}" flood-color="#000" flood-opacity=".75"/></filter>
    </defs>
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <g mask="url(#gridmask)" stroke="#bfe3ee" stroke-opacity=".06" stroke-width="{max(1.5, h * .0015):.1f}">{"".join(grid)}</g>'''

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'

def stacked(w, h):
    # Emblem above the title; everything inside the middle band (store UI covers the top 20% and bottom 30%).
    title_size = min(w * .16, h * .13)
    emblem_h = h * .30
    cy = h * .36
    body = backdrop(w, h, w / 2, cy) + placed("e", w / 2, cy, emblem_h) + title(w / 2, h * .655, title_size)
    return svg(w, h, body)

def lockup(w, h, size_scale=1.0, transparent=False):
    # Emblem beside the title, the pair centred.
    title_size = h * .30 * size_scale
    emblem_h = h * .62 * size_scale
    text_w = title_size * .325 * len(TITLE)  # DIN Condensed averages ~0.325 em per character
    emblem_w = emblem_h * (EX1 - EX0) / (EY1 - EY0)
    gap = title_size * .25
    x0 = (w - (emblem_w + gap + text_w)) / 2
    body = "" if transparent else backdrop(w, h, w / 2, h / 2)
    if transparent:
        body = f'<defs><filter id="shadow"><feDropShadow dx="0" dy="0" stdDeviation="0" flood-opacity="0"/></filter></defs>'
    body += placed("e", x0 + emblem_w / 2, h / 2, emblem_h) + title(x0 + emblem_w + gap, h / 2 + title_size * .35, title_size, "start", transparent)
    return svg(w, h, body)

def icon(w, h):  # the launcher icon's two layers, flattened
    bg = os.path.abspath(os.path.join(LAUNCHER, "LauncherBackground.png"))
    fg = os.path.abspath(os.path.join(LAUNCHER, "LauncherForeground.png"))
    return svg(w, h, f'<image href="file://{bg}" width="{w}" height="{h}"/><image href="file://{fg}" width="{w}" height="{h}"/>')

# name, width, height, svg builder, keep transparency
ASSETS = [
    ("hero-cover-3000x900", 3000, 900, lambda: lockup(3000, 900), False),
    ("cover-landscape-2560x1440", 2560, 1440, lambda: stacked(2560, 1440), False),
    ("cover-square-1440x1440", 1440, 1440, lambda: stacked(1440, 1440), False),
    ("cover-portrait-1008x1440", 1008, 1440, lambda: stacked(1008, 1440), False),
    ("mini-landscape-1080x360", 1080, 360, lambda: lockup(1080, 360), False),
    ("logo-transparent-2600x900", 2600, 900, lambda: lockup(2600, 900, 1.25, True), True),
    ("icon-512x512", 512, 512, lambda: icon(512, 512), False),
]

FLATTEN = r'''
import CoreGraphics
import ImageIO
import Foundation
let a = CommandLine.arguments
let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: a[1]) as CFURL, nil)!
let img = CGImageSourceCreateImageAtIndex(src, 0, nil)!
let ctx = CGContext(data: nil, width: img.width, height: img.height, bitsPerComponent: 8, bytesPerRow: 0,
                    space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
ctx.draw(img, in: CGRect(x: 0, y: 0, width: img.width, height: img.height))
let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: a[2]) as CFURL, "public.png" as CFString, 1, nil)!
CGImageDestinationAddImage(dst, ctx.makeImage()!, nil)
precondition(CGImageDestinationFinalize(dst))
'''

def main():
    os.makedirs(SVG_DIR, exist_ok=True); os.makedirs(PNG_DIR, exist_ok=True)
    tmp = os.path.join(PNG_DIR, ".raw"); os.makedirs(tmp, exist_ok=True)
    flatten = os.path.join(tmp, "flatten.swift")
    open(flatten, "w").write(FLATTEN)
    for name, w, h, build, keep_alpha in ASSETS:
        path = os.path.join(SVG_DIR, name + ".svg")
        open(path, "w").write(build())
        raw = os.path.join(tmp, name + ".png")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", "--default-background-color=00000000",
                        f"--window-size={w},{h}", f"--screenshot={raw}", "file://" + path],
                       check=True, capture_output=True)
        out = os.path.join(PNG_DIR, name + ".png")
        if keep_alpha: shutil.copy(raw, out)
        else: subprocess.run(["xcrun", "swift", flatten, raw, out], check=True)
        print("wrote", os.path.relpath(out, HERE))
    for layer, name in (("LauncherBackground", "spatial-icon-background-512x512"), ("LauncherForeground", "spatial-icon-foreground-512x512")):
        shutil.copy(os.path.join(LAUNCHER, layer + ".png"), os.path.join(PNG_DIR, name + ".png"))
    shutil.rmtree(tmp)

if __name__ == "__main__":
    sys.exit(main())

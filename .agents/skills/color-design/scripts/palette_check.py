#!/usr/bin/env python3
"""Check a palette the way a color theorist would: value, chroma budget, contrast.

Usage
  palette_check.py "#1E1A16:bg" "#E8B04A:accent" "#F4EFE6:text" "#6B4A2B:secondary"
  palette_check.py --file palette.txt          # one "HEX:role" per line, # comments ok
  palette_check.py --ramp "#E8B04A" --steps 9  # even-lightness OKLCH ramp of one hue
  palette_check.py --gray "#E8B04A" "#6B4A2B"   # perceived lightness only (squint test)

Roles are free text. Roles containing "bg" or "background" are treated as backgrounds;
roles containing "text", "caption" or "type" are checked against every background.

What it reports
  - OKLCH (L 0-1, C ~0-0.37, h deg) for each color: L is perceived lightness, C is chroma
  - WCAG 2.x contrast ratio and APCA Lc for every text/background pair
  - value collisions: two colors whose perceived lightness is too close to separate
  - chroma budget: how many colors are "loud" (C > 0.12) and whether the accent is the loudest
  - number of value groups (painters aim for 3-5)

Python 3.9+, standard library only.
"""
import argparse
import math
import sys


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"not a hex color: {h!r}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02X}" for c in rgb)


def to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def from_linear(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def oklab(rgb):
    r, g, b = (to_linear(c) for c in rgb)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def oklab_to_linear_rgb(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


def oklch(rgb):
    L, a, b = oklab(rgb)
    C = math.hypot(a, b)
    h = math.degrees(math.atan2(b, a)) % 360
    return L, C, h


def oklch_to_rgb(L, C, h):
    """Convert to sRGB, reducing chroma until it fits the gamut (keeps hue and lightness)."""
    lo, hi = 0.0, C
    for _ in range(30):
        c = hi if lo == hi else (lo + hi) / 2
        lin = oklab_to_linear_rgb(L, c * math.cos(math.radians(h)), c * math.sin(math.radians(h)))
        if all(-1e-6 <= x <= 1 + 1e-6 for x in lin):
            lo = c
            if c == hi:
                break
        else:
            hi = c
    lin = oklab_to_linear_rgb(L, lo * math.cos(math.radians(h)), lo * math.sin(math.radians(h)))
    return tuple(from_linear(max(0, min(1, x))) for x in lin), lo


def luminance(rgb):
    r, g, b = (to_linear(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag(fg, bg):
    a, b = luminance(fg), luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def apca(txt, bg):
    """APCA-W3 0.0.98G-4g lightness contrast (Lc). Positive: dark text on light bg."""
    def y(rgb):
        r, g, b = rgb
        v = 0.2126729 * r ** 2.4 + 0.7151522 * g ** 2.4 + 0.0721750 * b ** 2.4
        return v + (0.022 - v) ** 1.414 if v < 0.022 else v
    yt, yb = y(txt), y(bg)
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        s = (yb ** 0.56 - yt ** 0.57) * 1.14
        return 0.0 if s < 0.1 else (s - 0.027) * 100
    s = (yb ** 0.65 - yt ** 0.62) * 1.14
    return 0.0 if s > -0.1 else (s + 0.027) * 100


def parse(items):
    out = []
    for it in items:
        it = it.strip()
        if not it or it.startswith("#") and ":" not in it and len(it) not in (4, 7):
            continue
        hexpart, _, role = it.partition(":")
        out.append((hexpart.strip(), role.strip() or f"c{len(out) + 1}"))
    return out


def wcag_verdict(r):
    if r >= 7:
        return "AAA"
    if r >= 4.5:
        return "AA"
    if r >= 3:
        return "large text only"
    return "FAIL"


def check(pal):
    rows = []
    for hx, role in pal:
        rgb = hex_to_rgb(hx)
        L, C, h = oklch(rgb)
        rows.append({"hex": "#" + hx.lstrip("#").upper(), "role": role, "rgb": rgb, "L": L, "C": C, "h": h})

    print("COLOR            ROLE              L     C      h")
    for r in rows:
        print(f"{r['hex']:<16} {r['role'][:16]:<16} {r['L']:.2f}  {r['C']:.3f}  {r['h']:5.0f}")

    is_bg = lambda r: any(k in r["role"].lower() for k in ("bg", "background", "ground", "base"))
    is_txt = lambda r: any(k in r["role"].lower() for k in ("text", "caption", "type", "title", "label"))
    bgs, txts = [r for r in rows if is_bg(r)], [r for r in rows if is_txt(r)]
    if bgs and txts:
        print("\nCONTRAST (text on background)")
        for t in txts:
            for b in bgs:
                ratio, lc = wcag(t["rgb"], b["rgb"]), apca(t["rgb"], b["rgb"])
                print(f"  {t['role']} on {b['role']}: WCAG {ratio:.2f}:1 ({wcag_verdict(ratio)}) · APCA Lc {lc:+.0f}"
                      + ("  <- body text wants |Lc| >= 60, captions >= 75" if abs(lc) < 60 else ""))

    print("\nVALUE (perceived lightness, squint test)")
    srt = sorted(rows, key=lambda r: r["L"])
    print("  dark -> light: " + "  ".join(f"{r['role']}({r['L']:.2f})" for r in srt))
    groups, last = 0, None
    for r in srt:
        if last is None or r["L"] - last > 0.12:
            groups += 1
        last = r["L"]
    print(f"  value groups: {groups}  (3-5 reads as designed; 1-2 is flat or graphic on purpose; 6+ is busy)")
    for a, b in zip(srt, srt[1:]):
        if b["L"] - a["L"] < 0.05:
            print(f"  ! {a['role']} and {b['role']} are nearly the same value ({a['L']:.2f} vs {b['L']:.2f}):"
                  " they will merge in grayscale, on a phone in sunlight, and for color-blind viewers")

    print("\nCHROMA BUDGET")
    loud = [r for r in rows if r["C"] > 0.12]
    print(f"  loud colors (C > 0.12): {len(loud)} of {len(rows)} -> " + (", ".join(r["role"] for r in loud) or "none"))
    if len(loud) > 2:
        print("  ! more than two loud colors: everything shouts, nothing leads. Drop chroma on all but the accent.")
    acc = [r for r in rows if "accent" in r["role"].lower()]
    if acc and loud:
        top = max(rows, key=lambda r: r["C"])
        if top not in acc:
            print(f"  ! the loudest color is '{top['role']}', not the accent. The eye will go there first.")
    if rows and all(r["C"] < 0.03 for r in rows):
        print("  all near-neutral: fine for a grayscale or editorial look; make sure it is a choice.")
    for r in rows:
        if 265 <= r["h"] <= 310 and r["C"] > 0.15:
            print(f"  note: {r['role']} sits in the high-chroma violet zone (h {r['h']:.0f}), the default 'AI gradient' hue."
                  " Keep it only if the story asked for it.")


def ramp(hx, steps):
    L0, C0, h = oklch(hex_to_rgb(hx))
    print(f"Ramp of {hx} (hue {h:.0f}, source L {L0:.2f} C {C0:.3f}), even perceived lightness:")
    for i in range(steps):
        L = 0.97 - i * (0.97 - 0.18) / (steps - 1)
        # chroma peaks in the mid tones and falls off at the ends, like real pigment ramps
        c = C0 * (1 - abs(L - 0.6) / 0.6) ** 0.6 if 0 < L < 1.2 else 0
        rgb, cfit = oklch_to_rgb(L, max(0.0, c), h)
        print(f"  {(i + 1) * 100:>4}  {rgb_to_hex(rgb)}  L {L:.2f}  C {cfit:.3f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colors", nargs="*", help='"HEX:role" items')
    ap.add_argument("--file", help="file with one HEX:role per line")
    ap.add_argument("--ramp", help="build an even-lightness ramp from this hex")
    ap.add_argument("--steps", type=int, default=9)
    ap.add_argument("--gray", action="store_true", help="print perceived lightness only")
    a = ap.parse_args()
    try:
        if a.ramp:
            ramp(a.ramp, max(3, a.steps))
            return
        items = list(a.colors)
        if a.file:
            with open(a.file, encoding="utf-8") as f:
                items += [ln for ln in f.read().splitlines() if ln.strip() and not ln.lstrip().startswith("//")]
        pal = parse(items)
        if not pal:
            ap.error('give colors like "#1E1A16:bg" "#F4EFE6:text", or --file, or --ramp')
        if a.gray:
            for hx, role in pal:
                L = oklch(hex_to_rgb(hx))[0]
                g = rgb_to_hex(oklch_to_rgb(L, 0, 0)[0])
                print(f"{role:<16} {hx}  L {L:.2f}  gray {g}")
            return
        check(pal)
    except ValueError as e:
        sys.exit(f"error: {e}. Use 6-digit hex like #E8B04A.")


if __name__ == "__main__":
    main()

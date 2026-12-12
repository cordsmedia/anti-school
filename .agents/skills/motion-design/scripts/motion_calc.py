#!/usr/bin/env python3
"""Turn motion intent into numbers any tool can use.

Usage
  motion_calc.py frames 350ms --fps 30            # ms -> frames (and back: "frames 11f")
  motion_calc.py bezier 0.2,0.9,0.1,1 --frames 12  # bake a cubic-bezier into per-frame progress
  motion_calc.py spring --stiffness 170 --damping 26 --mass 1 --fps 60
                                                   # overshoot %, settle time, frames, per-frame values
  motion_calc.py stagger 8 --total 600ms --fps 30  # per-item offsets for a group, front-loaded
  motion_calc.py shake --amp 18 --freq 14 --decay 0.25 --fps 30
                                                   # decaying camera-shake offsets (px) per frame

Why: many tools (code, Lottie, some editors, AI agents writing keyframes) take raw values
per frame. Baking the curve keeps the feel exact instead of "roughly eased".
Python 3.9+, standard library only.
"""
import argparse
import math
import random
import sys


def parse_time(s, fps):
    s = s.strip().lower()
    if s.endswith("ms"):
        return float(s[:-2]) / 1000
    if s.endswith("f"):
        return float(s[:-1]) / fps
    if s.endswith("s"):
        return float(s[:-1])
    return float(s) / 1000


def bezier_y_at_x(x, p1x, p1y, p2x, p2y):
    def bx(t):
        return 3 * (1 - t) ** 2 * t * p1x + 3 * (1 - t) * t ** 2 * p2x + t ** 3

    def by(t):
        return 3 * (1 - t) ** 2 * t * p1y + 3 * (1 - t) * t ** 2 * p2y + t ** 3

    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if bx(mid) < x:
            lo = mid
        else:
            hi = mid
    return by((lo + hi) / 2)


def cmd_frames(a):
    t = parse_time(a.value, a.fps)
    print(f"{a.value} = {t * 1000:.0f} ms = {t * a.fps:.2f} frames at {a.fps} fps "
          f"(round to {round(t * a.fps)}f). One frame = {1000 / a.fps:.1f} ms.")


def cmd_bezier(a):
    p = [float(v) for v in a.curve.split(",")]
    if len(p) != 4:
        sys.exit("error: give four numbers, e.g. 0.2,0.9,0.1,1")
    n = a.frames
    print(f"cubic-bezier({a.curve}) over {n} frames (progress 0-1, then % of the move):")
    for i in range(n + 1):
        y = bezier_y_at_x(i / n, *p)
        bar = "#" * int(max(0, min(1.2, y)) * 40)
        print(f"  f{i:<3} {y:6.3f}  {bar}")
    half = next(i for i in range(n + 1) if bezier_y_at_x(i / n, *p) >= 0.5)
    print(f"Half the distance is covered by frame {half} of {n}. "
          + ("Front-loaded: reads snappy and confident." if half <= n * 0.35 else
             "Back-loaded: reads like a wind-up or an exit." if half >= n * 0.65 else
             "Centered: the generic ease-in-out feel."))


def simulate_spring(k, c, m, fps, max_s=4.0):
    # damped harmonic oscillator from 0 to 1, semi-implicit Euler at 1 kHz, sampled at fps
    x, v, dt = 0.0, 0.0, 0.001
    samples, t, next_sample = [], 0.0, 0.0
    peak, settle = 0.0, None
    while t <= max_s:
        if t >= next_sample - 1e-9:
            samples.append(x)
            next_sample += 1 / fps
        a = (-k * (x - 1) - c * v) / m
        v += a * dt
        x += v * dt
        t += dt
        peak = max(peak, x)
        if abs(x - 1) > 0.005 or abs(v) > 0.01:
            settle = None
        elif settle is None:
            settle = t
    return samples, peak, settle


def cmd_spring(a):
    k, c, m = a.stiffness, a.damping, a.mass
    zeta = c / (2 * math.sqrt(k * m))
    samples, peak, settle = simulate_spring(k, c, m, a.fps)
    settle = settle or 4.0
    feel = ("bouncy, cartoon" if zeta < 0.4 else "lively, one visible overshoot" if zeta < 0.7
            else "confident, tiny overshoot" if zeta < 0.95 else "no overshoot, heavy and calm")
    print(f"spring k={k} c={c} m={m}: damping ratio {zeta:.2f} ({feel})")
    print(f"overshoot {max(0, peak - 1) * 100:.1f}% · settles (within 0.5%) at {settle * 1000:.0f} ms "
          f"= {settle * a.fps:.0f} frames at {a.fps} fps")
    n = min(len(samples), int(settle * a.fps) + 2)
    print("per-frame progress:")
    print("  " + " ".join(f"{s:.3f}" for s in samples[:n]))


def cmd_stagger(a):
    total = parse_time(a.total, a.fps)
    n = a.count
    # front-loaded: early items closer together reads as one gesture, not a metronome
    offs = [total * (1 - (1 - i / max(1, n - 1)) ** a.power) for i in range(n)] if n > 1 else [0.0]
    print(f"{n} items across {total * 1000:.0f} ms (power {a.power}; 1 = linear metronome, >1 = front-loaded):")
    for i, o in enumerate(offs):
        print(f"  item {i + 1:<3} +{o * 1000:5.0f} ms  (+{o * a.fps:.1f}f)")


def cmd_shake(a):
    rnd = random.Random(a.seed)
    frames = int(math.ceil(a.duration * a.fps))
    print(f"camera shake: start {a.amp}px, {a.freq} Hz, exponential decay half-life {a.decay}s, {frames} frames")
    phx, phy = rnd.random() * 6.28, rnd.random() * 6.28
    for f in range(frames + 1):
        t = f / a.fps
        env = 0.5 ** (t / a.decay)
        jx = math.sin(2 * math.pi * a.freq * t + phx) + 0.35 * (rnd.random() - 0.5)
        jy = math.cos(2 * math.pi * a.freq * 0.83 * t + phy) + 0.35 * (rnd.random() - 0.5)
        print(f"  f{f:<3} x {a.amp * env * jx:+7.2f}  y {a.amp * env * jy * 0.8:+7.2f}  rot {a.amp * env * jx * 0.04:+5.2f} deg")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("frames"); p.add_argument("value"); p.add_argument("--fps", type=float, default=30)
    p.set_defaults(fn=cmd_frames)

    p = sub.add_parser("bezier"); p.add_argument("curve"); p.add_argument("--frames", type=int, default=12)
    p.set_defaults(fn=cmd_bezier)

    p = sub.add_parser("spring")
    p.add_argument("--stiffness", type=float, default=170); p.add_argument("--damping", type=float, default=26)
    p.add_argument("--mass", type=float, default=1); p.add_argument("--fps", type=float, default=60)
    p.set_defaults(fn=cmd_spring)

    p = sub.add_parser("stagger"); p.add_argument("count", type=int)
    p.add_argument("--total", default="400ms"); p.add_argument("--fps", type=float, default=30)
    p.add_argument("--power", type=float, default=1.6)
    p.set_defaults(fn=cmd_stagger)

    p = sub.add_parser("shake")
    p.add_argument("--amp", type=float, default=16); p.add_argument("--freq", type=float, default=12)
    p.add_argument("--decay", type=float, default=0.2); p.add_argument("--duration", type=float, default=0.6)
    p.add_argument("--fps", type=float, default=30); p.add_argument("--seed", type=int, default=7)
    p.set_defaults(fn=cmd_shake)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()

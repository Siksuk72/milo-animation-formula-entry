#!/usr/bin/env python3
"""Milo Animation Formula entry.

Writes the scene-locked animation formula for "Milo the Orange Cat and
the Rain Lantern" to /output/entry.txt (gate: UTF-8 text, 1-1000 chars).
"""
import os

FORMULA = (
    "MILO FORMULA - 'Milo the Orange Cat and the Rain Lantern' "
    "(5 shots, 20s, 16:9, 24fps).\n\n"
    "LOCK (paste verbatim every shot): Milo, small orange tabby "
    "kitten, ginger fur, 5 dark-orange forehead stripes, white "
    "chest/paws, round amber eyes, pink nose, white tail tip, red "
    "collar with brass bell. Same ref image + seed 42 always.\n\n"
    "S1 Rainy alley: Milo under cardboard; rain streaks, puddle "
    "reflections.\n"
    "S2 He finds a paper lantern; warm glow spills on wet cobbles.\n"
    "S3 Lantern lights; moths circle; gold in his eyes.\n"
    "S4 He carries it home through puddles; bell jingles each step.\n"
    "S5 Window glow; lantern hung; rain softens; Milo sleeps beside "
    "it.\n\n"
    "SOUND (same every shot): rain loop -18dB; lantern hum 220Hz sine "
    "-30dB from S2; music-box lullaby 72bpm C major; bell +12dB per "
    "step; one meow S3; no dialogue.\n\n"
    "CHAIN: Runway Gen-4, seed 42, cfg 7.5, motion 5 -> Topaz 1080p "
    "-> DaVinci: teal shadows #1A2E3A, warm highlights #FFB347, "
    "sat +8, contrast +6. Check each shot vs lock sheet before the "
    "next."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {len(FORMULA)} chars to {out_path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the scene-locked Milo animation formula to /output/entry.txt.
The formula is a single fixed text: a verbatim LOCK BLOCK for character
and lantern design, a per-scene slot that may only change place and one
action, a concrete tool chain with settings, a sound lock, and a QC rule.
"""

from pathlib import Path

ENTRY = """MILO FORMULA - SCENE-LOCKED
LOCK BLOCK (verbatim in every prompt): 'Milo: orange tabby, amber eyes, cream chest, torn left-ear tip, red collar, brass bell, head=1/3 body, 4 white paws. Rain Lantern: squat brass, 2700K amber glow, beaded glass.' Painterly 2.5D, teal/orange, 24fps.
SCENE SLOT: [n: place; ONE action; locked wide, 8% push-in; diagonal rain]. S1 street: shakes off rain. S2 alley: lantern flickers on. S3 bridge: follows glow. S4 doorstep: glow steadies, sleeps.
WORKFLOW: 1) Turnaround (front/side/3/4), Midjourney v6, --cref <sheet> --cw 100, seed 4177. 2) Runway Gen-4 image-to-video, 4s, motion 5, static camera; cut on glow pulse. 3) Topaz upscale 1080p, grain 12%.
SOUND LOCK: 90s rain loop (-18 LUFS) under all; hum 120Hz from S2 on; solo piano (D minor, 72 BPM, one motif); no dialogue, bell foley only. Fairlight, -14 LUFS.
NEGATIVE: 'no morphing, extra limbs, new markings, colour shift'. QC: reject any ear/bell/paw/glow drift; regenerate, same seed - never edit LOCK BLOCK."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

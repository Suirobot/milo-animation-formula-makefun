#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the scene-locked Milo animation formula to /output/entry.txt.
The formula is a single fixed text: a verbatim LOCK BLOCK for character
and lantern design, a per-scene slot that may only change place and one
action, a concrete tool chain with settings, a sound lock, and a QC rule.
"""

from pathlib import Path

ENTRY = """MILO FORMULA - SCENE-LOCKED
LOCK BLOCK (paste verbatim in every prompt): 'Milo: small orange tabby, amber eyes, cream chest, torn left-ear tip, red collar, brass bell, head=1/3 body, 4 white paws. Rain Lantern: squat brass, 2700K amber glow, rain-beaded glass.' Painterly 2.5D, teal/orange, 24fps.
SCENE SLOT (add only): [n: place; ONE action; locked wide, 8% push-in; diagonal rain]. S1 wet street: shakes off rain. S2 alley: lantern flickers on. S3 bridge: follows glow. S4 doorstep: glow steadies, sleeps by it.
WORKFLOW: 1) Turnaround (front/side/3/4), Midjourney v6 --cref <turnaround> --cw 100, seed 4177. 2) Runway Gen-4 image-to-video, 4s, motion 5, static camera. 3) Topaz upscale 1080p, grain 12%.
SOUND LOCK: one 90s rain loop (-18 LUFS) throughout; hum 120Hz enters S2, constant after; solo piano, D minor, 72 BPM, one motif; no dialogue, bell foley only. Fairlight mix, -14 LUFS.
QC: reject shots where ear, bell, paws or glow drift; regenerate, same seed - never edit the LOCK BLOCK."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

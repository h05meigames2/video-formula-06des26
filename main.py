#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the repeatable formula to /output/entry.txt (gate: 1-1000 chars).
Example story: Milo the Orange Cat and the Rain Lantern.
"""

import os

FORMULA = """LOCK-3 AI ANIMATION FORMULA
CHAR: sheet verbatim each scene: "Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar 3D, soft warm light." Seed 4242; same Milo ref image each scene.
TEMPLATE: "[STYLE] [CHAR] [ACTION] [SETTING] [LIGHT] [CAMERA] --ar 9:16 --seed 4242 --fps 24".
TOOLS: Midjourney v6 (stills, seed 4242) > Pika 2.2 (img-to-video, motion 3/10, push-in) > ElevenLabs > CapCut 24fps.
SOUND: 1 ElevenLabs voice/char (Milo: warm young male, 0.6/0.8); rain -18dB loop; piano 60BPM C maj -24dB; same mix all scenes.
QUALITY: 1080x1920, 24fps, Pixar 3D, 3200K warm light, motion <=3/10, no in-scene cuts.
S1: Milo walks alone in drizzle, lantern unlit, grey-blue light, rain only.
S2: lantern glows warm gold, rain turns sparkles; piano in, Milo meows (same voice).
S3: Milo shares light with friends under one big umbrella; full piano + rain, warm gold.
CARRY: last frame = next scene's first frame; reuse seed/sheet/voice/style; re-check all three first."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")

if __name__ == "__main__":
    main()

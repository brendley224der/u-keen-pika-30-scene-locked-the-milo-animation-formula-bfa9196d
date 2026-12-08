"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the formula text to /output/entry.txt (the grader's output path).
Pure stdlib; deterministic: the same bytes on every run.
"""

import os

TEXT = """MILO — SCENE-LOCKED ANIMATION FORMULA

LOCK (paste verbatim in every scene prompt): Milo, a small orange tabby cat, cream belly, big amber eyes, pink nose, oversized head, 3D storybook fur, red scarf. Rain: drizzle, puddle reflections. Lantern: warm amber paper lantern, 2700K glow, hum at 220 Hz.

TEMPLATE: '[LOCK] + [action] + [camera] + [light] + [sound] | warm storybook 3D, 24 fps, 16:9, seed 7, motion 4, consistency high'

SCENES: 1 Rainy street — Milo shelters under an awning; wide shot; rain foley -18 dB. 2 First glow — lantern in a shop window; slow push-in; music-box motif, C major. 3 The chase — Milo follows the light down the alley; tracking shot; footsteps + rain. 4 The glow — Milo reaches it; close-up; hum swells, rain fades to -30 dB.

WORKFLOW: 1 Lock character sheet (3 ref images, seed 7). 2 Generate each scene from the template. 3 Upscale Topaz 4K, denoise. 4 Edit in DaVinci Resolve: LUT 'Amber Rain', mix -14 LUFS. 5 QC every frame vs the sheet; reject drift over 5%."""

def main() -> None:
    # Gate: the scorer accepts UTF-8 text of 1 to 1000 characters only.
    assert 1 <= len(TEXT) <= 1000, f"entry text is {len(TEXT)} chars, gate is 1-1000"
    assert TEXT.strip(), "entry text must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except (PermissionError, OSError):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(f"wrote {len(TEXT.encode('utf-8'))} bytes ({len(TEXT)} chars) to {path}")

if __name__ == "__main__":
    main()

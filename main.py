import os

ENTRY = """WORKFLOW: 1) sheet 2) stills 3) clips 4) audio 5) edit. No animation before sheet passes QA.
TOOLS: Flux Pro, Kling 2.0, ElevenLabs, Epidemic Sound, Premiere.
CHAR LOCK: 'compact ginger tabby, round emerald eyes, cobalt knitted scarf, white-tipped tail' every prompt. Seed 90210. Sheet reference 0.75. Style: 'Pixar-style 3D, soft warm light'.
TEMPLATE: [SHOT] descriptor [ACTION] [LIGHT] [CAM]. NEGATIVE: limbs, text, watermark, morphing, style drift.
SETTINGS: 1080x1920, 24fps, 5s clips, CFG 7, steps 35, denoise 0.3, motion 4, static unless [CAM].
SOUND: saved voice 'MiloWarm', unchanged; rain loop -20 LUFS; piano lonely/wonder/together, ducked under meow.
SCENES: S1 wide, Milo alone in rain, lantern dark, push-in. S2 close, lantern lights gold, rain to sparkles, static. S3 medium, Milo shares light with friends under one umbrella, pan right.
QA per clip: scarf cobalt? eyes emerald? tail white? lantern right? Any 'no' = regenerate same seed (max 3), then change [CAM] only."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

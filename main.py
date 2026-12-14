import os

ENTRY = (
    "NOA-LOCK: 1) Bible: Noa, 9, 3.5 heads tall, round face, copper bob, "
    "left white streak, freckle triangle right cheek, teal hooded raincoat, "
    "mustard scarf, red boots, brass key; sheet=front/side/back/3-4, "
    "6 expressions, hex palette, freeze as REF. 2) Shot='[REF Noa, same "
    "face/hair/outfit]+[action]+[camera lens/move]+[light]+[flat 2D "
    "storybook, thick ink]+negative:new face,extra fingers,outfit/colour "
    "change,text,morph'; seed 4217, ref-weight .85, LoRA/adapter if offered, "
    "wardrobe/props/background plate locked/scene. 3) Chain: last frame=next "
    "first frame, 6-frame crossfade, never change 2 anchors at once. "
    "4) Voice: one clone, bright alto, 145wpm, -16 LUFS; dialogue first, "
    "\u226412 words/shot, lip-sync visemes, room tone, SFX on visible action, "
    "music ducked -12dB under speech. 5) Finish 1080x1920/24fps: denoise, "
    "deflicker, inpaint hands/eyes, 2x upscale, interpolate pans only, "
    "H.264 16Mbps. 6) Gate: score 8 anchors/shot; <7 regenerate seed+1; "
    "voice drift/flicker=redo; log seed/refs/prompt/shot."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

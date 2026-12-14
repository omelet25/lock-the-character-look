"""Write the locked-character AI video formula to the output directory."""

import os

LINES = [
    "Lock character/voice/finish: reusable short-animation formula",
    "1 REF:front/side/back,face close-up,neutral/smile/surprise/anger,poses,all shots",
    "2 ANCHOR verbatim:'Miri Sol,round face,amber eyes,mole under left eye,indigo bob#2B3A8F,teal jacket#0F766E,rust trousers,compass,5.5 heads'",
    "3 SHOT Character=[ANCHOR] Action=[verb+emotion] Camera=[size+move] Lighting=[source+side] Style=[flat2D] Negative=[new face,outfit change,extra fingers]",
    "4 LOCK seed=4107+shot#,ref.75,LoRA.65 if any else ref.85; wardrobe/props/bg fixed if unlisted; start=prior last frame; REF mismatch=regen(max4)",
    "5 SOUND warm alto,145wpm,same ID; dialogue first,<=12 words/5s,250ms pauses; lip-sync<=80ms(skip face<10%); ambience/place,music duck-14dB,SFX on action frame; -16LUFS",
    "6 FINISH gen960x540/12fps,4-6s,motion.5; artifact/drift:lower motion,raise ref,swap frames; deflicker; upscale2x1080p,interpolate to24fps; export H.264/16Mbps",
    "7 FIX drift:raise ref,re-paste ANCHOR; lips:shift audio40ms; flicker:lower motion",
]


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(LINES) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

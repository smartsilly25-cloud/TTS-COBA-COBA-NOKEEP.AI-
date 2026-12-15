import os, glob, sys
from TTS.api import Tts

SPEAKER = "suara_acuan.wav"

tts = Tts("tts_models/multilingual/multi-dataset/xtts_v2")

files = sorted(glob.glob("bab*.txt"))
if not files:
    print("Tidak ada file bab*.txt di repo.")
    sys.exit(1)

for f in files:
    out = f.replace(".txt", ".wav")
    if os.path.exists(out):
        print("Lewati", out, "(sudah ada)")
        continue
    with open(f, encoding="utf-8") as fh:
        teks = fh.read()
    print("Membuat", out, "...")
    kwargs = dict(text=teks, language="id")
    if os.path.exists(SPEAKER):
        kwargs["speaker_wav"] = SPEAKER
    else:
        kwargs["speaker"] = "Claribel Dervla"
    tts.tts_to_file(**kwargs, file_path=out)
    print("Selesai:", out)

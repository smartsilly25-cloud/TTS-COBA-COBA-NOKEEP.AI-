import glob, os
from TTS.api import TTS

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cpu")
SPEAKER = "suara_acuan.wav"

files = sorted(glob.glob("bab*.txt"))
if not files:
    print("Tidak ada bab*.txt di folder ini. Isi folder:", os.listdir("."))
    raise SystemExit(1)

for file in files:
    nama = file.replace(".txt", "")
    wav = nama + ".wav"
    if os.path.exists(wav):
        print(f"Lewati {nama} (sudah ada)")
        continue
    teks = open(file, encoding="utf-8").read().strip()
    print(f"Membuat {wav}...")
    kwargs = dict(text=teks, language="id", file_path=wav)
    if os.path.exists(SPEAKER):
        kwargs["speaker_wav"] = SPEAKER
    tts.tts_to_file(**kwargs)
    print(f"Selesai: {wav}")

print("Semua bab selesai.")

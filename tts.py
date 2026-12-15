import os
import glob
import sys
import asyncio

import edge_tts

# Suara Indonesia: "id-ID-ArdiNeural" (pria) atau "id-ID-GadisNeural" (wanita)
VOICE = "id-ID-ArdiNeural"
RATE = "+0%"      # kecepatan, contoh "-10%" lebih lambat, "+10%" lebih cepat
MAX_RETRY = 3


async def buat(teks: str, out: str) -> None:
    komunikasi = edge_tts.Communicate(teks, VOICE, rate=RATE)
    await komunikasi.save(out)


def proses(teks: str, out: str) -> bool:
    for percobaan in range(1, MAX_RETRY + 1):
        try:
            asyncio.run(buat(teks, out))
            if os.path.exists(out) and os.path.getsize(out) > 0:
                return True
            print(f"  File kosong pada percobaan {percobaan}")
        except Exception as e:
            print(f"  Gagal percobaan {percobaan}/{MAX_RETRY}: {e}")
        if os.path.exists(out):
            os.remove(out)
    return False


def main() -> None:
    files = sorted(glob.glob("bab*.txt"))
    if not files:
        print("Tidak ada file bab*.txt di repo.")
        sys.exit(1)

    gagal = []
    for f in files:
        out = f.replace(".txt", ".mp3")
        if os.path.exists(out):
            print("Lewati", out, "(sudah ada)")
            continue

        with open(f, encoding="utf-8") as fh:
            teks = fh.read().strip()
        if not teks:
            print("Lewati", f, "(file kosong)")
            continue

        print("Membuat", out, "...")
        if proses(teks, out):
            print("Selesai:", out)
        else:
            print("GAGAL:", out)
            gagal.append(f)

    if gagal:
        print("File yang gagal:", ", ".join(gagal))
        sys.exit(1)


if __name__ == "__main__":
    main()

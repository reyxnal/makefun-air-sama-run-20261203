"""Program entri untuk bounty make.fun 'Apakah semua air sama?'.

Menulis satu baris jawaban ke /output/entry.txt.
Gerbang tersegel mensyaratkan teks UTF-8 sepanjang 1 sampai 140 karakter.
"""

import os
import sys

JAWABAN = "Tidak: semua air H2O,"
# Yang membedakan bukan rumusnya, melainkan bawaannya.
ALASAN = "tapi yang menghidupi dan yang cuma membasahi beda bawaannya."
ENTRI = f"{JAWABAN} {ALASAN}"
BATAS = 140


def periksa(teks: str) -> str | None:
    if not 1 <= len(teks) <= BATAS:
        return f"panjang entri {len(teks)} di luar 1..{BATAS}"
    if "\n" in teks or not teks.strip():
        return "entri harus satu baris tidak kosong"
    return None


def main() -> int:
    masalah = periksa(ENTRI)
    if masalah is not None:
        print(masalah, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRI + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

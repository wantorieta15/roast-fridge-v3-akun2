#!/usr/bin/env python3
"""Roast the Smart Fridge v4 -- reviser rewrite Akun 2 (@wantorieta15).

Satu baris roast ditulis ke ``entry.txt`` di direktori yang ditunjuk
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Leluconnya (premis BARU v4, beda dari v3 dan dari Akun 1): kulkas
pintar mengadu ke dokter soal kue jam 2 pagi pemiliknya, lalu
menyarankan selada yang dibeli bulan Januari -- kulkasnya ingat diet
gagal pemiliknya lebih baik daripada pemiliknya sendiri.

Formula pemenang yang disalin (Laugh #1 777.695, Zero #1 779.634):
suara orang pertama + satu adegan konkret (kue jam 2 pagi) + detail
spesifik ber-tanggal ("salad I bought in January", seperti "pantry,
lights off" dan daftar nama Dan/Dave/"big guy"/"champ") + punchline
di akhir kalimat. Satu adegan, satu punchline, 98 karakter -- v3
(138 karakter) gagal karena menumpuk dua gagasan (es krim dikunci +
step count dipajang) dengan simile "like a bouncer" yang abstrak dan
tanpa pengakuan memalukan dari penutur; pemenang justru menuturnya
mengakui aibnya sendiri.

Hanya stdlib Python. File ditulis langsung lewat ``open()`` lalu
``os.chmod(path, 0o644)`` -- tanpa file sementara dan tanpa rename,
supaya grader bisa membaca entry.txt.
"""

import os

MAX_CHARS = 140
MIN_CHARS = 1

# Potongan kalimat, disambung tanpa spasi tambahan oleh build_entry().
_SEGMENTS = (
    "My smart fridge emailed my doctor about my 2am cake, then ",
    "suggested the salad I bought in January.",
)


def build_entry():
    """Rakit satu baris roast dari segmen-segmen di atas."""
    return "".join(_SEGMENTS)


def validate_entry(text):
    """Validasi ketat sebelum tulis: UTF-8, satu baris, 1-140 karakter."""
    if not isinstance(text, str):
        raise TypeError("entry harus berupa str, bukan %s" % type(text).__name__)
    # Harus bisa di-encode sebagai UTF-8 (dan kembali utuh).
    raw = text.encode("utf-8")
    if raw.decode("utf-8") != text:
        raise ValueError("entry bukan UTF-8 yang valid")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry %d karakter, di luar rentang %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry tidak boleh kosong")
    if "\n" in text or "\r" in text:
        raise ValueError("entry harus satu baris, tanpa newline")
    if text != text.strip():
        raise ValueError("entry tidak boleh diawali/diakhiri spasi")
    if "  " in text:
        raise ValueError("entry tidak boleh mengandung spasi ganda")
    if not text.endswith("."):
        raise ValueError("entry harus diakhiri titik")
    return text


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    # Verifikasi balik: isi file harus byte-identik dengan teks tervalidasi.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry.txt tertulis tidak sama dengan entry tervalidasi")
    return path


def main():
    entry = validate_entry(build_entry())
    write_entry(entry, resolve_output_dir())


if __name__ == "__main__":
    main()

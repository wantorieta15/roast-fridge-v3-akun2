#!/usr/bin/env python3
"""Roast the Smart Fridge v3 -- revisi Akun 2 (@wantorieta15).

Satu baris roast ditulis ke ``entry.txt`` di direktori yang ditunjuk
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Leluconnya: kulkas pintar berlaku seperti penjaga pintu klub malam
terhadap pemiliknya sendiri -- es krim dikunci jam 9 malam, lalu jumlah
langkah pemilik dipajang di pintu seolah pemilik tidak ada di daftar
tamu. Sudut baru v3, beda dari v2.

Hanya stdlib Python. File ditulis langsung lewat ``open()`` lalu
``os.chmod(path, 0o644)`` -- tanpa file sementara dan tanpa rename,
supaya grader bisa membaca entry.txt.
"""

import os

MAX_CHARS = 160
MIN_CHARS = 1

# Potongan kalimat, disambung tanpa spasi tambahan oleh build_entry().
_SEGMENTS = (
    "My smart fridge locked the ice cream at 9pm and flashed my step ",
    "count on the door like a bouncer who already decided I am not on ",
    "the list.",
)


def build_entry():
    """Rakit satu baris roast dari segmen-segmen di atas."""
    return "".join(_SEGMENTS)


def validate_entry(text):
    """Validasi ketat sebelum tulis: UTF-8, satu baris, 1-160 karakter."""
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

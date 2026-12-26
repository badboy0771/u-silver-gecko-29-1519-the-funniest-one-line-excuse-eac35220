"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

Program entri program/v1: menulis SATU baris alasan ke
/output/entry.txt, persis seperti yang diminta harness make.fun.

Alasannya memakai sudut teknologi yang spesifik dan khas, bukan
klise kantor yang sudah aus (bukan "saya cuma merem sebentar",
bukan "saya sedang brainstorming", bukan "mata saya istirahat",
bukan menyalahkan kopi, kursi, atau presentasi yang membosankan).
Sudut di sini: orang yang ketahuan ketiduran mengaku bukan tidur,
melainkan "buffering" -- seolah otaknya video yang macet di tengah
meeting. Lalu bunyi dengkurnya, bukti paling memalukan bahwa ia
benar-benar tidur, dibela sebagai soundtrack dari loading spinner
yang akhirnya bersuara. Tiga lapis dalam satu tarikan napas:
(1) penyangkalan yang absurd tapi terdengar seperti bahasa orang
kantor zaman sekarang, yang hidup di antara video call dan wifi
lemot; (2) dengkuran diubah dari bukti kesalahan menjadi efek
suara fitur, jadi semakin keras buktinya semakin kuat alasannya;
(3) kata "finally" memberi kesan spinner itu sudah lama berputar
tanpa suara dan meeting ini yang membuatnya bunyi. Kalimatnya
diucapkan persis saat terbangun -- "Sorry, I wasn't asleep" --
jadi terdengar seperti celetukan orang asli yang tertangkap basah,
bukan deskripsi tentang alasan. Panjangnya 110 karakter, jauh di
bawah batas 160, sehingga punchline tidak perlu setup panjang.

Gate kompetisi: /output/entry.txt harus teks UTF-8 sepanjang
1-160 karakter, bukan whitespace saja, satu baris. Program ini
memvalidasi gate itu sendiri sebelum menulis, supaya teks yang
berubah dan melanggar gate gagal cepat di lokal, bukan di grader.
Jalur output bisa ditimpa lewat env ENTRY_OUTPUT untuk uji lokal;
default-nya /output/entry.txt sesuai harness program/v1. File
ditulis langsung ke tujuan lalu di-chmod 0644 (bukan tempfile
0600) supaya grader yang berjalan sebagai user lain bisa membaca.
"""

import os
import sys

ENTRY = (
    "Sorry, I wasn't asleep \u2014 I was buffering; that snore was "
    "just my loading spinner finally getting a soundtrack."
)

MIN_LEN = 1
MAX_LEN = 160
def validate(text):
    """Pastikan teks lolos gate: UTF-8, 1-160 karakter, satu baris.

    Mengembalikan teks apa adanya bila valid; melempar TypeError
    atau ValueError dengan pesan jelas bila tidak. Pemeriksaan ini
    meniru gate scorer tersegel, jadi lolos di sini berarti lolos
    di grader -- tidak ada kejutan di sisi server.
    """
    if not isinstance(text, str):
        raise TypeError("entry harus str, bukan %s" % type(text).__name__)
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "panjang entry %d di luar gate %d-%d karakter"
            % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("entry hanya whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry harus satu baris, tanpa newline")
    text.encode("utf-8")  # pastikan bisa di-encode sebagai UTF-8
    return text


def describe(text):
    """Ringkasan satu baris untuk log: panjang + kata kunci lelucon."""
    keywords = [
        word
        for word in ("buffering", "snore", "loading spinner", "soundtrack")
        if word in text
    ]
    return "%d chars, keywords: %s" % (len(text), ", ".join(keywords))


def write_entry(text, out_path):
    """Tulis teks langsung ke out_path dan buat terbaca semua user.

    Menulis langsung ke file tujuan (bukan tempfile.mkstemp yang
    ber-mode 0600) lalu os.chmod 0644 sebelum selesai: grader
    berjalan sebagai user 65534, jadi file harus world-readable
    atau entri gagal dibaca sama sekali.
    """
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(out_path, 0o644)
    return out_path


def main(argv=None):
    """Titik masuk: validasi, lalu tulis (atau cek saja bila --check)."""
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    if "--check" in argv:
        # Mode cek saja: validasi + tampilkan, tanpa menulis file.
        print("entry OK: %s" % describe(text))
        print(text)
        return 0
    write_entry(text, out_path)
    print("wrote %s (%s)" % (out_path, describe(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

def max_match(kalimat: str, kamus: set[str]) -> list[str]:
    """Memisahkan kalimat tanpa spasi menggunakan algoritma MaxMatch.

c
    Memilih kata terpanjang dari kamus yang cocok di awal kalimat,
    lalu mengulangi proses untuk sisa kalimat hingga habis.
    Jika tidak ada kata yang cocok, ambil 1 karakter agar proses tetap lanjut.
    """
    sisa = kalimat.replace(" ", "").lower()
    kamus_lower = {kata.lower() for kata in kamus}
    hasil: list[str] = []

    while sisa:
        kata_cocok = None
        for panjang in range(len(sisa), 0, -1):
            kandidat = sisa[:panjang]
            if kandidat in kamus_lower:
                kata_cocok = kandidat
                break

        if kata_cocok is None:
            # Fallback jika karakter awal tidak ditemukan di kamus
            hasil.append(sisa[0])
            sisa = sisa[1:]
        else:
            hasil.append(kata_cocok)
            sisa = sisa[len(kata_cocok):]

    return hasil

if __name__ == "__main__":
    kamus_indonesia = {
        "aku", "kamu", "dia", "kami", "kita", "mereka", "anak", "orang", "guru", "murid", "ibu", "ayah", "makan", "minum", "tidur", "belajar", "membaca", "menulis", "sekolah", "rumah", "kantor", "pasar", "taman", "bola", "buku", "meja", "kursi", "mobil", "motor", "pagi", "siang", "sore", "malam", "pergi", "datang", "pulang"
    }

    daftar_uji = [
        "kalimatbahasaindonesiatanpaspasisulitdipisahbataskatanya",
        "sayamakannasigorengdirumah",
        "belajarpermainanbolakaki",
    ]

    for teks in daftar_uji:
        hasil_pisah = max_match(teks, kamus_indonesia)
        print(f"Input  : {teks}")
        print(f"Output : {' '.join(hasil_pisah)}")
        print()
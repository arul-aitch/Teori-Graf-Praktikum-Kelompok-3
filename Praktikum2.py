"""Knight's Tour 8x8 menggunakan Warnsdorff's Rule."""

import random

UKURAN = 8
JUMLAH_KOTAK = UKURAN * UKURAN
MAKS_PERCOBAAN = 10_000

GERAK_KUDA = (
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1),
)


def di_dalam_papan(baris, kolom):
    return 0 <= baris < UKURAN and 0 <= kolom < UKURAN


def langkah_kuda(posisi_a, posisi_b):
    """Memeriksa apakah dua posisi terhubung oleh satu gerakan kuda."""
    beda_baris = abs(posisi_a[0] - posisi_b[0])
    beda_kolom = abs(posisi_a[1] - posisi_b[1])
    return (beda_baris, beda_kolom) in ((2, 1), (1, 2))


def jumlah_langkah_lanjutan(baris, kolom, dikunjungi):
    jumlah = 0
    for gerak_baris, gerak_kolom in GERAK_KUDA:
        b = baris + gerak_baris
        k = kolom + gerak_kolom
        if di_dalam_papan(b, k) and not dikunjungi[b][k]:
            jumlah += 1
    return jumlah


def cari_tour(posisi_awal, mode_tertutup):
    """Mencari rute 64 kotak dengan Warnsdorff dan pengacakan saat seri."""
    awal_baris, awal_kolom = posisi_awal

    for percobaan in range(MAKS_PERCOBAAN):
        dikunjungi = [[False] * UKURAN for _ in range(UKURAN)]
        rng = random.Random(
            (awal_baris + 1) * 1_000_003
            + (awal_kolom + 1) * 10_007
            + percobaan
        )

        posisi = posisi_awal
        rute = [posisi]
        dikunjungi[posisi[0]][posisi[1]] = True
        berhasil = True

        for _ in range(1, JUMLAH_KOTAK):
            kandidat = []

            for gerak_baris, gerak_kolom in GERAK_KUDA:
                b = posisi[0] + gerak_baris
                k = posisi[1] + gerak_kolom

                if di_dalam_papan(b, k) and not dikunjungi[b][k]:
                    derajat = jumlah_langkah_lanjutan(b, k, dikunjungi)
                    kandidat.append(((b, k), derajat))

            if not kandidat:
                berhasil = False
                break

            derajat_minimum = min(derajat for _, derajat in kandidat)
            pilihan_terbaik = [
                kotak for kotak, derajat in kandidat if derajat == derajat_minimum
            ]
            posisi = rng.choice(pilihan_terbaik)
            dikunjungi[posisi[0]][posisi[1]] = True
            rute.append(posisi)

        if berhasil and len(rute) == JUMLAH_KOTAK:
            kembali_ke_awal = langkah_kuda(rute[-1], posisi_awal)
            if mode_tertutup == kembali_ke_awal:
                return rute

    return None


def baca_posisi(teks):
    teks = teks.strip().upper()
    if len(teks) != 2 or teks[0] not in "ABCDEFGH" or teks[1] not in "12345678":
        return None

    kolom = ord(teks[0]) - ord("A")
    baris = 8 - int(teks[1])
    return baris, kolom


def format_posisi(posisi):
    baris, kolom = posisi
    return f"{chr(ord('A') + kolom)}{8 - baris}"


def tampilkan_papan(rute):
    papan = [[0] * UKURAN for _ in range(UKURAN)]
    for nomor, (baris, kolom) in enumerate(rute, start=1):
        papan[baris][kolom] = nomor

    print("\nUrutan kunjungan pada papan (01-64):\n")
    print("     A   B   C   D   E   F   G   H")
    print("   +---+---+---+---+---+---+---+---+")
    for baris in range(UKURAN):
        isi = "".join(f"{nilai:2d} |" for nilai in papan[baris])
        print(f" {8 - baris} |{isi}")
        print("   +---+---+---+---+---+---+---+---+")


def tampilkan_rute(rute):
    print("\nUrutan rute:")
    for i in range(0, len(rute), 8):
        potongan = rute[i:i + 8]
        print(" -> ".join(format_posisi(posisi) for posisi in potongan), end="")
        if i + 8 < len(rute):
            print(" ->")
        else:
            print()


def main():
    print("=== KNIGHT'S TOUR 8x8 ===")
    posisi_input = input("Masukkan posisi awal kuda (A1-H8), contoh D4: ")
    posisi_awal = baca_posisi(posisi_input)

    if posisi_awal is None:
        print("Format posisi tidak valid. Gunakan koordinat A1 sampai H8.")
        return

    print("\nPilih jenis tour:")
    print("1. Open Tour   (perjalanan tidak kembali ke kotak awal)")
    print("2. Closed Tour (kotak terakhir dapat menyerang kotak awal)")

    try:
        mode = int(input("Pilihan: "))
    except ValueError:
        print("Pilihan tidak valid. Masukkan 1 atau 2.")
        return

    if mode not in (1, 2):
        print("Pilihan tidak valid. Masukkan 1 atau 2.")
        return

    print("\nMencari rute...")
    rute = cari_tour(posisi_awal, mode_tertutup=(mode == 2))

    if rute is None:
        print(f"Rute belum ditemukan setelah {MAKS_PERCOBAAN} percobaan.")
        return

    print("Rute ditemukan! Semua 64 kotak berhasil dikunjungi tepat satu kali.")
    if mode == 2:
        print("Validasi Closed Tour: kotak terakhir dapat bergerak ke kotak awal.")
    else:
        print("Validasi Open Tour: kotak terakhir tidak menyerang kotak awal.")

    tampilkan_papan(rute)
    tampilkan_rute(rute)


if __name__ == "__main__":
    main()

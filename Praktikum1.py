"""Largest Monotonically Increasing Subsequence (strictly increasing)."""


def cari_lis(angka):
    """Mengembalikan satu LIS terpanjang dan indeks elemen pada input (0-based)."""
    n = len(angka)
    panjang = [1] * n
    sebelumnya = [-1] * n

    panjang_maks = 1
    akhir = 0

    for i in range(n):
        for j in range(i):
            if angka[j] < angka[i] and panjang[j] + 1 > panjang[i]:
                panjang[i] = panjang[j] + 1
                sebelumnya[i] = j

        if panjang[i] > panjang_maks:
            panjang_maks = panjang[i]
            akhir = i

    indeks_hasil = []
    while akhir != -1:
        indeks_hasil.append(akhir)
        akhir = sebelumnya[akhir]

    indeks_hasil.reverse()
    hasil = [angka[i] for i in indeks_hasil]
    return hasil, indeks_hasil


def baca_bilangan(jumlah):
    """Membaca tepat sejumlah bilangan; input boleh dibagi ke beberapa baris."""
    angka = []
    while len(angka) < jumlah:
        sisa = jumlah - len(angka)
        teks = input(f"Masukkan {sisa} bilangan lagi: ")
        bagian = teks.split()

        try:
            nilai = [int(item) for item in bagian]
        except ValueError:
            print("Input harus berupa bilangan bulat. Ulangi baris tersebut.")
            continue

        if len(angka) + len(nilai) > jumlah:
            print(f"Terlalu banyak bilangan. Maksimal {jumlah} bilangan.")
            continue

        angka.extend(nilai)

    return angka


def main():
    print("=== LARGEST MONOTONICALLY INCREASING SUBSEQUENCE ===")

    try:
        n = int(input("Masukkan jumlah elemen (1-1000): "))
    except ValueError:
        print("Input jumlah elemen harus berupa bilangan bulat.")
        return

    if not 1 <= n <= 1000:
        print("Jumlah elemen harus berada pada rentang 1 sampai 1000.")
        return

    angka = baca_bilangan(n)
    hasil, indeks = cari_lis(angka)

    print("\nHasil pencarian:")
    print(f"Panjang subsekuens: {len(hasil)}")
    print("Subsekuens terpanjang:", " -> ".join(map(str, hasil)))
    print("Indeks pada input (mulai dari 1):", " -> ".join(str(i + 1) for i in indeks))


if __name__ == "__main__":
    main()

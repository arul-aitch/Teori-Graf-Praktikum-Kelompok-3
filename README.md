# Praktikum Teori Graph

Dua program Python untuk menyelesaikan tugas praktikum pada materi **Tree** dan **Graph Traversals**.

## Isi folder

- `Praktikum1.py` — Largest Monotonically Increasing Subsequence.
- `Praktikum2.py` — Knight's Tour pada papan catur 8×8 (versi CLI).
- `knights_tour/` — Program GUI Knight's Tour 8×8 (Praktikum 2 versi GUI).

## Persiapan

Pastikan Python 3 sudah terpasang. Kedua program hanya menggunakan pustaka bawaan Python sehingga tidak memerlukan instalasi library tambahan.

## 1. Praktikum 1 — Largest Monotonically Increasing Subsequence

### Alur penggunaan

1. Buka terminal pada folder project.
2. Jalankan `python Praktikum1.py`.
3. Masukkan jumlah elemen (1–1000).
4. Masukkan bilangan bulat sesuai jumlah elemen. Bilangan dapat dipisahkan dengan spasi atau dimasukkan dalam beberapa baris.
5. Program mencari dan menampilkan subsekuens menaik terpanjang.

### Input

- Jumlah elemen.
- Deretan bilangan bulat.

### Output

- Panjang subsekuens.
- Susunan angka pada subsekuens terpanjang.
- Indeks asal setiap angka pada input (indeks dimulai dari 1).

Subsekuens yang dicari bersifat _strictly increasing_: setiap angka berikutnya harus lebih besar dari angka sebelumnya. Angka yang dipilih tidak harus bersebelahan dalam deretan input.

### Contoh pengujian

Input:

```text
9
4 1 13 7 0 2 8 11 3
```

Hasil utama:

```text
Panjang subsekuens: 4
Subsekuens terpanjang: 4 -> 7 -> 8 -> 11
Indeks pada input (mulai dari 1): 1 -> 4 -> 7 -> 8
```

### Gambaran algoritma

Program menggunakan **Dynamic Programming**. Array `panjang` menyimpan panjang subsekuens terbaik yang berakhir pada setiap posisi, sedangkan array `sebelumnya` menyimpan indeks elemen sebelumnya untuk menyusun kembali subsekuens. Kompleksitas waktunya adalah O(n²).

## 2. Praktikum 2 — Knight's Tour (GUI 8×8)

### Alur penggunaan

1. Buka terminal pada folder project.
2. Jalankan `python knights_tour/ui.py`.
3. Pilih posisi awal kuda dengan **mengklik langsung kotak pada papan** atau **mengetik koordinat `A1`–`H8`** (contoh `D4`).
4. Pilih jenis tour:
    - **Open Tour** (perjalanan berhenti di sebarang kotak tanpa menyerang kotak awal).
    - **Closed Tour** (kotak terakhir dapat menyerang kotak awal sehingga membentuk siklus).
5. Klik **Tampilkan Langsung** untuk melihat hasil seketika, atau **Animasi Langkah** untuk melihat pergerakan kuda bertahap, lalu **Reset** untuk mengulang.

### Input

- Posisi awal kuda (`A1`–`H8`, via klik papan atau kolom teks).
- Jenis tour (`Open Tour` atau `Closed Tour`).

### Output

- Visualisasi papan catur 8×8 lengkap dengan garis rute terhubung, panah arah, titik awal (hijau), posisi akhir kuda (`♞`), serta nomor urutan langkah `1`–`64`. Pada **Closed Tour**, garis merah putus-putus menandai langkah penutup kembali ke kotak awal.
- Status validasi tour beserta jumlah percobaan pencarian.
- Daftar urutan koordinat perjalanan (`D4 -> ...`).

### Gambaran algoritma

Program menggunakan **Warnsdorff's Rule**: dari posisi saat ini, kuda memeriksa seluruh kotak legal yang belum dikunjungi, menghitung jumlah langkah lanjutan (*degree*) masing-masing kandidat, lalu memilih kandidat dengan *degree* paling sedikit. Jika terjadi seri, kandidat dipilih secara acak dan percobaan diulang hingga memenuhi syarat Open atau Closed Tour lalu diverifikasi oleh `validate_tour`.

## Cara menjalankan program

Jalankan program sesuai praktikum yang ingin diuji:

```bash
python Praktikum1.py
```

```bash
python Praktikum2.py
```

```bash
python knights_tour/ui.py
```

Pada beberapa sistem, perintah Python menggunakan `python3`, sehingga jalankan `python3 Praktikum1.py`, `python3 Praktikum2.py`, atau `python3 knights_tour/ui.py`.

# Praktikum Teori Graph

Dua program Python untuk menyelesaikan tugas praktikum pada materi **Tree** dan **Graph Traversals**.

## Isi folder

- `Praktikum1.py` — Largest Monotonically Increasing Subsequence.
- `Praktikum2.py` — Knight's Tour pada papan catur 8×8.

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

## 2. Praktikum 2 — Knight's Tour

### Alur penggunaan

1. Buka terminal pada folder project.
2. Jalankan `python Praktikum2.py`.
3. Masukkan posisi awal kuda menggunakan koordinat A1 sampai H8, misalnya `D4`.
4. Pilih jenis tour:
    - `1` untuk **Open Tour**.
    - `2` untuk **Closed Tour**.
5. Program mencari rute dan menampilkan papan catur serta urutan koordinat kunjungan.

### Input

- Posisi awal kuda (A1–H8).
- Jenis tour (1 atau 2).

### Output

- Status pencarian rute.
- Papan catur 8×8 berisi nomor urutan kunjungan 01–64.
- Urutan koordinat perjalanan kuda.

**Open Tour:** kuda mengunjungi seluruh 64 kotak tepat satu kali. Kotak terakhir tidak menyerang kotak awal.

**Closed Tour:** kuda mengunjungi seluruh 64 kotak tepat satu kali. Kotak terakhir dapat menyerang kotak awal sehingga perjalanan dapat ditutup.

### Gambaran algoritma

Program menggunakan **Warnsdorff's Rule**. Dari langkah kuda yang masih legal, program memprioritaskan kotak yang memiliki pilihan langkah lanjutan paling sedikit. Jika beberapa pilihan memiliki jumlah yang sama, program memilih salah satunya secara acak. Percobaan diulang apabila rute buntu atau tidak memenuhi jenis tour yang dipilih.

## Cara menjalankan program

Jalankan program sesuai praktikum yang ingin diuji:

```bash
python Praktikum1.py
```

```bash
python Praktikum2.py
```

Pada beberapa sistem, perintah Python menggunakan `python3`, sehingga jalankan `python3 Praktikum1.py` atau `python3 Praktikum2.py`.

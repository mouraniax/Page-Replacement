# Simulasi Page Replacement: FIFO vs LRU

Program simulasi berbasis terminal (CLI) untuk membandingkan dua algoritma page replacement pada manajemen memori sistem operasi, yaitu **FIFO (First In First Out)** dan **LRU (Least Recently Used)**. Program ini dibuat sebagai bagian dari proyek mata kuliah Pengantar Sistem Operasi.

## Fitur

- Menjalankan FIFO dan LRU pada input yang sama (jumlah frame dan urutan referensi halaman).
- Menampilkan isi frame pada setiap langkah beserta status **HIT** atau **FAULT**.
- Menghitung **Page Fault**, **Page Hit**, dan **Fault Rate** untuk masing-masing algoritma.
- Menampilkan perbandingan akhir dan algoritma dengan page fault paling sedikit.

## Kebutuhan

- Python 3.6 atau lebih baru.
- Tidak membutuhkan library tambahan.

## Cara Menjalankan

```bash
python simulasi_page_replacement.py
```

Pada beberapa sistem perintahnya `python3`:

```bash
python3 simulasi_page_replacement.py
```

Program meminta dua masukan:

1. **Jumlah frame**, berupa bilangan bulat, misalnya `3`.
2. **Urutan referensi halaman**, berupa bilangan bulat yang dipisahkan spasi, misalnya `1 2 3 4 1 2 5 1 2 3 4 5`.

### Contoh Masukan dan Keluaran

```
Jumlah frame            : 3
Urutan referensi (spasi): 1 2 3 4 1 2 5 1 2 3 4 5

=== FIFO ===
Ref  Isi Frame             Status
1    [1]                   FAULT
2    [1, 2]                FAULT
3    [1, 2, 3]             FAULT
4    [2, 3, 4]             FAULT
1    [3, 4, 1]             FAULT
2    [4, 1, 2]             FAULT
5    [1, 2, 5]             FAULT
1    [1, 2, 5]             HIT
2    [1, 2, 5]             HIT
3    [2, 5, 3]             FAULT
4    [5, 3, 4]             FAULT
5    [5, 3, 4]             HIT
Page Fault: 9 | Page Hit: 3 | Fault Rate: 75.00%

=== LRU ===
(tabel langkah LRU ditampilkan dengan format yang sama)
Page Fault: 10 | Page Hit: 2 | Fault Rate: 83.33%

=== PERBANDINGAN ===
FIFO : 9 fault dari 12 referensi
LRU  : 10 fault dari 12 referensi
Page fault paling sedikit: FIFO
```

Isi frame ditulis dari kiri ke kanan. Pada FIFO, elemen paling kiri adalah halaman yang paling lama berada di memori. Pada LRU, elemen paling kiri adalah halaman yang paling lama tidak digunakan.

## Struktur Kode

| Fungsi | Keterangan |
|---|---|
| `fifo(refs, n_frame)` | Simulasi FIFO. Korban penggantian adalah halaman yang paling dahulu masuk. Hit tidak mengubah urutan. |
| `lru(refs, n_frame)` | Simulasi LRU. Setiap hit memindahkan halaman ke posisi paling baru, korban adalah halaman paling lama tidak dipakai. |
| `tampilkan(nama, jejak, fault, total)` | Mencetak tabel langkah dan ringkasan page fault, page hit, serta fault rate. |
| `main()` | Membaca masukan, menjalankan kedua algoritma, lalu mencetak perbandingan. |

Fungsi `fifo()` dan `lru()` sama-sama mengembalikan pasangan `(jumlah_fault, jejak)`. Setiap elemen `jejak` berisi `(referensi, isi_frame, hit)`.

## Rumus

```
Page Hit   = Total Referensi - Page Fault
Fault Rate = (Page Fault / Total Referensi) x 100%
```

## Contoh Hasil Pengujian

Referensi: `1 2 3 4 1 2 5 1 2 3 4 5` (12 referensi)

| Frame | Algoritma | Page Fault | Page Hit | Fault Rate |
|---|---|---|---|---|
| 2 | FIFO | 12 | 0 | 100,00% |
| 2 | LRU | 12 | 0 | 100,00% |
| 3 | FIFO | 9 | 3 | 75,00% |
| 3 | LRU | 10 | 2 | 83,33% |
| 4 | FIFO | 10 | 2 | 83,33% |
| 4 | LRU | 8 | 4 | 66,67% |

Pada FIFO, penambahan frame dari 3 ke 4 menaikkan page fault dari 9 ke 10. Fenomena ini dikenal sebagai anomali Belady dan tidak terjadi pada LRU.

## Keterbatasan

- Program hanya mensimulasikan logika penggantian halaman, bukan memori sistem operasi yang sesungguhnya.
- Masukan harus berupa bilangan bulat. Tidak ada validasi untuk masukan yang salah format.
- Belum mengukur waktu eksekusi, membedakan akses baca atau tulis, maupun membandingkan dengan algoritma Optimal.

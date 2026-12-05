# Praktikum Teori Graf: Largest Monotonically Increasing Subsequence

Program Python untuk mencari **subsequence naik ketat terpanjang** dari suatu urutan bilangan. Istilah Largest Monotonically Increasing Subsequence (LMIS) pada tugas ini juga dikenal sebagai Longest Increasing Subsequence (LIS).

## 1. Memahami masalah

Subsequence diperoleh dengan mengambil beberapa elemen tanpa mengubah urutan asalnya. Elemen yang dipilih **tidak harus bersebelahan**. Naik ketat berarti setiap elemen berikutnya harus lebih besar: `a₁ < a₂ < ... < aₖ`. Nilai yang sama tidak memperpanjang subsequence.

Tujuannya memaksimalkan **jumlah elemen**, bukan jumlah nilai elemennya. Program tidak mengurutkan input karena pengurutan akan mengubah masalah.

Contoh dari slide:

```text
Input       : [4, 1, 13, 7, 0, 2, 8, 11, 3]
Panjang LMIS: 4
LMIS        : [0, 2, 8, 11]
Posisi      : [5, 6, 7, 8]
```

`[4, 7, 8, 11]` dan `[1, 2, 8, 11]` juga merupakan jawaban optimal. Program mengembalikan **satu** jawaban yang valid; tidak harus semua jawaban atau jawaban dengan posisi paling awal.

## 2. Cara menjalankan

```powershell
& ..\.venv\Scripts\python.exe lmis_problem.py
```

### A. Input interaktif

```console
python lmis_problem.py
```

Masukkan, misalnya, `4, 1, 13, 7, 0, 2, 8, 11, 3`. Spasi atau koma dapat dipakai sebagai pemisah. Tekan **Enter** tanpa input untuk memakai contoh pada slide. Ketik `q` untuk keluar. Jika input bukan bilangan bulat, program menjelaskan kesalahan dan meminta input kembali.

### B. Input langsung dari perintah

```console
python lmis_problem.py 4 1 13 7 0 2 8 11 3
python lmis_problem.py -5 -2 -3 0 4
```

Untuk mode ini, gunakan spasi sebagai pemisah. Bilangan negatif dan nilai berulang diperbolehkan.

### C. Input dari file teks

Buat file `data.txt`, misalnya dengan isi berikut:

```text
4, 1, 13
7 0 2
8 11 3
```

Kemudian jalankan:

```console
python lmis_problem.py --file data.txt
```

File berisi urutan bilangan langsung, **tanpa jumlah elemen di awal**. Pemisah bisa berupa spasi, koma, atau baris baru. File kosong, file yang tidak ditemukan, dan isi yang tidak valid menghasilkan pesan kesalahan. Input argumen dan file tidak boleh digunakan bersamaan.

Panduan singkat juga tersedia melalui:

```console
python lmis_problem.py --help
```

## 3. Algoritma yang digunakan

Penelusuran semua cabang tree mudah dikaitkan dengan slide, tetapi jumlah pilihannya dapat tumbuh eksponensial. Dynamic programming dengan membandingkan semua pasangan lebih sederhana dijabarkan, tetapi membutuhkan O(n²) waktu. Program ini memakai **pencarian biner dan ekor minimum**, dengan waktu **O(n log n)** dan memori **O(n)**.

Ada tiga daftar utama:

| Variabel | Kegunaan |
| --- | --- |
| `ekor[k]` | Nilai akhir terkecil untuk subsequence naik sepanjang `k + 1` dari elemen yang sudah diproses. |
| `indeks_ekor[k]` | Indeks asli elemen yang menjadi ekor tersebut. |
| `pendahulu[i]` | Indeks elemen sebelumnya dalam rantai subsequence yang berakhir di indeks `i`; `-1` berarti tidak ada. |

Untuk setiap bilangan `nilai` pada indeks `i`:

1. `bisect_left(ekor, nilai)` mencari posisi pertama yang nilainya **lebih besar atau sama dengan** `nilai`.
2. Jika posisi tersebut lebih dari nol, catat `indeks_ekor[posisi - 1]` sebagai pendahulunya.
3. Jika posisinya di ujung, tambahkan ekor baru: subsequence terpanjang bertambah satu elemen.
4. Jika posisinya sudah ada, ganti ekornya. Ekor yang lebih kecil memberi peluang lebih besar untuk diperpanjang oleh elemen berikutnya.
5. Setelah seluruh input diproses, telusuri `pendahulu` dari ekor terakhir, lalu balik hasilnya untuk memperoleh urutan asli.

`bisect_left` membuat nilai yang sama menggantikan ekor, sehingga duplikat tidak dianggap kenaikan.

### Penelusuran contoh

| Nilai yang diproses | Isi `ekor` setelah pemrosesan |
| --- | --- |
| 4 | `[4]` |
| 1 | `[1]` |
| 13 | `[1, 13]` |
| 7 | `[1, 7]` |
| 0 | `[0, 7]` |
| 2 | `[0, 2]` |
| 8 | `[0, 2, 8]` |
| 11 | `[0, 2, 8, 11]` |
| 3 | `[0, 2, 3, 11]` |

Panjang akhir `ekor` adalah 4. **Isi `ekor` tidak selalu merupakan subsequence yang valid.** Pada contoh ini, `3` muncul setelah `11` dalam input. Karena itu, hasil direkonstruksi melalui `pendahulu`, sehingga diperoleh `[0, 2, 8, 11]`.

### Mengapa hasilnya benar?

Setelah setiap elemen diproses, `ekor[k]` menyimpan ekor minimum yang bisa dicapai untuk panjang `k + 1`. Mengganti ekor dengan nilai lebih kecil atau sama tidak mengurangi panjang yang telah ditemukan dan mempertahankan peluang perpanjangan. Jika nilai baru lebih besar dari semua ekor, ia dapat memperpanjang subsequence terpanjang satu langkah.

Sebaliknya, untuk memperpanjang subsequence sepanjang `k`, nilai baru harus lebih besar dari ekornya. Karena program menyimpan ekor terkecil untuk panjang itu, kesempatan perpanjangan tidak terlewat. Maka jumlah ekor pada akhir proses sama dengan panjang optimal.

Setiap pendahulu dicatat dari elemen yang telah diproses dan bernilai lebih kecil. Rantai hasil rekonstruksi memiliki indeks yang meningkat serta nilai yang naik ketat, sehingga hasil benar-benar subsequence dari input.

## 4. Hubungan dengan tree dan graf

Pada gambar tugas, akar kosong mewakili subsequence kosong. Setiap cabang memilih elemen berikutnya yang posisinya lebih kanan dan nilainya lebih besar. Jalur terpanjang dari akar mewakili LMIS. Posisi asli perlu dibedakan meskipun dua elemen memiliki nilai yang sama.

Masalah yang sama juga dapat dimodelkan sebagai **graf berarah tanpa siklus (DAG)**:

- Setiap posisi input menjadi vertex.
- Ada edge `i → j` jika `i < j` dan `angka[i] < angka[j]`.
- LMIS adalah jalur dengan jumlah vertex terbanyak. Jalur dengan `k` vertex memiliki `k - 1` edge.

Sebagai contoh, posisi `5 → 6 → 7 → 8` pada input slide mewakili nilai `0 → 2 → 8 → 11`.

Program tidak membangun tree atau DAG secara eksplisit. Ringkasan ekor minimum dan tautan pendahulu cukup untuk mendapatkan satu jalur optimal, sehingga kode lebih ringkas dan penggunaan memori lebih hemat daripada menyimpan semua cabang.

## 5. Struktur kode dan kasus uji

- `cari_lmis(angka)`: algoritma utama; menghasilkan daftar indeks mulai dari 0.
- `baca_angka(teks)`: mengubah teks menjadi daftar bilangan bulat dan memvalidasi input.
- `main()`: mengelola sumber input dan menampilkan hasil dengan posisi mulai dari 1.

Contoh kasus untuk memeriksa hasil:

| Input | Panjang | Salah satu hasil optimal |
| --- | --- | --- |
| `[4, 1, 13, 7, 0, 2, 8, 11, 3]` | 4 | `[0, 2, 8, 11]` |
| `[1, 2, 3, 4]` | 4 | `[1, 2, 3, 4]` |
| `[5, 4, 3, 2]` | 1 | `[2]` |
| `[2, 2, 2]` | 1 | `[2]` |
| `[-5, -2, -3, 0, 4]` | 4 | `[-5, -3, 0, 4]` |
| `[7]` | 1 | `[7]` |
| `[]` (pemanggilan fungsi) | 0 | `[]` |

Input kosong pada mode interaktif memakai contoh slide; file kosong ditolak. Fungsi `cari_lmis([])` sendiri tetap mendukung daftar kosong dan menghasilkan `[]`.

Fitur pendukung penilaian meliputi tiga cara input, contoh bawaan, validasi dengan pesan kesalahan, dukungan bilangan negatif dan duplikat, serta tampilan posisi elemen untuk memeriksa bahwa hasil mengikuti urutan input.

### Verifikasi implementasi

Implementasi telah diperiksa pada 3.280 kemungkinan urutan dengan panjang 0–7 dan nilai dari `{-1, 0, 1}`. Panjang hasil dibandingkan dengan algoritma dynamic programming O(n²) sebagai pembanding independen. Indeks hasil juga diperiksa agar tetap berurutan dan nilainya naik ketat. Seluruh pemeriksaan tersebut lulus.

Sebanyak 13 skenario antarmuka juga lulus, mencakup contoh slide, bilangan negatif, contoh bawaan, input salah lalu diperbaiki, keluar dengan `q`, akhir input, bantuan, argumen salah, file valid, konflik sumber input, file kosong, isi file salah, dan file tidak ditemukan.

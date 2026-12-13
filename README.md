# Proyek UAS Teknik Optimasi

## Analisis Perbandingan Mixed Integer Linear Programming (MILP) dan Genetic Algorithm (GA) dalam Optimasi Penjadwalan Ujian Mahasiswa

### 1. Informasi Kelompok

- **Mata Kuliah:** Teknik Optimasi
- **Program Studi:** S1 Sains Data, Universitas Negeri Surabaya
- **Tahun Akademik:** 2026/2027
- **Kelompok:** 11

**Anggota Kelompok:**
1. Lailil Hidayanti (24031554036)
2. Najwa Ayu Ramadhani (24031554168)
3. Alvida Lewiana (24031554198)

### 2. Deskripsi Proyek

Proyek ini membahas optimasi penjadwalan ujian mahasiswa dengan membandingkan dua metode optimasi, yaitu Mixed Integer Linear Programming (MILP) dan Genetic Algorithm (GA).

Penelitian menggunakan tiga dataset benchmark Carter/Toronto, yaitu:

- `hec-s-92`
- `sta-f-83`
- `yor-f-83`

Perbandingan dilakukan berdasarkan nilai objektif, kelayakan jadwal, waktu komputasi, hasil eksperimen, dan analisis performa kedua metode.

### 3. Metode yang Digunakan

1. **Mixed Integer Linear Programming (MILP)**

   Metode optimasi matematis yang digunakan untuk menyusun jadwal ujian dengan mempertimbangkan konflik antarujian.

2. **Genetic Algorithm (GA)**

   Metode metaheuristik yang menggunakan mekanisme populasi, seleksi, crossover, dan mutasi untuk mencari solusi penjadwalan ujian.

### 4. Struktur Repository

```text
Proyek-UAS-Teknik-Optimasi/
│
├── Kelompok_11_Lalilil_Hidayanti_Kode_2024D.ipynb
├── utils_bersama.py
│
├── Dataset/
│   ├── hec-s-92.crs
│   ├── hec-s-92.stu
│   ├── sta-f-83.crs
│   ├── sta-f-83.stu
│   ├── yor-f-83.crs
│   └── yor-f-83.stu
│
├── Hasil_Preprocessing/
│   ├── conflict_pairs_*.csv
│   ├── matriks_konflik_*.csv
│   ├── matriks_konflik_*.npy
│   └── metadata_*.json
│
├── Hasil_Eksperimen/
│   ├── MILP/
│   ├── GA/
│   ├── Subinstans/
│   └── Evaluasi/
│
└── README.md
```

*Catatan: File dan folder hasil eksperimen berisi keluaran yang dihasilkan selama proses penelitian. Tanda `*` menunjukkan nama dataset yang bersangkutan.*

### 5. File Pendukung

- **Notebook (`.ipynb`):** Notebook utama yang berisi proses preprocessing, pemodelan MILP, Genetic Algorithm, eksperimen, evaluasi, dan visualisasi.
- **`utils_bersama.py`:** Modul Python yang berisi fungsi utilitas dan evaluator bersama untuk metode MILP, GA, serta analisis hasil eksperimen.
- **Dataset:** Berisi data benchmark asli dalam format `.crs` dan `.stu`.
- **Hasil_Preprocessing:** Menyimpan hasil pengolahan dataset berupa pasangan konflik, matriks konflik, dan metadata.
- **Hasil_Eksperimen:** Menyimpan hasil eksperimen MILP, GA, sub-instans, dan evaluasi perbandingan.

### 6. Teknologi dan Library

- Python
- NumPy
- Pandas
- Matplotlib
- SciPy
- HiGHS (`highspy`)
- Google Colab
- Google Drive

### 7. Persiapan Sebelum Menjalankan Notebook

Sebelum menjalankan notebook, lakukan persiapan berikut:

1. Pastikan sudah memiliki akses ke folder Google Drive kelompok.
2. Buka tautan Google Drive kelompok yang telah dibagikan.
3. Tambahkan folder **Kelompok 11 - Teknik Optimasi** ke Google Drive pribadi menggunakan fitur **Tambahkan pintasan ke Drive**.
4. Pastikan folder tersebut tersedia di bagian My Drive.
5. Buka notebook menggunakan Google Colab.
6. Hubungkan Google Colab dengan akun Google yang memiliki akses ke folder Google Drive kelompok.
7. Jalankan sel instalasi library dan sel konfigurasi untuk menghubungkan Google Drive.
8. Pastikan notebook berhasil menemukan folder proyek, folder Dataset, dan file pendukung.

**Tautan Google Drive Kelompok:**

https://drive.google.com/drive/folders/1UAyWnjhSNfKTMoP_ZMwtX30a4sTtlpJW?usp=sharing

### 8. Cara Menjalankan Notebook

1. Buka file notebook menggunakan Google Colab.
2. Lakukan persiapan Google Drive sesuai petunjuk sebelumnya.
3. Jalankan sel instalasi library yang diperlukan:

   ```python
   %pip -q install highspy scipy pandas numpy matplotlib
   ```

4. Jalankan sel konfigurasi global untuk menghubungkan Google Drive dan menentukan lokasi folder proyek.
5. Pastikan folder `Dataset` berisi ketiga pasangan file `.crs` dan `.stu`.
6. Pastikan file `utils_bersama.py` tersedia di folder utama proyek.
7. Pastikan folder `Hasil_Preprocessing` dan `Hasil_Eksperimen` beserta hasil eksperimen yang diperlukan sudah tersedia.
8. Periksa pengaturan saklar eksperimen sebelum menjalankan notebook.

### 9. Pengaturan Saklar Eksperimen

Notebook menggunakan lima saklar untuk mengatur pelaksanaan eksperimen:

| Saklar | Fungsi |
|---|---|
| `JALANKAN_MILP_DASAR` | Eksperimen MILP formulasi dasar |
| `JALANKAN_MILP_KETAT` | Eksperimen MILP formulasi ketat |
| `JALANKAN_SUB` | Eksperimen sub-instans |
| `JALANKAN_GA` | Eksperimen Genetic Algorithm |
| `JALANKAN_SENSITIVITAS_GA` | Eksperimen sensitivitas GA |

Seluruh saklar diatur ke `False` untuk menggunakan hasil eksperimen yang sudah tersimpan tanpa menjalankan ulang proses optimasi.

**Penting:** Pengaturan `False` bukan berarti notebook tidak membutuhkan hasil eksperimen. File hasil preprocessing dan hasil eksperimen yang diperlukan tetap harus tersedia agar proses evaluasi, perbandingan, dan visualisasi dapat berjalan.

Apabila ingin melakukan reproduksi eksperimen dari awal, saklar dapat diatur ke `True` sesuai eksperimen yang ingin dijalankan. Proses ini memerlukan waktu komputasi lebih lama.

Setelah seluruh persiapan selesai, jalankan notebook dari awal menggunakan **Run All**.

### 10. Sumber Dataset

Dataset benchmark Carter/Toronto diperoleh dari:

https://people.cs.nott.ac.uk/pszrq/data.htm

Dataset yang digunakan:
- `hec-s-92`
- `sta-f-83`
- `yor-f-83`

### 11. Hasil Proyek

Proyek ini menghasilkan analisis perbandingan metode MILP dan GA dalam optimasi penjadwalan ujian mahasiswa. Hasil yang disajikan meliputi:

- Hasil preprocessing dan pembentukan matriks konflik.
- Hasil optimasi MILP dan Genetic Algorithm.
- Evaluasi kelayakan dan nilai objektif jadwal.
- Perbandingan waktu komputasi dan performa metode.
- Tabel, grafik, dan interpretasi hasil eksperimen.

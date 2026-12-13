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

Proyek ini membahas optimasi penjadwalan ujian mahasiswa tanpa kapasitas ruang (uncapacitated examination timetabling) dengan membandingkan dua metode optimasi, yaitu Mixed Integer Linear Programming (MILP) dan Genetic Algorithm (GA).

Penelitian menggunakan tiga instans benchmark Carter/Toronto Versi I:

- `hec-s-92`
- `sta-f-83`
- `yor-f-83`

Kedua metode memakai evaluator, fungsi objektif (penalti Carter per mahasiswa), dan batas waktu komputasi 300 detik yang sama. Perbandingan dilakukan berdasarkan nilai objektif, kelayakan jadwal, waktu komputasi, kestabilan hasil, sensitivitas parameter GA, serta konvergensi dan skalabilitas.

### 3. Metode yang Digunakan

1. **Mixed Integer Linear Programming (MILP)**

   Metode optimasi matematis (solver HiGHS) yang menyusun jadwal ujian dengan mempertimbangkan konflik antarujian. Formulasi dasar menjadi hasil utama, formulasi ketat menjadi eksperimen tambahan.

2. **Genetic Algorithm (GA)**

   Metode metaheuristik berbasis populasi dengan seleksi turnamen, uniform crossover, mutasi, elitisme, dan prosedur repair untuk mencari solusi penjadwalan ujian.

### 4. Struktur Repository

```text
Proyek-UAS-Teknik-Optimasi/
│
├── Teknik_Optimasi_Kelompok11_Gabungan.ipynb
├── utils_bersama.py
├── requirements.txt
├── README.md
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
│
└── Hasil_Eksperimen/
    ├── MILP/
    ├── GA/
    ├── Subinstans/
    └── Evaluasi/
```

*Catatan: folder `Hasil_Preprocessing` dan `Hasil_Eksperimen` berisi keluaran yang dihasilkan selama penelitian. Folder-folder ini harus berada satu level dengan notebook.*

### 5. File Pendukung

- **Notebook (`.ipynb`):** Notebook utama yang berisi preprocessing, pemodelan MILP, Genetic Algorithm, eksperimen, evaluasi, dan visualisasi. Notebook di repositori ini sudah dijalankan, sehingga keluaran dan grafik langsung tampil.
- **`utils_bersama.py`:** Modul Python berisi fungsi utilitas dan evaluator bersama untuk MILP, GA, dan analisis hasil. Notebook juga membuat ulang file ini lewat sel `%%writefile`.
- **`requirements.txt`:** Daftar pustaka Python yang dibutuhkan.
- **`Dataset/`:** Data benchmark asli dalam format `.crs` dan `.stu`.
- **`Hasil_Preprocessing/`:** Hasil pengolahan dataset berupa metadata (JSON) dan matriks konflik (NPY).
- **`Hasil_Eksperimen/`:** Hasil eksperimen MILP, GA, sub-instans, dan evaluasi perbandingan (CSV, jadwal JSON, log solver, tabel, dan grafik).

### 6. Teknologi dan Library

- Python
- NumPy
- Pandas
- Matplotlib
- SciPy
- HiGHS (`highspy`)
- Google Colab dan Google Drive (opsional)

### 7. Persiapan dan Cara Menjalankan

**Opsi A: dari repositori (disarankan)**

1. Unduh repositori (Code, lalu Download ZIP) atau `git clone <URL-repositori>`.
2. Instal pustaka: `pip install -r requirements.txt`.
3. Buka notebook dari folder yang berisi `Dataset/`, `Hasil_Preprocessing/`, dan `Hasil_Eksperimen/`. Jika dijalankan dari lokasi lain (misalnya Colab tanpa Drive), tambahkan sel berikut sebelum sel konfigurasi:

   ```python
   import os
   os.environ["KELOMPOK_DIR"] = "/content/<nama-folder-repositori>"
   ```

**Opsi B: lewat Google Drive kelompok**

Tambahkan folder **Kelompok 11 - Teknik Optimasi** ke Drive pribadi (**Tambahkan pintasan ke Drive**), lalu buka notebook di Google Colab dengan akun yang memiliki akses.

Tautan: https://drive.google.com/drive/folders/1UAyWnjhSNfKTMoP_ZMwtX30a4sTtlpJW?usp=sharing

> **Perhatian:** folder Drive kelompok dipakai bersama. Saklar `True` pada Opsi B menimpa hasil di folder tersebut, jadi salin dulu folder ke Drive pribadi untuk mencoba reproduksi.

**Menjalankan:** periksa kelima saklar (bagian 8), lalu pilih **Run All**. Dengan semua saklar `False`, proses selesai dalam beberapa menit dan keluarannya (tabel, grafik, interpretasi) disimpan di `Hasil_Eksperimen/Evaluasi/`.

### 8. Pengaturan Saklar Eksperimen

Notebook menggunakan lima saklar untuk mengatur pelaksanaan eksperimen:

| Saklar | Fungsi |
|---|---|
| `JALANKAN_MILP_DASAR` | Eksperimen MILP formulasi dasar |
| `JALANKAN_MILP_KETAT` | Eksperimen MILP formulasi ketat |
| `JALANKAN_SUB` | Eksperimen sub-instans |
| `JALANKAN_GA` | Eksperimen Genetic Algorithm |
| `JALANKAN_SENSITIVITAS_GA` | Eksperimen sensitivitas GA |

Seluruh saklar diatur ke `False` untuk menggunakan hasil eksperimen yang sudah tersimpan tanpa menjalankan ulang proses optimasi.

**Penting:** `False` bukan berarti notebook tidak membutuhkan hasil eksperimen. File hasil preprocessing dan hasil eksperimen tetap harus tersedia agar evaluasi, perbandingan, dan visualisasi dapat berjalan.

Untuk mereproduksi eksperimen dari awal, ubah saklar yang diinginkan ke `True`. Perlu diperhatikan:

- Prosesnya memakan waktu lama (MILP 300 detik per instans, GA 300 detik per seed).
- File hasil yang sudah ada akan **tertimpa**.
- Pencarian dibatasi waktu dinding, sehingga angka yang diperoleh dapat sedikit berbeda dari laporan, bergantung pada kecepatan mesin.

### 9. Sumber Dataset

Dataset benchmark Carter/Toronto diperoleh dari:

https://people.cs.nott.ac.uk/pszrq/data.htm

Dataset yang digunakan: `hec-s-92`, `sta-f-83`, dan `yor-f-83`. Jumlah slot per instans (18, 13, dan 21) diambil dari literatur.

### 10. Hasil Proyek

Proyek ini menghasilkan analisis perbandingan MILP dan GA dalam optimasi penjadwalan ujian mahasiswa. Hasil yang disajikan meliputi:

- Hasil preprocessing dan pembentukan matriks konflik.
- Hasil optimasi MILP dan Genetic Algorithm.
- Evaluasi kelayakan dan nilai objektif jadwal.
- Perbandingan waktu komputasi dan performa metode.
- Tabel, grafik, dan interpretasi hasil eksperimen.

Ringkasan nilai objektif pada batas waktu 300 detik (makin kecil makin baik):

| Instans | MILP dasar | GA terbaik (10 seed) | GA rata-rata |
|---|---|---|---|
| hec-s-92 | 12,4169 | 10,7170 | 12,0072 |
| sta-f-83 | 162,3715 | 157,3764 | 157,8304 |
| yor-f-83 | 45,4442 | 42,2444 | 43,5740 |

MILP pada ketiga instans berakhir dengan status `layak_waktu_habis` (optimalitas belum terbukti), sedangkan seluruh 30 percobaan GA menghasilkan jadwal layak. Rincian lengkap ada di laporan.

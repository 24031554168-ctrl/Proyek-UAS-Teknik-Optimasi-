# Proyek UAS Teknik Optimasi
## Analisis Perbandingan Mixed Integer Linear Programming (MILP) dan Genetic Algorithm (GA) dalam Optimasi Penjadwalan Ujian Mahasiswa

### Informasi Kelompok
- **Mata Kuliah:** Teknik Optimasi
- **Program Studi:** S1 Sains Data, Universitas Negeri Surabaya
- **Tahun Akademik:** 2026/2027
- **Kelompok:** 11

**Anggota Kelompok:**
1. Lailil Hidayanti (24031554036)
2. Najwa Ayu Ramadhani (24031554168)
3. Alvida Lewiana (24031554198)

### Deskripsi Proyek
Proyek ini membahas optimasi penjadwalan ujian mahasiswa dengan membandingkan dua metode optimasi, yaitu Mixed Integer Linear Programming (MILP) dan Genetic Algorithm (GA).

Penelitian menggunakan tiga dataset benchmark Carter/Toronto, yaitu:
- `hec-s-92`
- `sta-f-83`
- `yor-f-83`

Perbandingan dilakukan berdasarkan hasil penjadwalan, nilai objektif, kelayakan jadwal, waktu komputasi, dan analisis hasil eksperimen.

### Metode yang Digunakan
1. **Mixed Integer Linear Programming (MILP):** Metode optimasi matematis untuk menyusun jadwal ujian dengan mempertimbangkan konflik antarujian.
2. **Genetic Algorithm (GA):** Metode metaheuristik yang menggunakan mekanisme populasi, seleksi, crossover, dan mutasi untuk mencari solusi penjadwalan.

### Struktur Repository

```text
Proyek-UAS-Teknik-Optimasi/
│
├── Notebook_UAS.ipynb
├── Dataset/
│   ├── hec-s-92.crs
│   ├── hec-s-92.stu
│   ├── sta-f-83.crs
│   ├── sta-f-83.stu
│   ├── yor-f-83.crs
│   └── yor-f-83.stu
│
├── Hasil_Eksperimen/
│   ├── MILP/
│   ├── GA/
│   ├── Subinstans/
│   └── Evaluasi/
│
├── Hasil_Preprocessing/
│
└── README.md
```

*Catatan: Struktur folder dan nama notebook mengikuti file yang benar-benar diunggah ke repository.*

### Teknologi dan Library
- Python
- NumPy
- Pandas
- Matplotlib
- SciPy
- HiGHS (`highspy`)
- Google Colab / Jupyter Notebook

### Cara Menjalankan Notebook

1. Unduh atau clone repository ini.
2. Pastikan folder `Dataset/`, `Hasil_Eksperimen/`, dan `Hasil_Preprocessing/` tersedia.
3. Buka file notebook menggunakan Google Colab atau Jupyter Notebook.
4. Instal library yang diperlukan melalui sel instalasi pada notebook.
5. Pastikan lokasi folder proyek sudah sesuai dengan konfigurasi notebook.
6. Pastikan seluruh saklar eksperimen bernilai `False` untuk menggunakan hasil eksperimen yang sudah tersimpan.
7. Jalankan notebook dari awal menggunakan **Run All**.
8. Notebook akan membaca dataset, hasil preprocessing, dan hasil eksperimen yang tersedia untuk melakukan evaluasi serta menampilkan tabel dan grafik analisis.

**Penting:** Saklar eksperimen dipertahankan pada `False` agar eksperimen MILP dan GA tidak dijalankan ulang. Hasil eksperimen yang diperlukan harus tersedia di folder hasil masing-masing.

### Sumber Dataset
Dataset benchmark Carter/Toronto diperoleh dari:

https://people.cs.nott.ac.uk/pszrq/data.htm

### Hasil Proyek
Proyek menghasilkan perbandingan metode MILP dan GA dalam optimasi penjadwalan ujian mahasiswa, termasuk evaluasi solusi, tabel perbandingan, grafik, dan interpretasi hasil eksperimen.

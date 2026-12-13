# Interpretasi otomatis hasil MILP vs GA

Anggaran waktu per percobaan: 300 detik untuk MILP maupun GA. Penilai tunggal: evaluasi_jadwal. Baris dievaluasi: 33; ditandai selisih > 1e-06: 0.

## hec-s-92 (E = 81, N = 2823, T = 18)
- MILP: status layak_waktu_habis, objektif 12,4169, bound 0,0000, gap 100,00%, waktu 300,8 detik.
  - Solver memperbaiki jadwal awal (heuristik, objektif 14,3900) sebesar 13,71%.
  - Bound bernilai 0 (batas bawah trivial dari relaksasi LP): gap besar di sini berarti optimalitas tidak terbukti dalam waktu ini, bukan bahwa solusinya pasti buruk.
- GA (10 seed, layak 100%): terbaik 10,7170, rata-rata 12,0072 ± 0,6766, terburuk 13,3259, koefisien variasi 5,64%.
- Perbandingan: nilai terbaik GA lebih rendah 13,69% daripada MILP (rata-rata GA: -3,30% relatif terhadap MILP; negatif = lebih rendah).

## sta-f-83 (E = 139, N = 611, T = 13)
- MILP: status layak_waktu_habis, objektif 162,3715, bound 0,0000, gap 100,00%, waktu 300,1 detik.
  - Solver memperbaiki jadwal awal (heuristik, objektif 168,3404) sebesar 3,55%.
  - Bound bernilai 0 (batas bawah trivial dari relaksasi LP): gap besar di sini berarti optimalitas tidak terbukti dalam waktu ini, bukan bahwa solusinya pasti buruk.
- GA (10 seed, layak 100%): terbaik 157,3764, rata-rata 157,8304 ± 0,4188, terburuk 158,8101, koefisien variasi 0,27%.
- Perbandingan: nilai terbaik GA lebih rendah 3,08% daripada MILP (rata-rata GA: -2,80% relatif terhadap MILP; negatif = lebih rendah).

## yor-f-83 (E = 181, N = 941, T = 21)
- MILP: status layak_waktu_habis, objektif 45,4442, bound 0,0000, gap 100,00%, waktu 300,5 detik.
  - Solver memperbaiki jadwal awal (heuristik, objektif 45,4442) sebesar 0,00%.
  - Bound bernilai 0 (batas bawah trivial dari relaksasi LP): gap besar di sini berarti optimalitas tidak terbukti dalam waktu ini, bukan bahwa solusinya pasti buruk.
- GA (10 seed, layak 100%): terbaik 42,2444, rata-rata 43,5740 ± 1,0192, terburuk 45,5335, koefisien variasi 2,34%.
- Perbandingan: nilai terbaik GA lebih rendah 7,04% daripada MILP (rata-rata GA: -4,12% relatif terhadap MILP; negatif = lebih rendah).
- Terhadap literatur (34,84): GA terbaik 21,25%, GA rata-rata 25,07%, MILP 30,44% (positif = lebih buruk dari literatur).

## Catatan metodologis
- Pada instans penuh, MILP tidak membuktikan optimalitas dalam anggaran waktu ini (bound trivial, jumlah node sangat kecil). Keunggulan GA di sini mencerminkan keterbatasan formulasi dan anggaran waktu, bukan keunggulan GA secara umum.
- Pada instans yang hasil MILP-nya sama dengan jadwal awal heuristik (perbaikan 0%), hasil MILP praktis bukan hasil optimasi solver.
- Pembanding yang lebih adil: median/rata-rata GA dan jumlah seed yang mengalahkan MILP (tabel uji statistik), bukan hanya terbaik dari 10 seed.
- Eksperimen sub-instans (MILP terbukti optimal) disajikan terpisah di Hasil_Eksperimen/Subinstans.

## Ringkasan lintas instans
- Nilai terbaik per instans: GA 3, MILP 0, sama 0.
- Sensitivitas GA: rata-rata fitness terendah pada populasi 50 dengan mutasi 0,5/E (157,777); tertinggi pada populasi 200 dengan mutasi 2/E (159,428); selisih 1,05%. Kesimpulan berlaku untuk satu instans dan 120 detik per percobaan.

Catatan: perbandingan memakai satu seed MILP dan 10 seed GA pada anggaran waktu yang sama. Hasil pada tabel ini tidak membuktikan keunggulan umum suatu metode di luar instans dan pengaturan yang diuji.
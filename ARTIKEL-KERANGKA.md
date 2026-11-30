# Kerangka artikel — draf 0.1

Target: jurnal nasional SINTA (belum dipilih; verifikasi indeks dulu). Format mengikuti template jurnal terpilih.
Perkiraan panjang 4.500–6.000 kata, ringkas dan padat — bukan gaya skripsi.

## Judul

Prediksi Peringkat Return Floor Price Lintas Koleksi Non-Fungible Token (NFT) Berbasis Multimodal
Fusion Menggunakan Convolutional Neural Network (ResNet-50) dan Algoritma CatBoost

## Abstrak (200–250 kata, satu paragraf)

1. Latar: floor price NFT sangat fluktuatif, pelaku pasar butuh sinyal jangka pendek
2. Masalah: studi yang ada memakai fitur pasar saja, sinyal visual artwork belum diuji
3. Tujuan + pertanyaan riset
4. Metode: kohort tetap, horizon 7 hari, late fusion, walk-forward + embargo
5. Hasil: angka IC dan selisih terhadap baseline (tulis setelah eksperimen)
6. Kesimpulan: visual menambah / tidak menambah, dan implikasinya

Kata kunci: NFT, floor price, multimodal fusion, ResNet-50, CatBoost, peringkat lintas koleksi

## 1. Pendahuluan (~700 kata)

- Pasar NFT: volume, sifat spekulatif, penurunan tajam pasca-2022
- Masalah praktis: floor price bergerak cepat, keputusan beli/jual jangka pendek tanpa sinyal kuantitatif
- Masalah ilmiah: prediksi harga NFT umumnya tabular dan single-collection; visual artwork diperlakukan sebagai metadata, bukan sinyal
- **Gap** (wajib eksplisit, satu paragraf): belum ada studi yang menguji apakah fitur visual menambah daya prediksi di atas fitur pasar
- Kontribusi, 3 butir bernomor:
  1. Kerangka peringkat lintas koleksi berhorizon 7 hari
  2. Uji empiris nilai sinyal visual lewat ablasi berlapis, termasuk ResNet inisialisasi acak
  3. Protokol evaluasi tahan kebocoran (embargo + lag)
- Pertanyaan riset, bentuk tanya yang bisa dijawab "tidak"
- Struktur artikel (satu paragraf penutup)

## 2. Tinjauan Pustaka (~800 kata)

- Prediksi harga aset digital & NFT: pendekatan yang sudah dicoba, keterbatasannya
- Multimodal fusion: level early/late/hybrid, kapan dipakai
- CNN transfer learning untuk citra bergaya (domain gap ImageNet)
- CatBoost untuk data tabular heterogen
- Sintesis gap: satu paragraf yang menyimpulkan belum ada yang menggabungkan keempatnya

Sitasi: minimal 20, ≥80% terbitan 10 tahun terakhir, gaya IEEE (bukan Harvard).

## 3. Metode (~1.200 kata)

- 3.1 Data & kohort: sumber OpenSea, kriteria pemilihan pada t0, jumlah koleksi, jendela, penanganan koleksi mati
- 3.2 Definisi floor: listing publik aktif, aturan pembuangan outlier/self-trade, fallback sale
- 3.3 Label: log-return 7 hari, cara penanganan NaN
- 3.4 Fitur tabular: daftar + aturan lag
- 3.5 Fitur visual: ResNet-50, sumber token, agregasi, normalisasi
- 3.6 Arsitektur & fusion: late fusion, hyperparameter
- 3.7 Protokol evaluasi: walk-forward, embargo, metrik, uji Wilcoxon
- 3.8 Baseline & ablasi: rujuk tabel A0–A7
- Diagram pipeline (Gambar 1)

## 4. Hasil (~1.000 kata)

- 4.1 Statistik deskriptif kohort (Tabel 1): n koleksi, rentang floor, volume, jumlah event
- 4.2 Kinerja model (Tabel 2): IC, MAE, RMSE, akurasi arah per fold
- 4.3 Ablasi (Tabel 3): A0–A7, selisih IC + p-value Wilcoxon
- 4.4 Analisis per horizon & per kategori koleksi
- 4.5 Analisis kesalahan: contoh kasus skor tinggi yang gagal
- Gambar: kurva IC per fold (G2), scatter prediksi vs aktual (G3)

Aturan: setiap angka di teks harus ada di tabel; tidak ada klaim tanpa p-value atau interval.

## 5. Pembahasan (~900 kata)

- Mengapa visual membantu / tidak: hubungkan ke sifat sinyal, bukan spekulasi
- Perbandingan dengan studi terdahulu: mana yang konsisten, mana yang bertentangan, mengapa
- Implikasi praktis: siapa yang bisa memakai, sebatas apa
- Keterbatasan: satu marketplace, periode bearish, domain gap, manipulasi floor

## 6. Kesimpulan (~250 kata)

- Jawaban langsung atas pertanyaan riset
- Kontribusi metodologis
- Saran penelitian lanjutan (lintas chain, horizon lain, arsitektur visual khusus seni)

## Wajib sebelum submit

- Uji plagiarisme ≤ 30% (SOP FTIK)
- Semua sitasi IEEE, dikelola Mendeley/Zotero, bukan manual
- Repo kode publik + arsip zip untuk lampiran
- Pernyataan ketersediaan data & atribusi OpenSea
- Cek scope jurnal sebelum kirim; LoA cukup, tapi artikel tetap harus lolos review

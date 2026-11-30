# Riset Ferry — status kerja (untuk lanjut lintas sesi/model)

Terakhir diperbarui: 2026-11-30 (UTC)

## Konteks akademik
- Ferry Irawan, NPM 21312037, Informatika, FTIK Universitas Teknokrat Indonesia. IPK 3.34, 138 SKS, semester 11.
- Jalur: **non-skripsi → Publikasi Karya Ilmiah, Jurnal Nasional SINTA 1-4**. Form F-KPS-1305 tgl 29-10-2026, ACC Kaprodi Yuri Rahmanto. Lulus cukup dengan **LoA**. Biaya APC ditanggung mahasiswa.
- Pembimbing: Dr. Sc. Dedi Darwis, M.Kom. (Dekan FTIK; minat: data mining, pengolahan citra).
- Judul disetujui: *Prediksi Floor Price NFT Berbasis Multimodal Fusion Menggunakan ResNet-50 dan CatBoost*.
  - Judul cadangan (sudah disetujui juga): *Deteksi Transaksi Anomali dan Wash Trading pada Ekosistem NFT Menggunakan SNA dan XGBoost*.

## Keputusan metode
- Pertanyaan riset: **apakah sinyal visual artwork menambah akurasi dibanding model tabular murni?** (harus bisa dijawab "tidak")
- Fusion level: belum ditetapkan (early / late / hybrid) — late fusion disarankan agar ablasi bersih.
- Horizon prediksi: **7 hari (diputuskan 2026-11-30)**. Desain: cross-sectional per tanggal, lihat METHOD.md.
- Fusion level: late fusion sebagai model usulan, early fusion sebagai pembanding (A4).
- Split: walk-forward + embargo 7 hari. Semua fitur di-lag agar tidak bocor.
- Floor direkonstruksi dari **event listing** (min. listing), bukan last sale.
- Baselines wajib: CatBoost tabular-only, XGBoost, RF, GRU/LSTM. Ablasi: ResNet frozen vs fine-tuned.
- Chain/marketplace: **Ethereum + OpenSea** (sumber utama). Magic Eden sekunder; Tensor dihindari (alpha).

## Status data
- Key OpenSea instan (600 baca/jam, kedaluwarsa 2026-12-07) di `oskey.txt`. Key permanen: opensea.io/settings/developer.
- `probe_floor.py` — penarik event, resume-aman, 7.5 dtk/panggilan. **Butuh User-Agent mirip curl, kalau tidak 403.**
- Probe 5 koleksi × 90 hari SEDANG BERJALAN (data/*.csv). Terbukti: riwayat tembus ≥ Jan 2022; 1 koleksi 2 hari = 1.649 baris.
- Keterbatasan: token_id kosong pada sebagian event sale; perlu `include` atau ambil ulang.
- Skala: 480 panggilan/jam → studi penuh butuh backfill subset (20–30 koleksi × 180 hari) + snapshot `stats` harian.

## Pending
1. **ACC ulang judul revisi** ke kaprodi (judul berubah ke versi peringkat lintas koleksi, sudah ACC tanggal 29-10 — perubahan wajib tertulis).
2. Konfirmasi tertulis bahwa jalur murni publikasi (bukan skripsi).
3. Ajukan kenaikan rate limit OpenSea untuk pengumpulan penuh.
4. Susun kerangka artikel + tabel ablasi sebelum eksperimen.
5. Pilih kandidat jurnal SINTA (verifikasi indeks mandiri, bukan klaim jurnal).

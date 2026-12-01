# Skeleton naskah (Inggris) — Jurnal Teknoinfo

Mengikuti template resmi Teknoinfo, bukan format umum. Simpan sebagai `.docx` di template itu sebelum mengisi.

## Batasan template (dibaca dari berkas templatenya sendiri)

- Panjang **6–12 halaman**; judul Verdana 24 pt, **maksimal 18 kata**
- Abstrak **200–250 kata**, satu paragraf, 5 kata kunci
- Bagian: Introduction / Methodology / Result and Discussion / Conclusion
- Referensi **IEEE**, dikelola Mendeley, **minimal 20**, dan **80% terbitan ≤5 tahun terakhir** — lebih ketat dari dugaan awal
- Gambar 300 DPI, caption di bawah; tabel bergaris horizontal saja, caption di atas
- Bahasa Inggris saja; naskah berbahasa Indonesia ditolak tanpa review

Konsekuensi penting: ResNet (2016), CatBoost (2018), dan Shwartz-Ziv (2021) dihitung di luar 5 tahun. Dengan 30 referensi akhir, maksimal 6 yang boleh lebih tua — sisanya harus 2022 ke atas.

---

## Title (≤18 kata)

Cross-Collection NFT Floor Price Return Ranking Using ResNet-50 Visual Features and CatBoost Multimodal Fusion

*(14 kata. Jangan pakai versi panjang yang sudah disetujui kaprodi — 21 kata, melebihi batas template.)*

## Authors

Ferry Irawan¹*, Dedi Darwis¹
¹Informatics, Faculty of Computer Science and Engineering, Universitas Teknokrat Indonesia, Indonesia
*corresponding: <email>

## Abstract (200–250 kata, satu paragraf)

Urutan: konteks pasar NFT → keterbatasan studi yang ada (fitur pasar saja, level token) → tujuan + pertanyaan riset → data dan protokol (50 koleksi, horizon 7 hari, late fusion, walk-forward + embargo) → hasil (angka IC dan selisih) → kesimpulan dan implikasi.

**Jangan** menyebut "pertama". Sebut "berbeda dari studi sebelumnya yang memprediksi harga token individual".

## Keywords (5)

NFT floor price; cross-collection ranking; multimodal fusion; ResNet-50; CatBoost

## 1. Introduction (~700 kata)

- Pasar NFT dan sifat fluktuatifnya
- Masalah praktis: keputusan jangka pendek tanpa sinyal kuantitatif
- Masalah ilmiah: studi prediksi NFT berbasis fitur pasar, level token
- **Paragraf gap** — posisikan terhadap [1], [3], [4]:
  *"MERLIN [1] and FG-DSEN [4] demonstrate that visual and textual features carry predictive signal for individual NFT prices. Both, however, predict token-level selling prices and treat each NFT independently, leaving open whether visual signal survives when the target is a collection-level floor price and the task is a cross-sectional ranking."*
- Kontribusi bernomor: (i) kerangka peringkat lintas koleksi horizon 7 hari; (ii) uji nilai sinyal visual via ablasi berlapis termasuk inisialisasi acak; (iii) protokol tahan kebocoran
- Pertanyaan riset bentuk tanya
- Satu paragraf struktur artikel

## 2. Methodology (~1.400 kata)

- 2.1 Data and cohort — OpenSea, Ethereum, kriteria pada t0, koleksi mati dipertahankan
- 2.2 Floor definition and cleaning — listing publik minimum, buang 1 wei/outlier, self-trade
- 2.3 Target — log-return 7 hari, NaN policy
- 2.4 Tabular features — daftar, aturan lag ≥1 hari
- 2.5 Visual features — ResNet-50, 16 token/hari, agregasi mean+std, normalisasi
- 2.6 Fusion and model — late fusion, hyperparameter CatBoost
- 2.7 Evaluation protocol — walk-forward, embargo 7 hari, rank-IC utama, Wilcoxon
- 2.8 Baselines and ablations — A0, A3, A5, A7
- Gambar 1: pipeline diagram

## 3. Result and Discussion (~1.800 kata)

- 3.1 Cohort statistics (Table 1)
- 3.2 Predictive performance (Table 2)
- 3.3 Ablation (Table 3, dengan p-value)
- 3.4 Per-category behaviour
- 3.5 Error analysis
- Diskusi: mengapa visual membantu/tidak, bandingkan dengan [1], [3], [4] secara eksplisit, implikasi praktis, keterbatasan

## 4. Conclusion (~250 kata)

Jawaban langsung pertanyaan riset, kontribusi metodologis, saran lanjutan.

## References

IEEE, Mendeley, ≥20, 80% ≤5 tahun. Lihat `REFERENCES.md`; buang entri yang tak dipakai, dan tambahkan 2022+ untuk menggantikan yang tua.

## Pernyataan wajib

- Data availability + atribusi OpenSea
- Conflict of interest (jurnal kampus sendiri)
- Ucapan terima kasih ke pembimbing bila perlu
- Similarity ≤30% sebelum unggah

## Kalimat yang harus dihindari

- "first to use visual features for NFT"
- "state-of-the-art" tanpa pembanding
- "significantly better" tanpa p-value
- klaim prediksi harga yang dapat dipakai trading tanpa catatan biaya transaksi

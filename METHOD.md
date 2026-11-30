# Desain metode — versi 0.1

Judul (revisi 2026-11-30, menunggu ACC ulang kaprodi): Prediksi Peringkat Return Floor Price Lintas Koleksi Non-Fungible Token (NFT) Berbasis Multimodal Fusion Menggunakan Convolutional Neural Network (ResNet-50) dan Algoritma CatBoost
Horizon: **7 hari** (diputuskan 2026-11-30). Unit analisis: cross-sectional per tanggal (lihat METHOD.md).

## 1. Unit analisis — dan koreksi penting

Label bersifat deret waktu per koleksi, tetapi **fitur gambar bersifat statis** (artwork tidak berubah).
Model yang hanya melihat satu koleksi tidak bisa belajar apa pun dari gambar untuk horizon 7 hari;
embedding gambar cuma jadi identitas koleksi.

Karena itu desain diarahkan **cross-sectional per tanggal**: untuk setiap tanggal t, model memberi skor
prospek 7 hari ke depan untuk N koleksi sekaligus, dan gambar memberi sinyal pembeda antar-koleksi.

Modalitas visual dibuat **dinamis** agar tidak kolaps jadi identitas:
- Embedding ResNet-50 dari sampel token yang **di-listing pada hari t** (bukan seluruh koleksi)
- Agregat: rata-rata + simpangan baku embedding; plus jarak kosinus rata-rata ke 10 koleksi terlaris
- Sampel tetap: 32 token/hari, benih acak tetap per (koleksi, tanggal)

## 2. Label

`y(i,t) = ln(floor(i, t+7) / floor(i, t))` — log-return floor 7 hari.

Definisi floor harian:
- `floor(i,d) = min(harga listing publik yang aktif di d)`, satuan ETH
- Fallback bila tidak ada listing sah: min harga sale hari itu, diberi tanda `src=sale`
- Buang: listing 1 wei / harga absurd (>5× median 7 hari), private listing, sale self-trade (buyer=seller)
- Hari tanpa listing dan tanpa sale → `NaN`, tidak diinterpolasi buta

## 3. Fitur tabular (semua di-lag ≥1 hari)

Volume 7d/30d, jumlah sale, jumlah listing baru, rasio listing/Supply, jumlah holder unik,
konsentrasi holder, floor/MA30, volatilitas return 30d, waktu sejak sale terakhir,
rasio wash-trade (transaksi berpasangan alamat sama), plus dummy kategori koleksi.

## 4. Skema evaluasi

- Split **walk-forward**: latih 12 bulan → uji 3 bulan berikut → geser; minimal 4 fold
- **Embargo 7 hari** di setiap perbatasan fold (karena label menembus ke depan)
- Normalisasi hanya memakai statistik fold latih
- Metrik: MAE & RMSE pada log-return, Spearman rank-IC per tanggal (utama), akurasi arah
- MAPE dilaporkan sebagai pelengkap, bukan metrik utama (return dekat nol meledakkan MAPE)

## 5. Baseline dan tabel ablasi

| Kode | Konfigurasi | Tujuan |
|---|---|---|
| A0 | CatBoost, tabular saja | baseline utama |
| A1 | XGBoost, tabular saja | cek ketergantungan algoritma |
| A2 | LightGBM + GRU, tabular saja | baseline deret waktu |
| A3 | kNN pada embedding gambar saja | nilai sinyal visual murni |
| A4 | Early fusion (gabung fitur sebelum model) | fusion dangkal |
| A5 | Late fusion (stacking skor tabular + visual) | usulan |
| A6 | A5 tanpa fine-tune ResNet | uji nilai pretraining |
| A7 | A5 dengan ResNet inisialisasi acak | uji domain gap ImageNet → seni NFT |

Klaim hanya sah bila A5 mengalahkan A0 **dan** A3 secara signifikan (uji Wilcoxon signed-rank
pada rank-IC harian, α=0.05). Kalau tidak, kesimpulannya "visual tidak menambah" dan itu tetap terbit.

## 6. Ancaman validitas yang wajib ditulis di Limitations

Domain gap ImageNet vs seni digital; ketergantungan pada satu marketplace; periode pasar bearish;
koleksi mati/hiatus; floor sebagai konstruk yang bisa dimanipulasi wash trade.

## 8. Ukuran sampel (hasil simulasi daya uji)

SE rank-IC per tanggal: N=20 → 0.230; N=30 → 0.185; N=50 → 0.140; N=60 → 0.133; N=80 → 0.114.
Untuk mendeteksi ΔIC=0.05 (uji berpasangan, ρ=0.7): N=30 butuh 65 tanggal uji; **N=60 butuh 34**;
N=80 butuh 25. Target: **≥60 koleksi per tanggal, ~34 tanggal uji** (≈2.000 collection-day uji,
3× lipat untuk latih). Di bawah 30 koleksi rank-IC terlalu berisik untuk klaim apa pun.

Kohort dipilih dari **kriteria pada tanggal awal jendela**, bukan popularitas hari ini, agar tidak
survivorship bias: floor ≥ 0.5 ETH, ≥ 500 sale/90 hari, ≥ 300 holder di t0. Koleksi yang kemudian
mati tetap dipakai.

## 9. Reproduksibilitas

Benih tetap, `requirements.txt` terkunci, manifest unduhan, hash dataset, skrip split tersimpan.
Arsip kode disiapkan untuk lampiran SOP FTIK.

## 10. Pemangkasan karena tenggat (15 Jan 2027)

Kohort 60 koleksi × 45 hari, satu fold walk-forward, ablasi A0/A3/A5/A7 saja, 16 token/hari.
Rincian jadwal: TIMELINE-6W.md. Keterbatasan ini wajib ditulis eksplisit, bukan disembunyikan.

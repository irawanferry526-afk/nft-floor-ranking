# NFT Floor Price Ranking — Reproducibility Repo

Kode dan desain untuk artikel: **Cross-Collection NFT Floor Price Return Ranking Prediction
Based on Multimodal Fusion Using Convolutional Neural Network (ResNet-50) and CatBoost.**

Skripsi non-skripsi (jalur publikasi karya ilmiah) — Informatika, Fakultas Teknik dan Ilmu
Komputer, Universitas Teknokrat Indonesia.

## Pertanyaan penelitian

Apakah sinyal visual artwork menambah kemampuan model tabular dalam **memeringkat** koleksi NFT
berdasarkan return floor price 7 hari ke depan?

Pertanyaan ini dirancang bisa dijawab "tidak". Kalau sinyal visual tidak menambah apa pun, itu
temuan, bukan kegagalan.

## Ringkas metode

- Unit analisis: cross-sectional per tanggal — semua koleksi aktif diberi skor pada tanggal yang
  sama, lalu peringkatnya dibandingkan dengan return 7 hari sesudahnya
- Fitur tabular pasar di-lag ≥ 1 hari; fitur visual diambil dari embedding ResNet-50 atas token
  yang listing pada hari itu
- Evaluasi: walk-forward dengan embargo 7 hari, metrik utama Spearman rank-IC, uji Wilcoxon
  berpasangan antar-ablasi
- Detail lengkap dan tabel ablasi: [`METHOD.md`](METHOD.md)

## Sumber data

Event listing dan sale publik dari **OpenSea API v2** (Ethereum). Sesuai ketentuan OpenSea,
data ditampilkan dengan atribusi ke OpenSea.

API key tidak disimpan di repo. Buat sendiri:

```bash
curl -X POST https://api.opensea.io/api/v2/auth/keys
```

lalu simpan hasilnya sebagai `oskey.txt` di root repo (sudah masuk `.gitignore`).

## Menjalankan

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# contoh: 2 koleksi, 7 hari terakhir
python probe_floor.py "azuki,doodles-official" 7
```

Keluaran: satu CSV per koleksi di `data/`, berisi event `sale` dan `listing` beserta timestamp UTC
dan harga ETH. Skrip menahan laju ~7,5 detik per panggilan agar tidak menabrak kuota.

Catatan teknis: endpoint event menolak User-Agent bawaan `urllib` dengan `403`, jadi skrip
mengirim UA mirip curl.

## Struktur

```
probe_floor.py   penarik event (resume-aman, menulis per hari)
METHOD.md        desain metode, label, split, tabel ablasi, ukuran sampel
STATUS.md        catatan progres dan keputusan
data/            keluaran CSV (tidak di-commit)
```

## Status

Tahap uji kelayakan data. Riwayat terbukti dapat ditarik sampai Januari 2022.
Koleksi target dan jendela penuh belum dikunci.

## Lisensi

MIT — lihat [`LICENSE`](LICENSE).

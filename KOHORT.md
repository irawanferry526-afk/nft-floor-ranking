# Kohort: definisi, kriteria, dan aturan pengisian

## Apa itu kohort

Kohort adalah **daftar koleksi yang dibekukan** dan dipakai untuk semua tanggal dalam penelitian.
Daftarnya dipilih sekali, berdasarkan kriteria yang diukur pada satu tanggal acuan — bukan berdasarkan
popularitas hari ini.

Fungsinya menutup dua cacat:

1. **Cherry-picking** — tanpa daftar tetap, mudah tergoda hanya memakai koleksi yang hasilnya bagus
2. **Survivorship bias** — kalau kohort diambil dari koleksi yang masih hidup hari ini, koleksi yang
   mati di tengah jalan hilang, padahal justru itu yang menguji model

Konsekuensi yang harus diterima: koleksi mati **tetap** masuk sampai tanggal kematiannya, dan hari-hari
sesudahnya diisi NaN.

## Kriteria pemilihan (diukur pada tanggal acuan t0)

- floor ≥ 0,5 ETH pada t0
- ≥ 500 sale dalam 90 hari sebelum t0
- ≥ 300 holder unik pada t0
- kontrak ERC-721 terverifikasi, bukan ERC-1155 campuran
- bukan koleksi derivatif dari koleksi lain yang sudah terpilih (hindari duplikasi sinyal visual)

Kalau tanggal acuan digeser ke Januari 2026 (untuk jendela panjang), **kriteria diukur di Januari 2026**,
bukan hari ini. Kohort versi panjang dan versi pendek akan berbeda; catat keduanya.

## Aturan pengisian bertahap

Tenggat memaksa dua lapis:

1. **Panel utama**: 50 koleksi × 45 hari terakhir. Mulai sekarang, tanpa menunggu apa pun.
2. **Backfill**: 12 bulan ke belakang untuk subset yang sama, **hanya bila kenaikan limit turun sebelum
   4 Des**. Diurutkan dari tanggal tertua supaya cakupan parsial tetap bersambung.

Aturan pemakaian: kalau backfill belum menutup ≥120 hari sebelum 17 Des, panel 45 hari yang dipakai dan
keterbatasan ditulis. Jangan menunggu backfill sampai melewati jadwal.

## Ambang keputusan

- 6 Des: panel <60% → potong kohort ke 40
- 8 Des: data belum kering → hentikan backfill, kunci panel

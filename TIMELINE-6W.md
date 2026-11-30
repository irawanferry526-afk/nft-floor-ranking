# Rencana 6,5 minggu — target submit 30 Des, LoA pertengahan Januari

Deadline LoA: 15 Jan 2027. Review jurnal SINTA 4 umumnya butuh 4–8 minggu, jadi **submit paling
lambat 30 Desember**. Draf harus utuh 22 Desember. Data harus kering 8 Desember.

Ini bukan versi ideal. Ini versi yang masih bisa selesai.

## Pemangkasan yang dipaksa deadline

| Aspek | Rencana awal | Versi 6 minggu | Konsekuensi |
|---|---|---|---|
| Kohort | 60–80 × 365 hari | **60 × 45 hari** | tren musiman hilang, tulis di Limitations |
| Fold | 4 walk-forward | **1 fold** (latih 28 hari, uji 17, embargo 7) | klaim lebih lemah, jujur saja |
| Ablasi | A0–A7 | **A0, A3, A5, A7** | cukup untuk klaim inti |
| Gambar | 32 token/hari | **16 token/hari** | unduhan ±43 ribu, bukan 86 ribu |
| Jurnal | SINTA 2 | **SINTA 4 dalam kampus** | lebih cepat & murah |

Laju terukur dengan key permanen: ±1.800 panggilan/jam (120/menit). 50 × 365 × 13 = 237.500 panggilan ≈ **5,5 hari**.

## Jadwal harian

### Pekan 1 (30 Nov – 6 Des) — semua prasyarat, nol penulisan
- Hari ini: ACC ulang judul, formulir kenaikan limit, key permanen
- Kunci 60 koleksi (kriteria t0) → `kohort.txt`
- Jalankan penarikan penuh + snapshot `stats` harian (cron)
- Repo publik, tautan dipasang di formulir
- Pilih jurnal, baca 3 terbitan terakhir, unduh template

### Pekan 2 (7–13 Des) — data
- 8 Des: data kering. Kalau baru <50%, potong kohort ke 40
- Unduh gambar paralel, manifest + hash
- Bangun fitur tabular + lag, verifikasi tidak ada kebocoran
- Ekstrak embedding ResNet-50, simpan `.npy`

### Pekan 3 (14–20 Des) — eksperimen
- 15 Des: baseline A0 jalan
- 17 Des: semua ablasi + Wilcoxon selesai
- 18 Des: semua tabel & gambar jadi
- **Go/no-go 18 Des**: kalau A5 belum mengalahkan A0, tetap lanjut dengan kesimpulan "visual tidak menambah"

### Pekan 4 (21–27 Des) — menulis
- 22 Des: draf utuh semua bab
- 23 Des: kirim ke pembimbing, minta balik maksimal 26 Des
- Sitasi IEEE lengkap via Mendeley

### Pekan 5 (28 Des – 3 Jan) — finishing
- 27 Des: revisi pembimbing selesai
- 28 Des: cek plagiarisme ≤30%, perbaiki
- 29 Des: format template, arsip kode, pernyataan data
- **30 Des: SUBMIT**

### Pekan 6 (4–15 Jan) — mengejar LoA
- 4 Jan: konfirmasi penerimaan naskah ke editor
- 8 Jan: follow-up sopan, tawarkan revisi cepat
- Siapkan jurnal kedua; kalau ditolak, resubmit dalam 3 hari
- 15 Jan: LoA — atau bukti submit + korespondensi editor, diajukan ke kaprodi sebagai dasar penjadwalan

## Titik gagal yang harus dipantau

- **5 Des**: limit belum naik → lanjut, jangan tunggu
- **8 Des**: data <50% → potong kohort ke 40
- **18 Des**: eksperimen belum lengkap → kurangi ablasi jadi A0 vs A5 saja
- **26 Des**: pembimbing belum balas → kirim pengingat, jangan tahan submit

## Yang tidak boleh dikorbankan

- Embargo 7 hari dan lag fitur (kalau ini dilanggar, seluruh hasil rapuh)
- Pembersihan self-trade pada floor
- Pernyataan keterbatasan yang jujur soal 45 hari dan satu fold

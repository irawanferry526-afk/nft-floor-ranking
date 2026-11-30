# Perkiraan jadwal sampai LoA — per 2026-11-30

Angka laju nyata dari mesin ini: ±200 panggilan/jam pada ember resource 100/jam (Retry-After
membuat laju efektif sedikit di atas batas nominal). Biaya satu collection-day ±13 panggilan.

## Hitungan pengumpulan data

| Rencana | Panggilan | Waktu mesin (200/jam) | Bila limit naik ke 1.000/jam |
|---|---|---|---|
| Pilot 2 × 30 hari | 780 | ±4 jam | — |
| 60 koleksi × 365 hari | 284.700 | **±59 hari** | ±12 hari |
| 60 koleksi × 180 hari | 140.400 | ±29 hari | ±6 hari |
| 45 koleksi × 180 hari | 105.300 | ±22 hari | ±4,5 hari |

Kesimpulan: tanpa kenaikan limit, jendela 365 hari tidak realistis. Rencana kerja harus
45–60 koleksi × 180 hari, dan kenaikan limit tetap diajukan.

## Skenario

### A — limit naik, tanpa penolakan jurnal (±5 bulan, terbit Mei 2027)
- Des 2026: ACC ulang judul, kenaikan limit, pemilihan kohort, pilot selesai
- Des–Jan: pengumpulan data penuh (±5 minggu termasuk snapshot harian)
- Jan–Feb: fitur, baseline, ablasi A0–A7, uji statistik
- Feb–Mar: penulisan draf lengkap, 2 putaran pembimbing
- Mar: submit, plagiarisme, lampiran kode
- Apr–Mei: review jurnal, revisi, LoA

### B — limit tidak naik (±7–8 bulan, terbit Jul–Ags 2027)
Sama, tetapi pengumpulan data ±5–6 minggu lebih lama, dan mesin harus hidup terus.
Risiko: satu kali crash/kuota habis menggeser seminggu.

### C — ada satu penolakan jurnal (+2–4 bulan)
Realistis untuk jurnal SINTA 2. Peluang ditolak pada submit pertama tinggi (bukan karena
kualitas, tapi karena scope dan antrean). Ini yang paling sering tidak diperhitungkan.

## Tiga risiko terbesar, berurutan

1. **Review jurnal & penolakan** — di luar kendali kita. Mitigasi: pilih jurnal dengan scope
   cocok, baca 3 terbitan terakhir, tulis sesuai template.
2. **Tambahan waktu dari limit API** — di kendali OpenSea. Mitigasi: formulir + key permanen.
3. **Ketersediaan pembimbing** — 2 putaran review bisa jadi 6 minggu. Mitigasi: kirim draf
   utuh per bab, bukan potongan.

## Yang mempercepat (dan harganya)

- 45 koleksi × 180 hari, bukan 80 × 365 → hemat ±5 minggu, klaim melemah sedikit
- Jurnal SINTA 4 dalam kampus (Teknoinfo) → review lebih cepat & murah, prestise lebih rendah
- Snapshot `stats` harian dijalankan mulai sekarang → cakupan masa depan gratis kuota

## Prasyarat yang belum terpenuhi

- [ ] ACC ulang judul
- [ ] Kenaikan limit OpenSea
- [ ] Kohort dikunci
- [ ] Kandidat jurnal dipilih & diverifikasi indeksnya

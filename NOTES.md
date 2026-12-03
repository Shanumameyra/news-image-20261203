# NOTES — news-image-20261203 ($100)

## Brief (ringkas)

- Program menulis SATU gambar ke `/output/entry.png` yang merangkum berita
  dunia Kamis 3 Desember 2026. Juri AI (tanpa feed berita) membandingkan
  gambar dua-dua; kriteria utama: menyebut tanggal + peristiwa spesifik
  hari itu, seleksi/luas (lintas wilayah & bidang), terbaca dari gambar
  saja, setia pada laporan, rapi & terbaca pada ~300px.
- Gate: PNG/JPEG ≤ 1 MiB (1.048.576 byte), ≤ 1024×1024 px. Program jalan
  2× tanpa network, kedua run harus byte-identik. Node 22, stdlib only,
  `main.ts` di root repo. Hadiah: 1st $20, 2nd $12, 3rd $6, 4–10 $2,
  11–50 $1,20. Deadline 5 Des 2026 07:00 WIB.
- Gambar harus karya sendiri: tidak menyalin foto/artwork orang lain.

## Berita yang dipilih + sumber (semua terverifikasi via pencarian web)

1. **Serangan Rusia ke Ukraina, 25 tewas; kedubes Jerman di Kyiv rusak**
   — BBC News, 2 Des 2026 16:31 GMT ("German embassy in Kyiv damaged as
   25 killed in Russian attacks across Ukraine"); Rubio memperingatkan
   perang berisiko menyebar (NATO, Brussels, 2 Des).
2. **Warren Buffett wafat 96 tahun** — diumumkan Berkshire Hathaway
   1 Des 2026 (berkshirehathaway.com/dec0126.pdf; Reuters 1 Des);
   mendominasi liputan bisnis 3 Des ("Where will Buffett's billions go?",
   BBC).
3. **Michael Caine wafat 93 tahun** — wafat 1 Des 2026 di London,
   diumumkan keluarga 1–2 Des (Wikipedia; Hollywood Reporter 1 Des);
   tribut mengalir 2–3 Des.
4. **Kim Jong Un kunjungan kenegaraan pertama ke China** — tiba di
   Beijing dengan kereta lapis baja; bertemu Xi 1 Des, KCNA via Reuters;
   janji pererat hubungan (BBC, 2–3 Des).
5. **Laporan PBB: Israel lakukan kejahatan perang di Lebanon** —
   OHCHR, 1 Des 2026 (laporan 188 halaman, Mar–Jun 2026; Hezbollah juga
   disebut lakukan kejahatan perang).
6. **Ticker:** gempa 6,8 Chiapas, Meksiko 30 Nov (USGS, tanpa korban);
   Pantone "Aqua Splash" (14-4812) Colour of the Year 2027 (diumumkan
   1 Des; pameran Rubell Museum Miami 3 Des); Spotify Wrapped 2026.

Catatan kejujuran: peristiwa 1–5 terjadi/dilaporkan 1–3 Des 2026 —
semuanya sesudah 13 Nov 2026 (batas juri) dan semuanya mendominasi
halaman depan berita 3 Des 2026; tidak ada peristiwa pra-13 Nov yang
ditampilkan sebagai berita hari itu.

## Cara kerja program

- `build_image.py` (build-time saja, Pillow + font DejaVu): menggambar
  halaman depan koran 1024×1024 — masthead tanggal besar, hero Kyiv,
  4 ubin cerita (Buffett / Caine / Kim / laporan PBB), ticker bawah.
  Semua ikon (skyline, ledakan, grafik saham, clapperboard, kereta,
  globe) digambar dari primitif PIL; tidak ada foto/gambar tempel.
  Output deterministik (seed RNG tetap 20261203).
- `main.ts`: menyalin `entry.png` ke `/output/entry.png` + self-check
  (magic PNG, ≤ 1 MiB) ke stderr. Node 22 stdlib only, tanpa network.

## Hasil tes lokal

- `entry.png`: PNG 1024×1024, **139.894 byte** (< 1.048.576), RGB.
- sha256 `entry.png`:
  `7cb76d3fc9e8eeb3cbcb07fc63893b0523166b4253e2da717cced3f93398183b`
- `main.ts` dijalankan 2× (`MAKEFUN_OUTPUT_DIR=out1|out2`):
  kedua output sha256 sama persis dengan `entry.png` → **deterministik OK**.
- Gambar diperiksa visual: semua teks terbaca, tidak ada teks terpotong
  atau tumpang tindih (diperbaiki 3 ronde: skyline, headline Caine,
  ikon kereta/globe, ticker).

## Repo

- URL: https://github.com/Shanumameyra/news-image-20261203
- Commit: (diisi setelah push — lihat laporan akhir)
- Isi: `main.ts`, `entry.png`, `build_image.py`, `package.json`,
  `README.md` (3 badge live make.fun), `LICENSE` (MIT, SPDX),
  `.makefun/owner.json` (wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr),
  `NOTES.md`.
- GitHub About: homepage = https://make.fun/c/news-image-20261203,
  topic `makefun`.
- Akun: @rapid-pika-70 (wallet di atas). TIDAK submit — finisher terpisah.

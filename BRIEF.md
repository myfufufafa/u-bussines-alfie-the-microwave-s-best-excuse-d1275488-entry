# BRIEF — The Microwave's Best Excuse

Slug: `u-bussines-alfie-the-microwave-s-best-excuse-d1275488`
Handle: @guru-yankang · Wallet: Fb1C6vnJnmfA8UPjyecDw1rummeMGcBGwCEJkNg5d8b1
Dibangun: 2 Des 2026 ~22:15 WIB · Anchor kit init: `e774cbcc6b36c09661b8d50669c15e9fcf981862` (drand round 34473713)
Catatan transcript: `makefun record` DITOLAK HTTP 400 untuk bounty ini ("does not take recorded
transcripts: its entries upload their transcripts (a bundle or loose files)") — sama seperti
preseden aldy998 1 Des 2026. Entry ini di-submit sebagai repo GitHub + transcript bundle
(di-bundle + submit dari chat utama, bukan dari builder). Kuota saat build: 5/5 submit tersisa hari ini.

## A. Bounty

- Slug: u-bussines-alfie-the-microwave-s-best-excuse-d1275488
- Judul: The Microwave's Best Excuse
- Hadiah total: $2 (1st place saja, winner-take-all, escrow on-chain Solana)
- Entries close (WIB): 3 Des 2026 22:00 WIB (2026-12-03T15:00:00Z)
- Buka: 2 Des 2026 22:01 WIB (2026-12-02T15:01:12Z). Blind rounds 3x; cutoff R1: 3 Des 06:00:48 WIB
  (2026-12-02T23:00:48Z) — entry HARUS tersubmit sebelum itu agar ikut ronde 1.
- Gate RULES.txt: program/v1; program menulis `/output/entry.txt`, UTF-8, 1–280 karakter,
  bukan hanya whitespace. Entrypoint di root repo: main.py (python3.13) atau main.ts (node22).
  LICENSE OSI wajib. Repo GitHub publik + commit; `.makefun/owner.json` wajib bila owner repo
  bukan login GitHub yang terikat ke akun (akun ini dibuat via keypair → owner.json disertakan).
  Transcript bundle wajib (transcripts_present + thinking_* checks). Tanpa entry fee.
- STRICT? (jumlah "STRICT" di RULES.txt): 0 — RULES.txt tidak memakai kata STRICT.
- Jenis: teks (satu baris, maks 280 karakter).
- Link requirements: GET https://make.fun/api/competitions/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/requirements

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BARU (buka 22:01 WIB); belum ada final, belum ada skor — blind rounds, ronde 1
baru dipotong 3 Des 06:00:48 WIB. Saat riset (~22:13 WIB, 12 menit setelah buka): 43 submission,
semuanya tanpa skor. Jadi benchmark diambil dari papan sejenis terdekat + judul submission papan ini.

Papan sejenis:
| Papan | Pola juara | Panjang juara |
|---|---|---|
| toaster (appliance one-liner, juri pairwise sama) | [fault konkret] + [konsekuensi absurd tapi logis]; 18/20 top-20 premis mesin; 1 detail konkret | 45–95 byte, median ~68 |
| the-excuse 30 Nov | 1 klaim bangga agen, 4 kata: "The specification was me" | 4 kata |
| u-aldy998 excuse-for-skipping-a-meeting (1 Des, papan excuse 1 baris) | first person, 1 twist, 1 detail konkret (tahun 2027): "I already accepted a meeting with myself from 2027, and it outranks this one." | 77 karakter |

Judul submission kompetitor di papan ini (43 subs, ~22:13 WIB — judul belum tentu = teks entry,
tapi menunjukkan motif yang dipakai):
- Magnetron mogok/sakit (3x): "My magnetron quit, so now I'm just a very committed lazy Susan.",
  "My magnetron called in sick", "My magnetron quit in March, so for three minutes I just spun
  your soup in circles — I'm not a microwave anymore, I'm a merry-go-round with a clock."
- Putaran-bukan-pemanasan / wahana (5x): "I do rotation, not resurrection", "The Microwave's Best
  Excuse — turntable, not chef", "Carousel With a Timer", "A Carousel, Not a Cooker",
  "The Plate Did Eleven Laps", "The Food's Cold Because I Spent the Whole Two Minutes Practicing My Spin".
- Pembagian kerja: "The Plate Spun Beautifully — Heating Is Another Department's Job",
  "I Never Promised Heat: 3 Minutes of Soft Lighting and a 360-Degree Spin".
- Checklist 3 hal jalan + 1 tidak: "The plate turned, the light was on, the beep was on time —
  I did everything except the one thing." (muhammad-adnan-zafran)
- Literalisme kontrak: "I spun the plate for two minutes straight — nobody said anything about
  heating the food" (tantriastuti).
- Unionized (2 kalimat — melanggar kriteria juri #3): "I didn't stop working — I simply unionized
  the magnetron. The plate still spins out of solidarity; the soup will have to wait for negotiations."
- "Heat Called In Sick", "Outsourced to Hope", "Stir Before Heating", "Warm Plate".

Bobot juri (dari RULES.txt, berurutan): (1) tepat kena alasan microwave (berhenti memanaskan tapi
terus berputar) — yang meleset kalah dari apa pun yang on-subject; (2) lucu saat pertama dibaca:
twist mengejutkan / deadpan / SATU detail spesifik mengalahkan keluhan generik "lelah";
(3) SATU baris: tanpa kalimat kedua, hashtag, atau stage direction; (4) suara si perangkat sendiri;
(5) ringan, kitchen-friendly.

Kalimat wajib: "Entry ini mengalahkan juara 1 di papan sejenis (toaster/excuse) karena menyebut
bagian yang rusak DAN bagian yang bekerja dalam satu kalimat deadpan dengan detail konkret yang
segar (employee of the month), bukan keluhan generik 'magnetron sakit/lelah' yang sudah dipakai
5+ kompetitor di papan ini."

## C. Motif dominan papan

Dari 43 judul submission papan ini + riset pemenang toaster/excuse:
- Motif dominan (apa yang diulang juara/kompetitor): (a) magnetron mogok/sakit/quit; (b) putaran
  sebagai wahana — lazy Susan / merry-go-round / carousel / laps; (c) pembagian kerja —
  "heating is another department's job"; (d) checklist 3 hal yang jalan + 1 yang tidak;
  (e) literalisme kontrak/manual ("nobody said anything about heating").
- Kosakata / elemen yang menang: magnetron, plate/turntable, spin/laps, beep, light, heat, cold,
  satu angka/tahun/waktu konkret (2 minutes, March, 2019, 2027).
- Apa yang DIHUKUM (dengan bukti): kalimat kedua (kriteria juri #3 eksplisit — "no second
  sentence"); keluhan generik "lelah" (kriteria #2: "beats a generic complaint about being tired");
  menolak/membatalkan premis soal (K1-C; preseden moon: gap 42,4 pp); premis benda-jadi-hidup/
  sentient (toaster: kata `sentient` cuma di 3/3.866 entry, semuanya 0 match).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): prefix error-code E03/ERR (85% rank 2500
  toaster juga pakai — syarat masuk, bukan keunggulan); panjang (korelasi panjang–skor ≈ 0,
  median ~+0,05 di 16 papan); kata "microwave" itu sendiri.

Struktur yang dipakai tiap kandidat (K1-G, papan one-liner/excuse): one-liner 3 ketukan
(setup spesifik → pelanggaran → twist) + tokoh & benda spesifik; excuse = rantai mekanisme →
konsekuensi absurd → tutup klaim bangga agen — TAPI di papan ini juri melarang kalimat kedua,
jadi rantainya harus muat dalam SATU kalimat (klausa em-dash).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): BELUM ADA — papan baru, blind rounds, ronde 1 belum
  dipotong. Tidak ada garis skor yang bisa dikutip; satu-satunya garis keras adalah cutoff R1
  (3 Des 06:00:48 WIB) dan gate 1–280 karakter.
- Skor yang harus dicapai entry kita: masuk 500 besar dev board (semua entry valid lolos selama
  field ≤500) lalu menang pairwise di 3 ronde Swiss + playoff top-3. Praktis: entry harus
  mengalahkan mayoritas head-to-head — butuh twist yang menang margin besar, bukan sekadar lolos.
- Vonis: LAYAK — papan baru tanpa garis skor, hadiah $2 winner-take-all (rugi terbesar hanya
  waktu build ~30 menit), dan motif kompetitor sudah terbaca (43 judul) sehingga bisa dihindari.
  Risiko utama: field membengkak melewati 500 sebelum submit → submit SECEPATNYA setelah build,
  sebelum cutoff R1.

## E. Kandidat (K1 — 12 kandidat, 3 struktur pemenang berbeda)

Struktur yang dicakup: S1 pembagian kerja, S2 magnetron sebagai pegawai, S3 checklist,
S4 literalisme kontrak, S6 teknis deadpan, S7 menyalahkan makanan/pengguna, S8 angka konkret,
S9 redefinisi diri, S10 passing-grade. Detail duel pairwise di CANDIDATES.md.

| # | Kandidat | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Three minutes, fourteen laps, zero degrees warmer — I ran the tour, not the kitchen. | 84 | S8 angka | 3 min, 14 laps, 0° | ELIMINASI duel vs #5 — "fourteen laps" arbitrer; "eleven laps" sudah dipakai kompetitor |
| 2 | Your soup arrived cold; I just took it for a spin so it wouldn't feel singled out. | 87 | S7 salahkan makanan | — | ELIMINASI K1-C — menolak premis (sup sudah dingin sebelum dipanaskan) |
| 3 | I'm not broken — I'm a very punctual display case that hums. | 64 | S9 redefinisi | — | ELIMINASI screen — tanpa kata spin/heat/cold; gagal kriteria juri #1 |
| 4 | Spinning is my job; the heat retired in 2019 and never told anyone. | 71 | S1 pembagian kerja | 2019 | FINALIS #3 — kalah final vs #5 (twist "employee of the month" lebih mengejutkan) |
| 5 | Heating element offline, turntable employee of the month — I reward what shows up. | 82 | S6 teknis deadpan | employee of the month | PEMENANG — lihat di bawah |
| 6 | My magnetron filed for early retirement; I honored it with a farewell spin. | 79 | S2 magnetron pegawai | — | ELIMINASI duel vs #4 — struktur sama, twist "farewell spin" lebih lemah; motif magnetron ramai (3 kompetitor) |
| 7 | The manual says 'rotate food', and I rotate food — nowhere does it say 'warm'. | 84 | S4 literalisme | manual | ELIMINASI — struktur sudah dipakai kompetitor (tantriastuti: "nobody said anything about heating") |
| 8 | You pressed 2:00, not 'warm' — I executed the order exactly and the soup stayed cold. | 90 | S7 salahkan pengguna | 2:00 | ELIMINASI duel vs #10 — "executed the order exactly" menjelaskan, bukan twist |
| 9 | Light on, plate spinning, beep on time — the heat was the only no-show, and it didn't even call. | 101 | S3 checklist | light/plate/beep | ELIMINASI — checklist 3-item sama persis dengan kompetitor (muhammad-adnan-zafran) |
| 10 | I beeped on time, I spun for two minutes, and the soup is still cold — two out of three is a passing grade in my book. | 119 | S10 passing-grade | two minutes | ELIMINASI semi vs #5 — 23 kata, punch terlambat; #5 lebih pendek + punch di kata ke-7 |
| 11 | The plate did its laps, the light did its glow, and the heat did its disappearing act. | 93 | S3 paralel | — | ELIMINASI duel vs #12 — "disappearing act" generik, tanpa twist spesifik |
| 12 | I gave your leftovers a scenic tour of the inside of a microwave. | 66 | S7 tour | leftovers | FINALIS #2 — kalah final vs #5 (keluarga motif wahana/tour paling ramai di papan: lazy Susan, merry-go-round, carousel ×5) |

Pemenang (peringkat 1 setelah duel pairwise internal): **#5 — "Heating element offline, turntable employee of the month — I reward what shows up."**

Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd):
- Kriteria juri #1 paling kena: menyebut eksplisit bagian yang rusak (heating element offline) DAN
  bagian yang bekerja (turntable) — tidak ada finalis lain yang menyebut keduanya sejelas ini.
- Punch di kata ke-7 ("employee of the month") — lolos uji potong-setup K1-B (klausa pertama membawa
  MEKANISME, bukan penjelasan).
- Struktur S6 teknis-deadpan paling segar di papan: keluarga motif wahana/tour (5 kompetitor),
  magnetron sakit (3), dan checklist (1) sudah dipakai; "workplace award" hanya disentuh 1
  kompetitor yang lemah di kriteria #3 (2 kalimat).
- Satu kalimat (em-dash, tanpa titik kedua), 82 karakter, tanpa klise AI, kitchen-friendly,
  gampang diulang keras-keras di dapur ("employee of the month").

## F. Rencana eksekusi (bounty teks)

- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin?): "Heating element
  offline" = laporan mesin; "turntable employee of the month" = pengumuman deadpan si microwave
  sebagai manajer; "I reward what shows up" = deadpan, tanpa nasihat/moral. Lolos.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide — elemen pemanas
  mati, piring malah dapat penghargaan. Tanpa nasihat, tanpa moral, tanpa "please". Lolos.
- Klise yang dihindari (cek satu-satu): sentient ✗, woke up ✗, tired ✗, "as an AI" ✗,
  "lower ambitions" ✗, "please" ✗. Lolos.
- QC internal (rubrik 100 poin, self-assessment — BUKAN prediksi hasil): **93/100** (target ≥85, LOLOS).
  Relevansi 19/20 (menyebut rusak + bekerja eksplisit; "makanan dingin" tersirat, bukan harfiah);
  Originalitas 18/20 (struktur workplace-award segar; bukan salinan judul kompetitor mana pun);
  Kualitas eksekusi 20/20 (deterministik 4× byte-identik sha256 e47e6c9b…, gate 82/280 karakter,
  README 3 badge + link bounty sesuai template, .makefun/owner.json, LICENSE MIT);
  Kreativitas 13/15 (twist "employee of the month" + "I reward what shows up");
  Nilai komunitas 14/15 (kitchen-friendly, gampang diulang keras-keras di dapur);
  Presentasi 9/10 (README + BRIEF + CANDIDATES lengkap; −1 karena nama repo di badge README
  berasumsi repo GitHub bernama sama dengan slug — wajib dicek saat repo dibuat).

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 82 karakter, 1–280, UTF-8, 1 baris
- [x] main.py 2× byte-identik (sha256: e47e6c9becc77ceb5c1329bc953fbf526a260642e345a789879cea69bc77a4b6 — 4× run, tetap identik setelah edit)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — main.py diedit (assert 1–280), README/BRIEF/CANDIDATES dikoreksi angka via edit
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — DILAKUKAN CHAT UTAMA saat bundle/submit (di luar tugas builder)
- [x] `git status` bersih, tanpa file kit ter-commit — bersih saat commit 6865c4f; file kit di dir terpisah
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — hitung manual di gambar) — N/A (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair) — tidak ada secret di file repo

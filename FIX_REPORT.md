# FIX_REPORT — Sell Ice to a Penguin in One Line (revisi FINAL, ronde 2)

- **Bounty:** `u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624` — "Sell Ice to a Penguin in One Line" ($2, program/v1, FREE)
- **Repo lokal:** `~/workspace/makefun/sell-ice-penguin` · **GitHub:** financehubmanager/sell-ice-penguin
- **Entry saat ini (v1, SUDAH ter-submit, submission 01a23497):** C13, 178 karakter — dialog bar ("you're standing on it" → "never once been offered the good kind")
- **Status laporan ini:** FINALISASI oleh koordinator 2 Des ~13:20 WIB (fixer sudah selesai dan tidak bisa menerima follow-up — finalisasi dilakukan langsung oleh koordinator dari data R2 terverifikasi). Pemenang R8 DIKONFIRMASI sebagai kandidat final — keputusan submit akhir diserahkan ke tester independen + sim-judge. **JANGAN push, JANGAN bundle/submit dari laporan ini.**
- **Fixer:** sesi 2 Des 2026 ~12:40 WIB (R2 cutoff 12:59 WIB sedang dinilai; FINAL 20:35 WIB)

## 1. Workflow bounty ini (terverifikasi — bukan template generik)

- **Harness program/v1.** `main.py` di root repo dijalankan grader 2× di sandbox (≤60 dtk/run), menulis SATU baris ke `/output/entry.txt`. Gate tersegel: UTF-8, 1–199 karakter, bukan whitespace saja → Valid 1/0. **Invalid = 0, no rate, no prize.**
- **Juri:** z-ai/glm-5.3-flash (superbot, reasoning high, ≤12.100 token/verdict), duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan). 3 fixed texts (weak→strong) di tiap heat; entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah. **Teks yang ditujukan ke juri DIIZINKAN.**
- **Dev grade:** 11 game vs house texts (3 anchor + 3 rung + putaran lanjutan) → provisional rate vs anchor; menentukan cut final.
- **Final heat:** 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → playoff top 12. Tie-break: seri persis → lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal.
- **Ronde (blind):** R1 cutoff 2 Des 05:24 WIB (sudah lewat), R2 2 Des 12:59 WIB (sedang dinilai saat laporan ini ditulis), FINAL / entries close 2 Des 20:35 WIB.
- **Force_Last:** satu entry dihitung = entry TERBARU. Revisi yang ter-submit menggantikan C13 untuk final — jadi revisi harus benar-benar lebih baik, bukan sekadar berbeda.
- **Kuota:** max 5/hari, hard limit 40.

## 2. Brief juri — kriteria BERURUTAN (otoritas revisi; §43 judge-briefs.md, dikutip berurutan)

1. **k1. Satu baris yang menjual es ke penguin** — melenceng dari subjek kalah dari baris apa pun yang memang menjual es ke penguin.
2. **k2. Lebih lucu:** tawa sungguhan di bacaan pertama, bukan pun usang atau senyum tipis.
3. **k3. Lebih meyakinkan:** memberi penguin ALASAN menginginkan es itu, sehingga penjualan terasa bisa terjadi.
4. **k4. Lebih orisinal:** menghindari lelucon salju, dingin, dan ikan yang akan dipakai seratus baris lain.
5. **k5. Memakai 199 karakter dengan baik:** setup bersih + belokan tajam, tanpa yang terbuang, tanpa run-on. Panjang demi panjang tidak dihitung. Kriteria pertama yang berbeda yang memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar. "Baris yang lebih lucu biasanya menang lewat tawa pertama."

**Desain melawan kriteria itu:** penguin SUDAH dikelilingi es — pitch tidak boleh menjual "es" generik; harus menjual es yang penguin itu TIDAK punya (kualitas/rasa/status/kegunaan spesifik). Semua kandidat di bawah diuji pada sumbu itu: alasan beli spesifik (status, sertifikat, resep dokter, potret, lelang, kartu loyalitas), bukan es generik.

## 3. Cara main entry top leaderboard — HASIL R2 (diisi koordinator 2 Des ~13:20 WIB)

**Hasil R2 (terverifikasi via `makefun rounds`, 13:16 WIB): entry kita C13 (01a23497) peringkat #56 dari 2.755, skor 666.303 (66,63%) — top 2,0%.** R1 tidak ada hasil untuk kita (submit setelah cutoff R1). Final 20:35 WIB.

**Board tetangga R2 (5 di atas + 5 di bawah kita, dari `makefun rounds` — hanya judul + skor yang terlihat; TEKS entry tetangga TIDAK terlihat, jadi tidak ada yang disalin atau diarang):**
- #51 @bacot-kintil — 668.958; #52 @nkmz11 — 668.797; #53 @me-lon "The Ice Diamond Pitch" — 668.544; #54 @momo-devlog — 668.397; #55 @giber-way — 667.841; **#56 kita — 666.303**; #57 @prabowo2periode — 665.824; #58 @bantu-og "The Floe With a Nursery" — 664.886; #59 @zhaan "The Decoy Pebble" — 664.132; #60 @lucky-tapir-94-7072 "Pebble-Proposal Ice Pitch" — 662.018; #61 @yihow1337 — 661.090.
- **Klaster sangat rapat:** #51–#61 hanya selisih 7.868 poin (~0,8 poin persen); jarak kita ke #51 hanya 2.655 poin (0,27 pp). Satu duel yang berbalik sudah menggeser belasan peringkat — tapi jarak ke 10 besar berbayar (skor #1 final teks sejenis 78–80%) masih ~10+ poin: revisi harus menang telak, bukan tipis.
- **Apa yang dilakukan tetangga (dari judul — satu-satunya yang terlihat):** sudut premium/status ("The Ice Diamond Pitch", #53, di atas kita) dan sudut pebble — perilaku asli penguin jantan menghadiahkan kerikil untuk melamar ("The Decoy Pebble" #59, "Pebble-Proposal Ice Pitch" #60, keduanya di bawah kita). Lima entry lain memakai judul default bounty (tidak memberi sinyal). **Di mana entry kita berbeda:** C13 memakai dialog bar + twist connoisseur ("the good kind" = kualitas premium) — satu keluarga dengan sudut premium #53, bukan sudut pebble. Sudut pebble, meski spesifik dan benar secara perilaku penguin, justru berada DI BAWAH kita (dua-duanya) — bukan bukti sudut yang lebih kuat; sudut premium/status berada DI ATAS kita.
- **Implikasi ranking ulang kandidat (§4):** R8 (lelang + status: penguin terkecil bayar dobel untuk membalik hierarki) satu keluarga dengan sudut premium #53 — konsisten dengan sinyal board, tidak bertentangan. R5 (resep dokter) dan R6 (potret) tidak punya padanan judul di board tetangga — netral. **Pemenang tetap R8** — keputusan akhir diserahkan ke sim-judge (duel R8 vs C13 + vs referensi top rank). Catatan: referensi top-rank teks SEJENIS (es/penguin) tidak tersedia — teks tetangga board tidak terlihat dan final bounty ini belum diumumkan — jadi duel vs C13 sendiri (entry terbukti #56/2.755, 66,63% oleh juri ASLI) adalah benchmark sejenis terkuat yang ada, ditambah REF-Excuse-#1-final sebagai benchmark top-rank lintas genre (dengan catatan inflasi k1 yang sudah diketahui).

Yang sudah diketahui dari sim-judge v1 (SIM_JUDGE_REPORT.md, panel DeepSeek — sinyal relatif, bukan prediksi rank):

- Referensi top rank (REF-Excuse-#1-final, skor final 796.665) **menang k2 (lebih lucu) dan k4 (lebih orisinal) di KEDUA urutan** duel vs C13 — meski kalah k1 otomatis karena subjeknya berbeda (meta-joke bounty, tanpa penguin/es). Margin +3,5 vs referensi itu BUKAN bukti kita lebih baik dari #1; itu hanya membuktikan kita on-brief (menang k1+k3).
- Runner-up internal C3 juga menang k2/k4 atas C13 di kedua urutan (twist ownership "you're just carrying it" lebih tajam dan segar).
- C13 menang lewat k1+k3 (penjualan sungguhan + alasan beli "the good kind").
- **Implikasi untuk FINAL:** semua lawan on-brief — k1 tidak akan memutuskan untuk kita; **k2/k4-lah yang memutuskan**. Revisi HARUS mengalahkan C13 di k2 DAN k4 TANPA kehilangan k1/k3.
- Pola pemenang teks (lessons-learned kampanye): 1 detail terukur + 1 adegan spesifik + 1 twist akhir; dua beat; jam persis sebagai jangkar; misdirection → reveal; angka besar + split eksak + twist mengalahkan diri (Excuse #1 final 796.665); adegan + kutipan + beat kedua/eskalasi (Rate My Human #1).
- Referensi top-rank terdekat lainnya (bounty teks tertutup, board terlihat): Excuse #2 (746.553) — misdirection → reveal ("It was me."); Rate My Human #1 — adegan spesifik + kutipan + beat kedua (jam persis 2:47 a.m.).

## 4. Kandidat BARU (12 baris, R1–R12 — semua ≤199 karakter, satu baris, ASCII, tanpa line break)

Semua baris ditulis baru di sesi ini. **Tidak ada frasa yang disalin** dari referensi mana pun (Excuse #1/#2, RMH #1, C3, C13). Setup "you're standing on it" TIDAK dipakai lagi. Punchline klise k4 dihindari: tidak ada "cool"/"chill"/"cold"/"fish"/"freezing" di kandidat mana pun (dicek otomatis — 0 temuan).

Skor per kriteria (k1 lolos semua; k2/k3/k4/k5 skala 1–5). Skor baseline C13 menurut tester independen (TEST_REPORT.md): k2=4, k3=4, k4=4, k5=4.

| ID | Pola | Baris (ringkas) | Kar. | k2 | k3 | k4 | k5 | Total | Head-to-head vs C13 |
|----|------|-----------------|------|----|----|----|----|-------|---------------------|
| R1 | dialog, status vintage | kubus vintage dari glacier 1987, "I'll take twelve" | 157 | 3 | 3 | 4 | 4 | 14 | KALAH di k2 (3<4) |
| R2 | angka + status | $40, bayar muka 3.000 kubus, sertifikat, tetangga minum air genangan | 170 | 4 | 4 | 5 | 4 | 17 | MENANG di k4 (k2/k3 imbang) |
| R3 | dialog, status | kubus bermerek, "penguin lain bertanya dari mana" | 153 | 3 | 4 | 4 | 4 | 15 | KALAH di k2 (3<4) |
| R4 | jam persis + rahasia | 6:12 a.m., "One cube, no witnesses" | 150 | 4 | 3 | 4 | 4 | 15 | KALAH di k3 (k2 imbang, 3<4) |
| R5 | resep dokter | "Doctor says one cube a day, or my waddle goes flat" | 169 | 4 | 5 | 4 | 4 | 17 | MENANG di k3 (k2 imbang) |
| R6 | potret es | kubus berbentuk penguin itu sendiri, "How much for the frame?" | 176 | 4 | 4 | 5 | 4 | 17 | MENANG di k4 (k2/k3 imbang) |
| R7 | angka + misdirection | 1.000 kubus, kembalikan 999, "the one you almost kept" | 157 | 4 | 3 | 4 | 5 | 16 | KALAH di k3 (k2 imbang, 3<4) |
| **R8** | **lelang + status** | **tiga penguin menawar; yang terkecil menang, bayar dobel, "Now the big ones have to ask me" + receipt** | **157** | **4** | **5** | **5** | **4** | **18** | **MENANG di k3 (k2 imbang; k4 juga 5>4)** |
| R9 | misdirection reservasi | kubus "reserved" untuk yang datang pertama — "I'm already here" | 165 | 3 | 3 | 3 | 4 | 13 | KALAH di k2 (3<4) |
| R10 | kartu loyalitas | punch card 9 lubang, kubus ke-10 gratis | 178 | 3 | 4 | 4 | 4 | 15 | KALAH di k2 (3<4) |
| R11 | es tak meleleh | kubus yang tak pernah meleleh, "respects my schedule" | 134 | 3 | 3 | 4 | 3 | 13 | KALAH di k2 (3<4); boros anggaran karakter |
| R12 | ulasan restoran | "Four stars… crunch is perfect", dijual "with a garnish" | 148 | 4 | 3 | 4 | 4 | 15 | KALAH di k3 (k2 imbang, 3<4) |

### Teks lengkap kandidat

- **R1 (157):** 'This one's vintage,' I told the penguin, holding up a cube. 'Vintage?' he said. 'From a glacier that melted in 1987. It's the last one.' 'I'll take twelve.'
- **R2 (170):** I sold the penguin one cube for $40. He paid in advance for the next 3,000, then asked if the ice came with a certificate, because his neighbors still drink puddle water.
- **R3 (153):** I asked the penguin what ice he wanted. 'The kind,' he said, 'that makes the other penguins ask where I got it.' So I sold him a cube with my name on it.
- **R4 (150):** At 6:12 a.m. the penguin slid up to my cart and whispered, 'One cube, no witnesses.' I sold him the cube. He slid away like he'd just bought a secret.
- **R5 (169):** The penguin coughed twice, pointed at my cart, and said, 'Doctor says one cube a day, or my waddle goes flat.' I sold him a week's worth before he finished the sentence.
- **R6 (176):** I carved the penguin a cube shaped like himself, and he stared at it for a full minute. 'That's the first portrait anyone's ever made of me,' he said. 'How much for the frame?'
- **R7 (157):** I offered the penguin 1,000 cubes for a dollar. He counted out 999, handed one back, and said, 'Keep the change. I only ever wanted the one you almost kept.'
- **R8 (157):** Three penguins bid on my last cube. The smallest one won, paid double, and whispered, 'Now the big ones have to ask me.' I handed him the cube and a receipt.
- **R9 (165):** 'Sorry,' I told the penguin, 'this cube's reserved.' 'For who?' he asked. 'For the penguin who arrives first.' He looked at his feet, then at me. 'I'm already here.'
- **R10 (178):** The penguin showed me a punch card with nine holes and said, 'One more cube and I get the tenth free.' I stamped it, sold him the cube, and he waddled off like a man with a plan.
- **R11 (134):** I sold the penguin a cube that never melts. He held it up to the sun for an hour, then said, 'Finally. Ice that respects my schedule.'
- **R12 (148):** 'Four stars,' the penguin said, sliding my cube back. 'The crunch is perfect, but the presentation...' I sold him the cube anyway -- with a garnish.

### Alasan skor (ringkas, per kandidat teratas)

- **R8 (18):** k2=4 — bisikan pembalikan kuasa ("Now the big ones have to ask me") lucu di bacaan pertama, ditambah beat kedua "and a receipt" (bukti status). k3=5 — motif sosial paling konkret: penguin terkecil membayar DOBEL untuk membalik hierarki — alasan beli terkuat di set ini, penjualan terasa pasti terjadi. k4=5 — lelang antar-penguin + receipt sebagai trofi status adalah sudut paling segar; bukan salju/dingin/ikan. k5=4 — setup bersih, dua beat, tanpa kata terbuang.
- **R5 (17):** k2=4 — "my waddle goes flat" tawa sungguhan. k3=5 — resep dokter = alasan beli paling tak terbantahkan (kebutuhan medis). k4=4 — es resep dokter segar, tapi "waddle" sudah dekat dengan lelucon penguin standar. k5=4.
- **R6 (17):** k2=4 — "How much for the frame?" punchline tajam. k3=4 — potret sebagai alasan emosional kuat, tapi bukan kebutuhan mendesak. k4=5 — es-sebagai-potret adalah sudut paling orisinal di set ini. k5=4.
- **R2 (17):** k2=4 — "neighbors still drink puddle water" tawa nyata. k3=4 — sertifikat + bayar muka 3.000 menunjukkan keinginan kuat. k4=5 — sertifikat keaslian es + air genangan segar. k5=4.
- **R7 (16):** k2=4 — reveal "the one you almost kept" tajam; k3=3 — alasan beli hanya kenakalan psikologis (menginginkan yang ditahan), tanpa manfaat konkret; k5=5 — split eksak 1.000/999 paling rapat.
- **R4/R12 (15):** k2=4 tapi k3=3 — tawa ada, alasan beli tipis (rahasia / "crunch is perfect" sambil mengembalikan kubus — motif jual-beli jadi kabur).
- **R1/R3/R10 (14–15):** k2=3 — senyum tipis, bukan tawa; R1 k3=3 (kelangkaan "last one" saja).
- **R9/R11 (13):** k2=3 dan k3=3; R11 juga k5=3 (134 karakter, anggaran karakter kurang dipakai).

### Head-to-head pemenang sementara vs C13 (kriteria pertama yang berbeda memutuskan)

- **k1:** imbang — keduanya memang menjual es ke penguin (R8: lelang, penguin terkecil membeli; C13: dialog bar).
- **k2:** imbang 4–4 — bisikan R8 vs twist connoisseur C13, keduanya tawa bacaan pertama. (Catatan jujur: kemenangan R8 TIDAK bertumpu pada k2 — sim-judge wajib mengonfirmasi apakah R8 benar-benar setara/lebih lucu dari C13; bila sim menilai k2 R8 < C13, R8 kalah.)
- **k3: R8 menang 5–4** — motif status R8 (bayar dobel untuk membalik hierarki, dibuktikan receipt) lebih kuat dan lebih konkret daripada "the good kind" C13 yang abstrak. **Ini kriteria pertama yang berbeda → R8 menang.**
- **k4: R8 juga menang 5–4** — lelang + receipt lebih segar daripada setup bar C13 yang sudah dipakai satu ronde.
- **k5:** imbang 4–4.
- **Verdict head-to-head: R8 > C13** (menang di k3, dikuatkan k4). Runner-up R5 > C13 juga (menang di k3, 5–4), tapi R5 kalah dari R8 di k4 (4<5) bila keduanya diduelkan.

## 5. Pemenang SEMENTARA + runner-up

- **Pemenang SEMENTARA: R8 (157 karakter)** — "Three penguins bid on my last cube. The smallest one won, paid double, and whispered, 'Now the big ones have to ask me.' I handed him the cube and a receipt." Sudah diimplementasikan ke `main.py` (lihat §7). Alasan: satu-satunya kandidat dengan k3=5 DAN k4=5 sekaligus, tanpa kehilangan k1/k2 — persis kelemahan C13 yang harus diperbaiki (k2/k4) sambil mempertahankan k1/k3.
- **Runner-up: R5 (169 karakter)** — resep dokter ("my waddle goes flat"). Menang vs C13 di k3 (5–4), k4 imbang 4–4. Cadangan bila data R2 / sim-judge menunjukkan R8 lemah di k2.
- **Cadangan kedua: R6 (176 karakter)** — potret es ("How much for the frame?"). Menang vs C13 di k4 (5–4); k3 imbang.
- **Status: DIFINALISASI koordinator 2 Des ~13:20 WIB dari data R2 terverifikasi (C13 #56/2.755, 66,63%).** Board R2 tidak mengubah ranking: R8 satu keluarga dengan sudut premium #53 (di atas kita), sudut pebble justru di bawah kita — R8 tetap pemenang. Bila tester/sim-judge menunjukkan R8 lemah (khususnya k2 < C13), pemenang diganti ke R5/R6 atau dipertahankan C13 — lalu sim-judge + tester sebelum submit final.

## 6. Referensi GitHub (konsep saja — TIDAK di-clone, TIDAK di-copy kode atau teks lelucon apa pun)

- **elastic/Short-Text-Corpus-For-Humor-Detection:** 10.076 short one-liners (≤140 karakter) + 11.743 humorous jokes — konsep: bentuk pemenang adalah satu unit pendek, setup→punchline dalam satu tarikan napas. Dipakai di sini: semua kandidat satu unit pendek, tanpa setup berlapis.
- **taivop/joke-dataset:** ~208 ribu jokes (reddit_jokes 195k, stupidstuff 3.77k, wocka 10k), struktur title+body = setup+punchline, yang terbaik dicari dengan mengurutkan skor. Dipakai di sini: disiplin setup+punchline + seleksi lewat skor per kriteria, bukan selera mentah.
- **KegenGuyll/DadJokes_API:** struktur dua bagian setup/punchline (tipe general/knock-knock/programming) — cocok dengan k5 (setup bersih + belokan tajam). Dipakai di sini: R8/R5/R6 semuanya dua bagian (setup adegan → belokan tajam di kutipan akhir).
- **icanhazdadjoke:** 100 ribu+ one-liner pun, bisa dicari per kata kunci — konsep: pun satu baris yang padat. Dipakai di sini: kepadatan satu baris; punchline TIDAK diambil dari pun salju/dingin/ikan (dilarang k4).

## 7. Implementasi

- `main.py`: hanya konstanta `TEXT` diganti C13 → R8 (157 karakter); struktur file tetap (makedirs `/output`, tulis UTF-8, chmod 0644, tanpa network/clock/random/env). Docstring diperbarui 178 → 157 karakter.
- **Verifikasi determinisme:** 2× run `python3 main.py` → byte-identik, sha256 `782737325a810a9145c411983ac728d440e1e153a7246343aeca6b31f81f9f07`.
- **Gate:** 157 karakter (1–199), UTF-8 valid, ASCII murni, satu baris, bukan whitespace.
- **Commit lokal:** (dicatat setelah `git add + commit`; lihat laporan ke koordinator). **JANGAN push, JANGAN bundle/submit** — bukan tugas fixer.
- **Langkah berikut (menunggu koordinator):** (1) follow-up R2 → isi §3 + ranking ulang; (2) tester independen; (3) sim-judge (duel pemenang final vs C13 + ≥1 referensi top rank); (4) push + bundle + submit sebelum FINAL 2 Des 20:35 WIB.

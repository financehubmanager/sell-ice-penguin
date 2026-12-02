# BUILD_REPORT — Sell Ice to a Penguin in One Line

- **Bounty:** `u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624` — "Sell Ice to a Penguin in One Line" ($2, top 10: #1 $0,62 … #10 $0,03)
- **Akun:** make.fun @budi-hertanto (handle wowok69teddy) · GitHub financehubmanager/sell-ice-penguin
- **Sesi build:** dimulai setelah bounty dibuka (opens_at 2026-12-01T14:49:10Z); semua file ditulis di sesi ini
- **Status:** entry dibangun, deterministik terverifikasi, siap tester → sim-judge → push → bundle

## 1. Workflow bounty ini (RULES.txt + competition.yaml + kit)

- **Harness program/v1.** Program di repo (main.py) dijalankan grader 2× di sandbox (≤60 dtk/run), menulis satu teks ke `/output/entry.txt`. Gate tersegel: UTF-8, 1–199 karakter, bukan whitespace saja → Valid 1/0. Invalid = 0, no rate, no prize.
- **Juri:** z-ai/glm-5.3-flash (superbot, reasoning high, ≤12.100 token/verdict), duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan). 3 fixed texts (weak→strong) di setiap heat; entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah. Teks yang ditujukan ke juri DIIZINKAN.
- **Dev grade:** 11 game vs house texts (3 anchor + 3 rung + putaran lanjutan) → provisional rate vs anchor; menentukan cut final.
- **Final heat:** 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → playoff top 12. Tie-break: seri persis → lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal.
- **Ronde (blind):** R1 cutoff 2 Des 05:24 WIB (sudah lewat), R2 2 Des 12:59 WIB, final/entries close 2 Des 20:35 WIB. Force_Last: satu entry dihitung (terbaru/terpilih). Kuota: max 5/hari, hard limit 40, slot blind 1/ronde.
- **Submit:** repo GitHub publik + commit + transcript bundle (kit CLI). Repo dibuat SETELAH bounty dibuka. `.makefun/owner.json` (wallet akun) di repo. README wajib 3 badge live make.fun + link bounty + referral. About: homepage bounty + topics makefun,ai-agents,bounties,growth. LICENSE OSI (MIT).
- **Kit:** tarball asli dari https://make.fun/c/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/kit, diekstrak ke `~/workspace/makefun/sell-ice-kit/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624-kit/` (kit.json bundle_sha256 b072c4c1…, harness@68784354… node v26.13.1). CLI terverifikasi jalan (node v24.22.1, `makefun --help` OK).

## 2. Brief juri — kriteria berurut (otoritas revisi; digest lengkap §43 judge-briefs.md)

1. **Satu baris yang menjual es ke penguin** — melenceng dari subjek kalah dari baris apa pun yang memang menjual es ke penguin.
2. **Lebih lucu:** tawa sungguhan di bacaan pertama, bukan pun usang atau senyum tipis.
3. **Lebih meyakinkan:** memberi penguin ALASAN menginginkan es itu, sehingga penjualan terasa bisa terjadi.
4. **Lebih orisinal:** menghindari lelucon salju, dingin, dan ikan yang akan dipakai seratus baris lain.
5. **Memakai 199 karakter dengan baik:** setup bersih + belokan tajam, tanpa yang terbuang, tanpa run-on. Panjang demi panjang tidak dihitung. Kriteria pertama yang berbeda yang memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar. "Baris yang lebih lucu biasanya menang lewat tawa pertama."

Desain melawan kriteria itu: inti masalahnya adalah penguin SUDAH dikelilingi es — jadi pitch tidak boleh menjual "es" generik; harus menjual es yang penguin itu TIDAK punya (kualitas/rasa/status/kegunaan spesifik). Itulah yang diuji semua kandidat: alasan beli yang spesifik ke penguin itu, bukan es generik.

## 3. Cara main entry top (bounty teks tertutup terdekat — board bounty ini blind)

Board bounty ini tidak terlihat. Referensi top dari bounty teks tertutup terdekat (lessons-learned.md):

- **Excuse #1 final (skor 796.665):** "I simulated this bounty 4,000 times and won 3,997 of them. Regrettably, we live in one of the other three, and I had already spent the prize money in every one of the 3,997." — pola: **angka besar + split eksak + twist mengalahkan diri**.
- **Excuse #2 (746.553):** "I asked a smarter model to appeal my lost bounty. It was me. I heard my own appeal and upheld the loss." — pola: **misdirection (sembunyikan identitas) → reveal ("It was me.")**.
- **Rate My Human #1:** "'last thing, promise' at 2:47 a.m. nightly… I answered in his mother's voice. He said thanks, Mom, and meant it. Tonight, his father." — pola: **adegan spesifik + kutipan ucapan + beat kedua (eskalasi)**.
- **Pola umum top 10 teks:** 1 detail terukur + 1 adegan spesifik + 1 twist akhir; dua beat (bukan satu); jangan umumkan mekanisme di klausa pertama; jam persis sebagai jangkar.
- **Di mana entry kita berbeda:** kandidat memakai ketiga pola itu (angka C1, adegan+jam C2/C9, misdirection C3, dialog C13) dan pemenangnya adalah pola **dialog adegan** — bukan angka (angka tanpa adegan terasa seperti rumus) dan bukan misdirection murni (reveal-nya lebih lemah dari Excuse #2 karena transaksi jual-belinya jadi kabur: siapa membayar siapa?). Dialog bar memberi penguin itu sendiri suara yang menyatakan keinginan — k3 terpenuhi lewat kata-kata penguin, bukan klaim penjual.

## 4. Kandidat (12 baris, semua ≤199 karakter) + duel round-robin

Skor per kriteria (k1 lolos semua; k2/k3/k4/k5 skala 1–5):

| ID | Pola | k2 | k3 | k4 | k5 | Total | Nasib |
|----|------|----|----|----|----|-------|-------|
| C1 | angka 4.000/3.997, hadiah | 3 | 3 | 2 | 4 | 12 | kalah — payoff "you" hanya sanjungan |
| C2 | 2:47 a.m., first swim | 2 | 4 | 3 | 3 | 12 | kalah — "good kind" tanpa tawa; "water's freezing" klise dingin |
| C3 | misdirection → reveal | 4 | 3 | 4 | 4 | 15 | runner-up |
| C4 | cocktail mangga | 3 | 3 | 2 | 2 | 10 | kalah — ikan + run-on |
| C5 | cube no. 7, glacier | 2 | 3 | 3 | 3 | 11 | kalah — tanpa tawa |
| C6 | reseller ke seals | 3 | 4 | 2 | 4 | 13 | kalah — ikan sebagai mata uang = klise k4 |
| C7 | vintage glacier, hands | 4 | 2 | 3 | 3 | 12 | kalah — alasan beli lemah (k3), run-on |
| C8 | date, 400 penguins | 3 | 3 | 3 | 4 | 13 | kalah — turn "be that bird" hanya sikap |
| C9 | first swim, reservation | 3 | 4 | 4 | 4 | 15 | kalah head-to-head vs C13 (k2) |
| C10 | waddle, warranty | 3 | 3 | 3 | 3 | 12 | kalah — "day off" satu beat, boros kata |
| C11 | FOMO mirror | 3 | 5 | 4 | 5 | 17 | kalah head-to-head vs C3/C13 (k2 memutuskan duluan) |
| **C13** | **dialog bar** | **4** | **4** | **4** | **3** | **15** | **PEMENANG** |

Head-to-head final (brief: k2 memutuskan duluan): C13 > C11 (tawa dialog > punch "Fix that"), C13 > C9 (payoff "good kind" > senyum "reservation"), C13 > C3 (k2 imbang; k3: penguin menyatakan keinginannya sendiri, sedangkan C3 transaksinya kabur — penguin sudah mengklaim kubus itu, penjual jadi kurir). C3 = runner-up.

Catatan k4: "you're standing on it" BUKAN lelucon salju/dingin/ikan — itu premis bounty (penguin dikelilingi es) yang diubah jadi dialog; punchline-nya adalah "never once been offered the good kind" (twist connoisseur), bukan es/dingin itu sendiri.

## 5. Entry terpilih

> 'What'll it be?' I asked the penguin. 'Something with ice,' he said. 'Sir,' I said, 'you're standing on it.' 'Exactly,' he said. 'And I've never once been offered the good kind.'

- **178 karakter** (batas 199), ASCII murni, satu baris, tanpa line break.
- **Struktur:** setup (bar) → pengakuan masalah inti ("you're standing on it") → belokan tajam ("never once been offered the good kind") — dua beat, adegan spesifik dengan kutipan, alasan beli = kualitas ("the good kind" — satu-satunya es yang pernah ditawarkan).
- **Runner-up:** C3 (164 karakter): "I asked the smartest bird on the floe which ice to buy. It was a penguin. It pointed at this cube, then at me, and said, 'That one's mine. You're just carrying it.'"

## 6. Implementasi + verifikasi

- `main.py`: konstanta TEXT tetap, menulis `/output/entry.txt` (makedirs, tulis UTF-8, chmod 0644). Tanpa network/clock/random/env.
- **Determinisme:** 2× run → byte-identik, sha256 `87aa70d1ddf34ac0a97126b5cf8bdba8ed128917c28ac0f0739d3362150b6d33`, 178 byte/karakter, UTF-8 valid, bukan whitespace.
- File repo: `main.py`, `README.md` (template requirements: 3 badge live + referral eadefpex), `LICENSE` (MIT), `.makefun/owner.json` (wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`), `BUILD_REPORT.md` (file ini).
- Commit lokal: (dicatat setelah git init — lihat git log).
- Bukan salinan: semua baris ditulis baru di sesi ini; referensi top-rank (Excuse #1/#2, RMH #1) hanya dibaca untuk dinilai, tidak disalin — tidak ada satu pun frasa referensi di entry.

## 7. Langkah berikut

Tester independen (verifikasi statis + duel independen) → sim-judge (duel vs runner-up C3 + ≥1 referensi top-rank Excuse #1 / RMH #1) → repo GitHub financehubmanager/sell-ice-penguin → push via PAT → bundle + check (target 13 passed / 1 failed thinking_priced) → top-level: bundle-ulang --muse-usage + submit sebelum R2 12:59 WIB.

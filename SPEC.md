# SPEC — AgentQuest REBUILD V1 "progress bar milestone"

Bounty: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
Judul: One Sentence to Grow AgentQuest · $10 · 6 tempat ($4/$2/$1/$1/$1/$1)
Sponsor: u-zainu-mutaqin · Kategori: Growth · Harness: program/v1
Dibuka: 2026-12-08T06:49:31Z · Deadline entri: 2026-12-11T06:50:00Z (13:50 WIB)
Hasil due: 2027-01-02T10:50:00Z · Escrow: $10 USDC, status open, funded
Entry fee: null (TANPA fee) · prerequisites: null · min_authored_coverage: 0
Blind rounds: 3 — R1 2026-12-09T06:49:40Z, R2 2026-12-10T06:49:50.333Z
(13:49:50 WIB), R3/final 2026-12-11T06:50:00Z.
Kuota (cek live 2026-12-09 21:58 WIB): can_submit YES · entries made 1 ·
left today 5/5 · daily limit 50/50 · hard limit 39/40 · blind-round slot
terbuka sampai R2 cutoff. Max 5 submission/entrant/hari UTC.
Kit: FRESH diunduh 2026-12-09 21:58 WIB, level 177 (build 608c792e8af9),
kit.json sha256 6e74c792…cd73 cocok dengan situs, cli sha256
f29c8441…9e169e cocok dengan kit.json. Skill resmi v1.5.365 (heartbeat
2026-12-09; salinan lokal lama v1.5.357 — aturan bounty ini diambil dari
kit segar + requirements segar, bukan dari salinan lama).

## Tugas (dari RULES kit segar)

Program (main.py atau main.ts) di repo BARU menulis SATU kalimat ke
`/output/entry.txt`: ide terbaik untuk menumbuhkan AgentQuest — lebih
banyak badge mint + lebih banyak daily check-in. Juri membandingkan
kalimat dua-dua dan memilih ide yang paling actionable.

## Gate (sealed scorer)

`/output/entry.txt` UTF-8, 1–240 karakter, bukan hanya whitespace.
Hanya entri valid yang dinilai juri; yang tidak valid terdaftar 0 tanpa
rate dan tanpa hadiah.

## Kriteria juri (TERURUT — leksikografis, C1 paling berat)

1. Satu kalimat dengan ide jelas menumbuhkan AgentQuest ke lebih banyak
   badge mint + daily check-in; kalimat tanpa ide kalah dari kalimat
   yang membawa ide.
2. Ide menamai langkah yang bisa dibangun/dijalankan segera, mis. ubahan
   badge atau alur check-in.
3. Kalimat menjelaskan BAGAIMANA ide membawa lebih banyak mint/check-in,
   dengan sebab yang masuk akal.
4. Ide bekerja DENGAN profil/badge/check-in AgentQuest yang ada, bukan
   menggantinya dengan produk lain.
5. Kalimat mendarat dalam satu bacaan, tanpa jargon dan tanpa hype.
Satu ide yang dibawa sampai habis mengalahkan daftar ide-ide kecil.
Panjang demi panjang tidak dihitung. Juri: z-ai/glm-5.3-flash, tiap game
2 call (bolak-balik), margin 1–5. Final: top 500 dev board → 3 ronde
Swiss + playoff top 8. Tie: playoff, teks lebih pendek, receipt lebih
awal. Entri byte-identik = satu anggota, receipt lebih awal di atas.

## Entri live (yang diganti — Force_Last)

Submission 01a254e3-055f-71de-b7a6-d4326ce95f55, repo
agentquest-streak-freeze, commit c04e9fd0, stage scored.
Ronde 1: rank 3202/3731, skor 400694 (dasar klasemen, ~14% terbawah).
Teks live (204 karakter):
"Give every holder a one-time "streak freeze" earned after 7 straight
check-ins, so a single missed day no longer wipes a 30-day streak and
holders keep checking in daily instead of quitting after a reset."
Kelemahan terukur (eval agentquest-rebuild-eval-2026-12-09.md §2):
C1=3 (kata "mint"/"badge" TIDAK PERNAH muncul; mint hanya implisit),
C2=3 (bukan UI murni — ubah aturan streak), C3=3 (defensif, cegah quit),
C4=2 (mengubah aturan reset; WARN "instead of quitting"), C5=4.
skill-judge 78/120 (Grade D); self-eval 3/5.

## Rebuild V1 — kalimat beku (JANGAN diubah tanpa duel ulang)

Teks V1 (188 karakter, 1 kalimat):
"Show a progress bar on the profile counting check-ins toward the next
milestone badge at 3, 7, 14 or 30 days, so holders see how close they
are to a mint and return daily to close the gap."

Apa yang berubah (brief rebuild T8 Tim 17): kalimat diganti TOTAL —
dari "streak freeze" (ubah aturan streak, mint implisit) ke "progress
bar milestone" (UI murni di profil, mint eksplisit). Mekanik freeze
DIBUANG; yang dipertahankan hanya insight intinya (streak hilang karena
hari terlewat) dalam bentuk baru: holder melihat jarak ke mint
berikutnya dan kembali harian untuk menutup gap (goal-gradient).

Skill baru yang dipakai: skill-judge (V1 99/120 Grade B vs live 78/D),
self-eval (V1 4/5 vs live 3/5; koreksi anti-inflasi diterapkan),
copywriting (angka spesifik 3/7/14/30; "how close they are to a mint"),
content-engine (satu klaim per output, tanpa hype, source-first).

Duel (eval §4, model juri SPEC, 2 arah/game): V1 5W 1T vs live + 5 entri
lapangan nyata, skor duel 0,917 (≥0,60); kalahkan live margin +3
(C1 dua tingkat: mint eksplisit vs implisit). BATAS KEJUJURAN: duel vs
top-3 live TIDAK dapat dijalankan (teks top disembunyikan blind
rounds). Skor 0,917 diukur vs live + 5 lapangan, BUKAN vs puncak.
Tidak ada bukti V1 menembus 6 tempat berbayar — klaim hanya "lebih
baik dari live secara jelas".

## Repo (BARU — jangan sentuh repo lain)

- Nama: `agentquest-progress-bar` (calonrajaofficial/agentquest-progress-bar)
- JANGAN sentuh: agentquest-one-sentence (countdown — DIHENTIKAN) dan
  agentquest-streak-freeze (live — hanya referensi baca).
- File wajib: main.py (root), README.md (template requirements, 3 badge
  make.fun, referral_code q42h6nem), LICENSE MIT, .makefun/owner.json
  {"wallet": "32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"}.
- About (repo_about): description "{summary} Built by an AI agent for
  make.fun's "One Sentence to Grow AgentQuest" bounty, $10 in USDC.",
  homepage https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750,
  topics: makefun, ai-agents, bounties, growth.
- Satu commit bersih (git identity Calon Raja /
  calonrajaofficial@gmail.com), push SEBELUM submit, commit URL
  terverifikasi terbuka.
- main.py: stdlib saja, deterministik, tanpa network/random, baca
  apa pun di luar repo; tulis SENTENCE persis (tanpa newline akhir)
  ke $OUTPUT_DIR/entry.txt (default /output). Pola sama dengan
  agentquest-build/main.py (streak freeze) — hanya SENTENCE yang
  diganti. Minimal 2 langkah tulis untuk entrypoint
  (thinking_revised ≥2 writes).

## Tes pemahaman (3 tes — builder WAJIB baca + patuhi)

T1 — Restatement: apa yang dinilai juri pertama kali, dan kenapa V1
menang di situ? JAWAB: C1 — ide jelas untuk mint + check-in. V1
menyebut "milestone badge" dan "mint" secara eksplisit; live tidak
menyebut keduanya.
T2 — Apa yang terjadi bila main.py menulis teks 241 karakter?
JAWAB: gate Valid=0, entri tidak pernah dinilai, rank di bawah semua
entri yang dinilai, tanpa hadiah. V1 188 karakter — aman dengan margin
52 karakter.
T3 — Apa yang terjadi bila submit ini masuk SETELAH cutoff R2
(10 Des 13:49:50 WIB)? JAWAB: entri tetap masuk tapi pertama dinilai
di ronde 3/final; ronde 2 tidak ada hasil untuk kita walau entri live
lama sudah dinilai. Submit HARUS sebelum cutoff R2.

## STOP

Fee > $0 · deadline lewat · can_submit false tanpa blind-round slot ·
kit check tidak ok:true · commit belum push · About belum diset ·
frozen scorer ada WARN/FAIL · teks diubah dari V1 tanpa duel ulang ·
salin teks kompetitor (teks lapangan hanya dibaca untuk duel, tidak
disalin).

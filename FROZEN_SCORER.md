# FROZEN SCORER — AgentQuest REBUILD V1 (BEKU, jangan diubah)

Scorer ini BEKU sejak SPEC ditulis. Builder TIDAK BOLEH mengubah
ambang, daftar kata, atau kalimat yang dinilai. PASS = semua cek lolos,
0 WARN. Satu FAIL/WARN = STOP, jangan submit.

Kalimat yang dinilai (V1, 188 karakter):
"Show a progress bar on the profile counting check-ins toward the next
milestone badge at 3, 7, 14 or 30 days, so holders see how close they
are to a mint and return daily to close the gap."

## Cek mekanis (dijalankan frozen_scorer.py pada /output/entry.txt)

1. FILE — /output/entry.txt ada dan terbaca sebagai UTF-8. FAIL bila
   tidak ada / bukan UTF-8.
2. GATE — 1 <= len(teks) <= 240. V1 = 188. FAIL bila di luar rentang.
3. SATU KALIMAT — tepat satu kalimat: teks berakhir dengan satu "."
   dan tidak mengandung ". " (titik+spasi) atau "?" atau "!".
   FAIL bila lebih dari satu kalimat.
4. C1 EKSPLISIT — teks mengandung "badge" DAN "mint" (huruf kecil).
   FAIL bila salah satu tidak ada.
5. C2 LANGKAH BUILDABLE — teks mengandung "progress bar" DAN
   "on the profile". FAIL bila salah satu tidak ada.
6. C3 SEBAB — teks mengandung "so " (klausa sebab) DAN "return daily".
   FAIL bila salah satu tidak ada.
7. C4 TANPA UBAH ATURAN — teks TIDAK mengandung satu pun dari:
   "instead of", "rather than", "replace", "freeze", "change the rule",
   "stop the reset", "protect the streak". WARN bila ada (C4 = 2,
   cacat yang sama dengan live).
8. C5 TANPA HYPE/JARGON — teks TIDAK mengandung satu pun dari:
   "amazing", "best", "revolutionary", "ultimate", "game-changing",
   "incredible", "unlock the future", "free money". WARN bila ada.
9. SATU IDE — teks mengandung tepat satu "so " (satu klausa sebab).
   FAIL bila nol atau lebih dari satu.
10. TANPA DAFTAR — teks TIDAK mengandung ";" atau ":" atau "1." atau
    " - ". WARN bila ada (daftar ide kecil = kalah C5).

## Penilaian C1–C5 (dari eval, untuk arsip — bukan dihitung ulang)

V1: C1 5 (badge + mint eksplisit), C2 5 (UI murni: progress bar di
profil), C3 5 (goal-gradient: lihat jarak → kembali harian), C4 5
(tidak ubah aturan apa pun), C5 5 (satu bacaan, tanpa jargon/hype).
Total 25/25. Live: 3/3/3/2/4 = 15/25.

## Perintah

python3 main.py  (OUTPUT_DIR=/tmp/aq-v1-run1, lalu /tmp/aq-v1-run2)
python3 frozen_scorer.py /tmp/aq-v1-run1/entry.txt
python3 frozen_scorer.py /tmp/aq-v1-run2/entry.txt
sha256sum /tmp/aq-v1-run1/entry.txt /tmp/aq-v1-run2/entry.txt  (harus sama)
python3 test_main.py  (suite builder, harus hijau)

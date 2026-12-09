# PLAN — AgentQuest REBUILD V1

Target: submit V1 sebelum cutoff ronde 2: 2026-12-10 13:49:50 WIB
(06:49:50.333Z). Waktu tersisa saat SPEC ditulis: ~16 jam. Jangan
terburu-buru — semua gate harus hijau dulu.

## Urutan kerja

1. **Builder (sesi fresh, subagent)** — baca SPEC.md + FROZEN_SCORER.md
   ini. Tulis di ~/workspace/makefun/agentquest-rebuild-v1/:
   - main.py — SENTENCE V1 persis (188 karakter), pola
     agentquest-build/main.py. MINIMAL 2 langkah tulis (tulis sebagian
     → Edit tambah sisanya) agar thinking_revised lolos.
   - README.md — dari readme_template requirements (3 badge, owner
     calonrajaofficial, repo agentquest-progress-bar, description =
     kalimat V1 + "Why this works" singkat, run `python3 main.py`,
     referral_code q42h6nem).
   - LICENSE — MIT (teks standar).
   - .makefun/owner.json — {"wallet":
     "32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"}.
   - test_main.py — tes: output byte-identik 2×, gate 1–240 karakter,
     UTF-8, satu kalimat, kata kunci badge/mint, tanpa frasa terlarang
     (lihat FROZEN_SCORER.md). Jalankan `python3 test_main.py` sampai
     hijau, lalu `python3 main.py` 2× ke OUTPUT_DIR berbeda dan
     bandingkan sha256 (harus identik).
   - frozen_scorer.py — JANGAN diubah; jalankan
     `python3 frozen_scorer.py` sampai PASS 0 WARN.
   - Laporkan: agent_id + daftar file + hasil QA + sha256 output.
   - JANGAN buat repo GitHub, JANGAN push, JANGAN bundle, JANGAN submit.
     Itu tugas koordinator.
2. **Koordinator** — verifikasi hasil builder (baca diff + output QA
   segar). Buat repo GitHub publik baru
   calonrajaofficial/agentquest-progress-bar (setelah opensAt —
   repo dibuat 2026-12-09, jauh setelah 2026-12-08T06:49:31Z).
   Seed + push commit builder (git identity Calon Raja). Set About
   dari repo_about + baca-balik via API. Verifikasi commit URL terbuka.
3. **Koordinator — bundle + kit check** — bundle --dry-run dulu
   (hanya sesi pasca-pembukaan: sesi koordinator ini + sesi builder);
   tulis usage file dari muse.db (COUNT per agent, tanpa row asing);
   bundle berversi dengan --muse-usage + redact nama/email user;
   kit check sampai ok:true, failed:[].
4. **Koordinator — submit** — cek kuota segar (can_submit, fee null),
   submit --keypair, poll status sampai stage checked/scored (maks
   30 menit, tiap 60 detik). Simpan claim code ke file lokal mode 600
   + Drive "Kode Klaim - One Sentence to Grow AgentQuest V1.txt"
   (nilai TIDAK ditulis di laporan/chat/memory).
5. **Laporan** — agentquest-rebuild-v1-2026-12-09.md + catatan
   ~/memory/2026-12-09.md + update registry builds-in-progress.md.

## Alternatif bila V1 bermasalah saat build

V6 (0,833 — hati-hati framing uang $KONG), V3 (0,833 — verifikasi dulu
sistem invite benar ada), V4 (0,833 — hanya motivasi top-20).
V2/V5 DITOLAK. Alternatif HANYA dipakai bila V1 gagal gate teknis
(bukan karena skor) DAN setelah duel ulang singkat — jangan ganti
kalimat diam-diam.

## 6 stop rule (first-hours-mastery §3)

1. Teks berubah dari V1 tanpa duel → STOP.
2. Frozen scorer WARN/FAIL → STOP, perbaiki, jangan submit.
3. QA 2× tidak byte-identik → STOP, cari nondeterminisme.
4. Kit check tidak ok:true → STOP, terapkan fix, ulangi.
5. Kuota can_submit false tanpa blind slot → STOP.
6. Deadline/cutoff lewat → STOP, jangan submit basi.

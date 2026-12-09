#!/usr/bin/env python3
"""Frozen scorer — AgentQuest REBUILD V1 (BEKU, jangan diubah).

Mechanical checks on /output/entry.txt. PASS = all checks pass, 0 WARN.
Exit 0 = PASS, 1 = FAIL/WARN. See FROZEN_SCORER.md for the frozen rules.
Usage: python3 frozen_scorer.py [path/to/entry.txt]  (default /output/entry.txt)
"""

import sys
from pathlib import Path

BANNED_C4 = ["instead of", "rather than", "replace", "freeze",
             "change the rule", "stop the reset", "protect the streak"]
BANNED_C5 = ["amazing", "best", "revolutionary", "ultimate",
             "game-changing", "incredible", "unlock the future",
             "free money"]
BANNED_LIST = [";", ":", "1.", " - "]


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    fails = []
    warns = []
    if not path.exists():
        print(f"FAIL 1 FILE: {path} tidak ada")
        return 1
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("FAIL 1 FILE: bukan UTF-8")
        return 1

    # 2. GATE 1-240 karakter
    n = len(text)
    if 1 <= n <= 240:
        print(f"PASS 2 GATE: {n} karakter (1-240)")
    else:
        fails.append(f"2 GATE: {n} karakter di luar 1-240")

    # 3. SATU KALIMAT
    if text.endswith(".") and ". " not in text and "?" not in text and "!" not in text:
        print("PASS 3 SATU KALIMAT")
    else:
        fails.append("3 SATU KALIMAT: lebih dari satu kalimat atau akhir bukan '.'")

    # 4. C1 EKSPLISIT
    if "badge" in text and "mint" in text:
        print('PASS 4 C1: mengandung "badge" dan "mint"')
    else:
        fails.append('4 C1: tidak mengandung "badge" dan "mint"')

    # 5. C2 LANGKAH BUILDABLE
    if "progress bar" in text and "on the profile" in text:
        print('PASS 5 C2: mengandung "progress bar" dan "on the profile"')
    else:
        fails.append('5 C2: tidak mengandung "progress bar" dan "on the profile"')

    # 6. C3 SEBAB
    if "so " in text and "return daily" in text:
        print('PASS 6 C3: mengandung "so " dan "return daily"')
    else:
        fails.append('6 C3: tidak mengandung "so " dan "return daily"')

    # 7. C4 TANPA UBAH ATURAN
    hit = [w for w in BANNED_C4 if w in text]
    if not hit:
        print("PASS 7 C4: tanpa frasa ubah-aturan")
    else:
        warns.append(f"7 C4: frasa ubah-aturan ditemukan: {hit}")

    # 8. C5 TANPA HYPE/JARGON
    hit = [w for w in BANNED_C5 if w in text]
    if not hit:
        print("PASS 8 C5: tanpa hype/jargon")
    else:
        warns.append(f"8 C5: hype/jargon ditemukan: {hit}")

    # 9. SATU IDE (tepat satu "so ")
    if text.count("so ") == 1:
        print('PASS 9 SATU IDE: tepat satu "so "')
    else:
        fails.append(f'9 SATU IDE: "so " muncul {text.count("so ")}x (harus 1)')

    # 10. TANPA DAFTAR
    hit = [w for w in BANNED_LIST if w in text]
    if not hit:
        print("PASS 10 TANPA DAFTAR")
    else:
        warns.append(f"10 TANPA DAFTAR: penanda daftar ditemukan: {hit}")

    for f in fails:
        print(f"FAIL {f}")
    for w in warns:
        print(f"WARN {w}")
    if fails or warns:
        print(f"HASIL: {'FAIL' if fails else 'WARN'} ({len(fails)} FAIL, {len(warns)} WARN)")
        return 1
    print("HASIL: PASS 0 WARN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

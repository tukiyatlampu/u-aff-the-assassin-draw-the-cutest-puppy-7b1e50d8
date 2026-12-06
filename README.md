[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/tukiyatlampu/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/tukiyatlampu/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

# Draw the Cutest Puppy

- **Bounty:** `u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8`
- **Deadline:** 07 Des 2026, 03:35 WIB
- **Entry fee:** GRATIS (verified via `get_entry_fee` — `no_entry_fee`)

## Entry

- `entry.png` — 1024x1024 PNG, 156.522 byte (< 1 MiB), digambar prosedural oleh `draw.py` (PIL, flat cartoon).
- `draw.py` — generator gambar (build-time, bukan entrypoint).
- `main.py` — entrypoint copier stdlib-only: validasi signature PNG + cap 1 MiB, `os.chmod(tmp, 0o644)` sebelum `os.replace(tmp, dst)`, menyalin `entry.png` ke `$MAKEFUN_OUTPUT_DIR/entry.png`.

Konsep: anak anjing krem besar di tengah taman — mata besar berkilau, telinga floppy cokelat, pipi merona, hidung pink, lidah menjulur, kalung merah + lonceng emas + tag hati, ekor bergoyang; latar langit gradien, matahari, awan, bukit rumput, bunga, kupu-kupu ungu, hati melayang.

## Verifikasi lokal

- `draw.py` → `entry.png` 1024x1024, dicek visual: lucu pada pandangan pertama.
- `main.py` dengan `MAKEFUN_OUTPUT_DIR=/tmp/test-<slug>`: file hasil mode **644**, sha256 **identik** dengan `entry.png` (`c57c695b…3487a`).

## Judge (gpt-6.1-sol, konsep/komposisi)

- **Skor: 79/100.**
- Verdict: mata besar berkilau + telinga floppy + lidah memberi daya tarik imut instan; palet krem-cokelat hangat dan mudah dibaca. Kelemahan terbesar: elemen latar (bunga, hati, kupu-kupu, sinar matahari, charm kalung) bersaing dengan wajah — latar yang lebih tenang akan memperkuat fokus pada anak anjing. Gambar dipertahankan apa adanya (anak anjing sudah dominan di frame); catatan ini dicatat untuk iterasi berikutnya bila ada waktu.

## Checklist requirements

- [x] Satu gambar anak anjing, karya orisinal, digambar dengan kode (shapes/pixels prosedural)
- [x] Program menulis hanya PNG ke /output/entry.png (via copier main.py)
- [x] Tanpa konten hateful / harassing / eksplisit
- [x] 1024x1024, < 1 MiB, mode output 644, sha256 terverifikasi
- [x] `.makefun/owner.json` 58 byte (wallet Tia)
- [x] `prompt.txt` = teks tugas batch
- [ ] Push GitHub + submit — tugas parent

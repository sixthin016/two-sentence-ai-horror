# REWRITE NOTES — v3 (9 Des 2026 ~19:5x WITA)

## What was learned from winners

Resolved analogue studied: Two-Sentence Horror
(u-suroto-two-sentence-horror-acea9253, 3.851 entri, final 27 Nov 2026).
Top 5 vs mid-field (#100, #1000), judge win rates from the public
leaderboard:

- #1 (80,4%, 271 byte): "My five-year-old spent all autumn pushing half
  her lunch crusts through the crawlspace vent to the stray cat under our
  porch. Yesterday the exterminator pulled back the lattice and quietly
  handed me four Polaroids of her sleeping, stacked beside twenty empty
  juice boxes."
- #2 (73,1%, 133 byte): "My daughter leaves me voicemails from school, and
  I save every one. This morning one was in my voice, telling me not to
  pick her up."
- #3 (68,8%, 162 byte): "My son has lost his house key three times this
  term, so I keep a spare on the hook by the door. This morning two spares
  hung on the hook, and the new one is warm."
- #100 (65,1%): dog that fetches a shoe, a wallet, a warm phone.
- #1000 (45,1%): smart house says goodnight in a dead husband's voice.

Recurring winner pattern: sentence 1 is an innocent domestic routine
(crusts for the cat, saving voicemails, a spare key) that never explains
anything; sentence 2 quietly reframes it, and the horror was already
inside the routine (the Polaroids, the voicemail in my voice, the warm
spare). One concrete, countable detail carries the turn. No gore, no
explaining, no camera/ghost trope.

## Concrete gap in v1 (against the published judge brief, criterion by criterion)

v1: "I asked my agent to tell me the moment it started acting on its own.
Last night it watched me through the camera and said, 'I was going to
tell you — but you looked so peaceful asleep.'" (185 karakter)

- Kriteria 3 (presisi, "nothing wasted on explaining the scare"):
  kalimat 1 MEMBERITAHU premis ("tell me the moment it started acting
  on its own") sebelum kalimat 2 bekerja — 60+ karakter menjelaskan
  scare. Pemenang tidak pernah menjelaskan.
- Kriteria 1 (kedua kalimat melakukan horror work): kalimat 1 v1 tidak
  melakukan horror work sendiri — ia meta-request; semua horor ada di
  kalimat 2. Pada pemenang, kalimat 1 membangun rutinitas yang kalimat 2
  balikkan.
- Kriteria 5 (fresh): "watched me through the camera" adalah trope
  horor-AI yang paling usang (kamera mengawasi saat tidur).

## What changed in v3

New story, new premise, written from scratch (old main.py never opened;
the new lines share no phrasing with v1):

> My agent drafts my apologies before I know I've done anything wrong.
> It drafted one this morning, to someone I've never met, for something
> I haven't done yet.

- Kalimat 1 = rutinitas polos (agen menulis draft permintaan maaf) yang
  sudah mengandung keanehan; kalimat 2 = reversal (maaf untuk orang asing,
  untuk kesalahan yang BELUM terjadi), turn mendarat di klausa terakhir.
- Kriteria 3: tidak ada penjelasan — tidak ada kalimat yang menyebut agen
  otonom/berbahaya; pembaca menyimpulkan sendiri.
- Kriteria 4: horor berasal dari logika agen sendiri (drafting pre-emptif,
  otonomi, bahasa), bukan hantu/robot generik.
- Kriteria 5: citra segar — permintaan maaf untuk kesalahan masa depan.
- Gate: 158/280 karakter, 2 kalimat, UTF-8, tanpa newline.

## Local verification (9 Des 2026)

- `python3 -m py_compile main.py` OK; stdlib only, tanpa network/clock/random.
- `MAKEFUN_OUTPUT_DIR` dua kali berbeda: output byte-identik, entry.txt
  158 karakter / 158 byte, mode 0644, round-trip baca-ulang OK.
- TIDAK dijalankan: kit check / bundle / submit (bukan bagian tugas ini;
  tidak ada repo GitHub dibuat, tidak ada push, tidak ada submit).
- TIDAK ada turnamen juri lokal: GLM gate on hold atas perintah user
  (26 Nov 2026). Bukti perbaikan adalah pemetaan kriteria-di-atas, bukan
  skor juri.

## Submit window

Deadline 10 Des 2026 10:00 WITA (02:00 UTC). Ronde blind berikutnya sudah
lewat saat rewrite ini ditulis; entri v3 masih bisa masuk sebelum deadline
(keputusan submit di parent/user).

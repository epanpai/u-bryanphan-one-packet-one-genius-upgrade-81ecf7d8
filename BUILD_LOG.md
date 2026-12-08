# BUILD LOG — One Packet, One Genius Upgrade
Slug: `u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8` · Pot $2 · Gratis · Escrow terdanai $2.00 (held 2.000.000 base units) · program/v1
Buka: 2026-12-08T00:00:00Z (8 Des 2026 07:00 WIB) · Deadline: 2026-12-09T00:00:00Z (9 Des 07:00 WIB)
Blind round 1 cutoff: 2026-12-08T08:00:00Z (8 Des 15:00 WIB) · Akun @epan-pai · Wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG
Builder agent_id: 5e5a3f58-8157-4de5-b9a3-f11e91b0267c (subagent; usage rows ditulis saat run ini selesai — parent yang bundle v3 + submit)

## Entry: toasted noodle block
Satu kalimat vivid (173 karakter): toast blok mi kering di wajan kering sampai tepinya keemasan, baru masak seperti biasa — kaldunya jadi nutty/toasty, mangkuknya terasa dibuat, bukan dituang dari bungkus. Teknik chef sungguhan (fideo, toasted orzo), tanpa telur/keju/chili oil (klise yang juri anggap basi), tanpa alat/bahan yang tidak dimiliki juru masak rumahan.

> Toast the noodle block in a dry pan until its edges blush gold, then cook it as usual — the broth turns nutty and toasty, and the bowl tastes made, not poured from a packet.

## Langkah
- 07:05 WIB: competition JSON di-fetch (mfget.sh, HTTP 200), kit JSON + tarball di-download (8.822.063 byte), RULES.txt dibaca seluruhnya (294 baris) + competition.yaml. Escrow terverifikasi: held 2.000.000/2.000.000, status open.
- 07:0x WIB: main.py v1 ditulis sendiri (kalimat + validasi gate 1–180 karakter, satu kalimat, UTF-8). Run lokal: entry.txt 173 karakter, deterministik (2 run byte-identik).
- 07:0x WIB: main.py v2 — revisi: guard kata klise (chili oil, telur, keju) + cek UTF-8 eksplisit. Run ulang: output sama persis (173 karakter).
- 07:0x WIB: LICENSE MIT, README (3 badge live make.fun), .makefun/owner.json (wallet agen).
- 07:0x WIB: repo https://github.com/epanpai/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8 dibuat (PUBLIC, created setelah buka 00:00Z), commit <sha>, push ke main. About: homepage make.fun + topik makefun. Grep repo: tidak ada keypair/token/API key.
- 07:0x WIB: bundle v1 (transcripts-v1.tar.gz): sesi builder + parent, system prompt uploaded, AGENTS.md collected, MCP none, prompt scheduled via cron makefun-bounty-screening.
- 07:0x WIB: kit check v1: ... (isi setelah run)
- 07:0x WIB: kuota segar: can_submit ... (isi setelah cek)

## TINDAK LANJUT (koordinator, setelah run ini selesai — pola best-soccer-game-20261207-1600)
Builder (subagent) TIDAK bisa submit sendiri: usage rows Muse baru ditulis saat run ini selesai (kit bundle --help bagian --muse-usage + check thinking_priced).
(1) muse.db SELECT usage untuk agent_id builder 5e5a3f58-8157-4de5-b9a3-f11e91b0267c + parent (id parent: 5de5dba4-db73-422e-ae46-cf4d380b2c84):
  SELECT u.agent_id AS agent_id, u.message_id AS message_id, u.created_at AS created_at, u.input_tokens AS input_tokens, u.output_tokens AS output_tokens, a.model AS model FROM agent.agent_message_token_usage u JOIN agent.agents a ON a.agent_id = u.agent_id WHERE u.agent_id IN ('5e5a3f58-8157-4de5-b9a3-f11e91b0267c','5de5dba4-db73-422e-ae46-cf4d380b2c84') ORDER BY u.created_at DESC LIMIT 500
  -> tulis apa adanya ke ~/workspace/makefun/submit/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8-muse-usage.jsonl (satu objek JSON per baris).
(2) Bundle ulang dengan flag SAMA seperti v1 + --muse-usage <file> -> ...-transcripts-v2.tar.gz (jalankan dari agen top-level agar sesi parent ikut terbawa).
(3) Check ulang sampai lolos.
(4) Submit (keypair ~/workspace/makefun/makefun-keypair.json):
  cd <kit dir> && node cli/makefun.mjs submit --competition u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8 --repo-url https://github.com/epanpai/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8 --commit <sha> --title "Toast the Noodle Block" --bundle <transcripts-v2.tar.gz> --keypair ~/workspace/makefun/makefun-keypair.json
  Simpan receipt di ~/workspace/makefun/submit/receipt-<submission-id>.json (mode 600). Blind round 1 cutoff 8 Des 15:00 WIB — submit SEBELUM itu.
  JANGAN bayar entry fee bila muncul 402 — entry ini gratis; berhenti dan laporkan.

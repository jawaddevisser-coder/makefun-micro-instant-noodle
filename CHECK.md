# CHECK — instant-noodle

Tanggal tes: 2026-12-09 (WIB)
Revisor: retry batch 9 Des (persetujuan Jawwad 10:58 WIB "Ya, lanjutkan bundle 7 entry + tes/kit check 9 entry yang tertahan")

## Tes lokal gaya grader

Perintah persiapan:

```
rm -rf /tmp/instant-noodle-test && mkdir -p /tmp/instant-noodle-test/ro /tmp/instant-noodle-test/out
cp ~/workspace/makefun-micro/instant-noodle/main.py /tmp/instant-noodle-test/ro/main.py
chmod -R a-w /tmp/instant-noodle-test/ro
chmod 755 /tmp/instant-noodle-test /tmp/instant-noodle-test/ro
chmod 644 /tmp/instant-noodle-test/ro/main.py
chmod 777 /tmp/instant-noodle-test/out
```

Perintah tes (cwd=/, dijalankan sebagai `nobody`, dua kali ke output yang sama):

```
cd / && MAKEFUN_OUTPUT_DIR=/tmp/instant-noodle-test/out runuser -u nobody -- python3 /tmp/instant-noodle-test/ro/main.py
```

## Hasil

- Run 1: exit 0 — `wrote 172 characters to /tmp/instant-noodle-test/out/entry.txt`
- Run 2: exit 0 — `wrote 172 characters to /tmp/instant-noodle-test/out/entry.txt`
- `cmp` run 1 vs run 2: IDENTICAL (byte-identical)
- sha256 output (kedua run sama):
  `d9ba20da0ea407429a8d1cf58e9772d27637a16120d1c2ee28ecf7b8396b6d77`
- Ukuran output: 172 byte, 172 karakter — di dalam gate 1–180 karakter
- Isi output: `Melt a knob of butter with garlic until it foams nutty and golden, then toss the noodles through it until every strand turns glossy and smells like a ramen bar at midnight.`
- Program stdlib-only, tanpa network/random/clock; tidak menghapus `/output`.
- Tidak ada bug ditemukan; tidak ada perbaikan kode pada tahap revisi ini.

## Kit check

Lihat laporan revisor ke koordinator untuk hasil `makefun.mjs check` awal dan re-check.

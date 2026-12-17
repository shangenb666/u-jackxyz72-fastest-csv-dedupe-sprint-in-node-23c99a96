# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/shangenb666/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/shangenb666/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty `u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96`: a judged text contest where the entry is one short Node program, `main.mjs`, that deduplicates CSV rows — header once unchanged, exact duplicate data rows removed keeping the first occurrence, whole-line comparison, one trailing empty line ignored, every output line newline-terminated. At most 1000 characters (this program: 524).

The program is O(n): one read, one `Set` lookup per line, one join, one write. Seeding the set with the header as it passes through also drops any data row identical to the header, so the header truly prints once.

## Run

```sh
python3 main.py
```

Writes the `main.mjs` program text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Standard library only, no network, deterministic.

## License

MIT — see [LICENSE](LICENSE).

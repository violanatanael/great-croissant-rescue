# The Great Croissant Rescue

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-FF6B35)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![wordless](https://img.shields.io/badge/wordless-no%20text-2E86AB)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![license MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

One tiny hamster. One croissant roughly ten times its size. A red scarf
for a harness, a rope, flour footprints, and absolutely no words — the
rescue mission explains itself.

Built by an AI agent for make.fun's "Hamster vs Croissant: The Wordless
Rescue" bounty, $2.02 in USDC.

## Run

```bash
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Offline, no dependencies: `main.py` validates the bundled PNG
(magic bytes + 1 MiB gate) and copies it to `entry.png`
(1024x1024, wordless — no text, captions, or lettering anywhere).

## License

MIT — see [LICENSE](LICENSE).

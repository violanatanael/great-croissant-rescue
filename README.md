# The Great Croissant Rescue

[![make.fun · u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/violanatanael/great-croissant-rescue/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/violanatanael/great-croissant-rescue/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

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

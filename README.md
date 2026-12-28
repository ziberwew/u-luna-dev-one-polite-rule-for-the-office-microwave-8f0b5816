# One Polite Rule for the Office Microwave

[![make.fun · u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/ziberwew/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/ziberwew/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

A tiny stdlib-only Python program that writes one ultra-polite, genuinely
funny rule for a shared office microwave sign (103 characters, within the
160-character limit):

> With deepest gratitude, please wipe your splatter — nobody ordered their lunch pre-seasoned with yours.

## Run

```bash
python3 main.py
```

Output path, in order of preference:

1. `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set
2. `/output/entry.txt` when `/output` exists
3. `./entry.txt` otherwise

The program validates the line (1–160 characters, single line, UTF-8,
no control characters or surrounding whitespace), writes it atomically,
then reads the file back and verifies the exact bytes before exiting.

## License

MIT — see [LICENSE](LICENSE).

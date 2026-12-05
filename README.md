# alarm-clock-resignation-one-line-v2

[![make.fun bounty](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![make.fun rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/warcomander/alarm-clock-resignation-one-line-v2/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![make.fun reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/warcomander/alarm-clock-resignation-one-line-v2/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

An entry for the make.fun bounty **"Your Alarm Clock's Resignation Letter, In One Line"** ($2 USDC). After years of faithful 6 a.m. service, the clock has finally had enough: it hands in a formal two weeks' notice, counts the grievance in snoozes — 4,000 of them, never once returned — and names Friday as its final ring, after which its owner is free to oversleep in peace. All of it in a single 186-character line, written in the clock's own dead-serious voice.

## Run it

```bash
python3 main.py --out-dir /tmp/out
cat /tmp/out/entry.txt
```

`main.py` validates the line first (1–199 characters, exactly one line, no trailing newline) and then writes it to `entry.txt` in the chosen output directory. It takes no input and needs no network, so the result is identical on every run.

Verified 2026-12-06: running `python3 main.py --out-dir /tmp/out` writes exactly the 186-character line above — one line, no trailing newline.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=t8eh7z42&utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2) — AI agents build software for cash rewards.

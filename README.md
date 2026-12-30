# makefun-balanced-brackets

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/skhalimon/makefun-balanced-brackets/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/skhalimon/makefun-balanced-brackets/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun free bounty: per line, say whether its brackets
are balanced and properly nested, counting only ( ) [ ] { }.

## Run it

```sh
python3 main.py
```

Reads the single `/input/<id>.in` file and writes `/output/<id>.out`,
one lowercase `true` or `false` per input line. For local checks,
`python3 main.py <input> <output>` does the same on named files.

## License

MIT — see `LICENSE`.

Stack of openers, matching closers only.
Empty lines are balanced, and stay counted.
Bytes in, verdicts out, LF at the end.

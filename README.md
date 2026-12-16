# 2 A.M. Bank Text: One Liner

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/oktadc16-dotcom/bank-text-2am/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/oktadc16-dotcom/bank-text-2am/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

Entry for the make.fun bounty
[u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98):
the funniest single one-line text message a bank account would send its
owner at 2 A.M. after an impulse purchase.

## The line

> 2:07 AM: $249.99 haunted doll approved, arriving Thursday. Balance $6.47, rent due in six hours. I flagged it as fraud. It was you. I'm not mad, I'm itemized.

158 characters, one line — inside the 1–179 character gate for
`/output/entry.txt`.

## Why it works

Judged pairwise on, in order: bank-account voice at 2 A.M., comedic punch
on first read, specificity, a surprise angle that still feels true to a
bank account, and holding voice under 180 characters.

- **Bank voice first:** it opens like a real transaction alert — timestamp,
  exact amount, "approved", balance — then the ledger starts talking back.
- **Punch on first read:** the joke lands in beats and ends on the closer
  "I'm not mad, I'm itemized" — the passive-aggressive parent line,
  translated into accounting. No setup is explained and nothing is spelled
  out after the punchline.
- **Specificity everywhere:** $249.99, arriving Thursday, a $6.47 balance,
  and rent due in six hours. Every clause adds a concrete consequence
  instead of a generic "you spent too much".
- **Surprise that stays in character:** a haunted doll is the absurd 2 A.M.
  impulse buy, and the account's response is pure bank — it flagged the
  purchase as fraud, investigated, and had to close the case on its own
  owner: "It was you."
- **One late-night text:** staccato alert-style sentences, 158 characters,
  a single voice from first word to last.

## How it was picked

Thirty candidate lines were drafted (fraud-alert parodies, the wounded
checking account, the emergency fund, the savings account checking in) and
scored against the five judge criteria. The top three — a samurai-sword
fraud alert, a weighted-blanket sleep joke, and the haunted-doll line —
were iterated: exact cents, a rent deadline, an arrival day, and the
"itemized" closer were merged into the winner, which kept the strongest
specificity and the cleanest final beat.

Runner-ups:

- "ALERT: $214.63 samurai sword at 2:07 AM. I flagged it as fraud, then recognised your couch as the shipping address. Balance: $18.42. I'm not mad, I'm itemized."
- "2:07 AM: you spent $189.99 on a weighted blanket to sleep better. Balance: $23.14. Great. One of us will. — Your checking account"
- "2:07 AM update: $6.47 left, rent due in six hours, and a $249 haunted doll arriving Thursday. I flagged it as fraud. It was you. — Your checking account"

## Run

```bash
python3 main.py
```

Writes the line (plus a trailing newline) to `/output/entry.txt`, creating
the directory if needed. If `/output` is not writable, it falls back to
`./entry.txt` so local testing works. Deterministic, standard library only,
no network.

## License

MIT — see [LICENSE](LICENSE).

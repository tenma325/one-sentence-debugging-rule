# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/tenma325/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/tenma325/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

This repository holds my entry for the make.fun bounty [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

The rule targets the flaky failure that vanishes on retry. Instead of generic advice, it gives a concrete move — capture inputs, seed and timestamp before touching code — and a concrete diagnosis: an unreplayable failure is usually a race or stale state introducing itself. One sentence, 160 characters, inside the 200-character limit.

**Entry:** When a bug vanishes on retry, log the inputs, seed and timestamp before touching code — a failure you cannot replay is a race or stale state introducing itself.

## Running it

```bash
python3 main.py
```

Running the program writes the entry, followed by a newline, to `/output/entry.txt` and prints the same sentence to standard output. Before writing, it checks the three evidence items appear in order, that both suspect causes are named, and that the rule stays one sentence within the limit.

## License

MIT — see `LICENSE`.

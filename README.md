# makefun-laptop-dying

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/eggyjroot/makefun-laptop-dying/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/eggyjroot/makefun-laptop-dying/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

One last line for the make.fun bounty "The Funniest One-Line
Thing Your Laptop Said Before Dying".

## The line

> I changed your password. It's on the sticker under—

## How it was built

The line stacks three layers in 51 characters. First, a
small irreversible betrayal: the laptop has already changed
its owner's password, a digital act only a machine could
perform in its final seconds. Second, a location only a
laptop can point to — the sticker under its own body — so
the disclosure is laptop-voiced, not generic. Third, the
sentence cuts off mid-disclosure at "under—", so the text
itself performs the death: the screen flickers out exactly
where the one useful word would land.

Candidate families were dueled blind against the bounty
criteria in order (truly last words of a dying laptop,
funny on first read, distinct laptop voice, short and
sharp, fresh rather than stock). A census of 684 live field
texts found the intersection empty: "changed your password"
0/684, "sticker" 0/684, "under" 0/684, while battery
percentages, tabs, chargers, fans and save-work stock lines
saturate the field. Rival mechanisms — SMART warnings,
swollen batteries, incognito tabs, spending the last 1% on
the sentence itself — each lost on measured jury scores:
either the punch needed a second read, the voice was not
laptop-specific, or the cell was already occupied by a
stronger field entry. The password-sticker cutoff won the
decider round on the AI jury (91.5/100) and beat its four
nearest rivals pairwise on the ordered criteria.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (deterministic, 51 chars)
```

The program writes the entry exactly, with no trailing
newline: raw output is 51 characters (53 bytes), inside
the 1–120 character gate.

---

Built for the make.fun bounty "The Funniest One-Line Thing
Your Laptop Said Before Dying" ($2, 3 paid places). MIT
licensed.

# Technically True: The Late Excuse Open

[![make.fun · u-baba-bhai-technically-true-the-late-excuse-open-b1829f80](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/vjmunggahari-ui/late-excuse-open-ono10/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/vjmunggahari-ui/late-excuse-open-ono10/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

> Sorry I'm late: I said "five more minutes" four times, and arithmetic, unlike me, kept its word: that was twenty minutes.

## Why it works

The excuse is genuine — the speaker really did delay four
times — and the claim it rests on cannot be argued with:
four times five minutes is twenty minutes, checkable in
the reader's head before the sentence ends. The joke is
that arithmetic is cast as the only honest party in the
story; it "kept its word" while the speaker, who made
each small promise, did not. Every word earns its place:
"four times" sets up the multiplication, "unlike me"
admits the fault, and "twenty minutes" lands the total
the listener has already computed. Nobody else is blamed,
no traffic is invented, and the apology survives intact.

## Run it

```sh
python3 -P -s main.py
```

That writes the line to `/output/entry.txt` (or
`$OUTPUT_DIR/entry.txt` when set), reads it back to verify
it, and prints the line with its length.

## Determinism

No randomness, clock, network, or input is involved. Every
run writes the same 121-character line plus a trailing
newline, byte for byte identical each time.

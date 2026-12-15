#!/usr/bin/env python3
"""Technically True: The Late Excuse Open — one-line entry.

Judge criteria, in order: (1) a genuine one-line excuse for
being late resting on a technically true claim, (2) solidity
of the literal truth, (3) sharpness of the joke, (4) every
word earned its place. Funny-but-plain-lie stalls;
true-but-not-an-excuse stalls. The truth must be airtight
and instantly checkable in the reader's head.

Candidates drafted and scored in-session (excuse / truth /
joke / economy, each out of 5). Angles already taken by the
field were avoided: early-for-tomorrow, right-on-time-for-
most-of-the-drive, bus arrived early, navigation said twelve
minutes, wrong building, time zones, Earth rotation,
relativity, calendar, snooze button, two-inches-on-a-map,
hallway bench.

 1. "Sorry I'm late: I said 'five more minutes' four times,
    and arithmetic, unlike me, kept its word: that was
    twenty minutes."            5/5/5/5 = 20  WINNER
    The delay itself is the excuse, and four times five is
    twenty is the most checkable truth there is. Arithmetic
    is cast as the only honest party; "unlike me" admits
    the fault; the total lands after the reader computes it.
 2. "Sorry I'm late: I checked the time three times on the
    way, and it was later every time; I treated that as
    information, not instruction."  4/5/5/4 = 18
    Time only moves forward is airtight and the ending is
    sharp, but it explains ignoring lateness rather than
    causing it, so it loses criterion 1 to the winner.
 3. "Sorry I'm late: I was ready on time; it was leaving
    that I scheduled for twenty minutes after being ready."
                                     4/4/4/4 = 16
    Ready-versus-leaving is relatable, but "scheduled"
    makes the delay sound deliberate, weakening the excuse.
 4. "Sorry I'm late: I spent ten minutes looking for my
    keys, which were in the pocket I checked first, just
    deeper than I checked."        5/3/4/4 = 16
    Specific and funny, but the truth is only plausible,
    not checkable; a judge cannot verify the pocket.
 5. "Sorry I'm late: I read 'arrive by nine' as the
    deadline for starting to think about arriving, and I
    thought about it right on time." 4/3/4/4 = 15
    The misreading can be true, but it rests on a private
    mental state nobody can confirm.
 6. "Sorry I'm late: I left plenty of time to get here and
    none to get ready, and getting ready insisted on
    happening first."              4/4/3/4 = 15
    Order-of-events logic is sound; the joke is softer.
 7. "Sorry I'm late: I took the shortcut, which is only
    shorter if you measure the route, not the time I spent
    being lost on it."             4/4/3/3 = 14
    Definitionally true, but "shortcut" excuses are common.
 8. "Sorry I'm late: every red light was doing its job
    perfectly, and unfortunately so was I, by stopping at
    all of them."                  4/3/3/3 = 13
    Charming, yet it blames the lights, and stopping is
    not a choice the truth can carry alone.
 9. "Sorry I'm late: there was no queue at the coffee
    shop; the delay was me, alone at the counter, choosing."
                                     4/3/3/3 = 13
    Honest, but the checkable claim is thin.
10. "Sorry I'm late: I left at nine, and nine is also when
    I was due, so I was punctual for exactly one second
    before I was late."            3/5/3/3 = 14
    Airtight arithmetic, but it confesses more than it
    excuses, and the one-second claim is shaky.
11. "Sorry I'm late: my route had no delays; it just had
    distance, and I treated the distance as a delay-free
    zone."                         3/4/3/3 = 13
    True about distance, vague as an excuse.
12. "Sorry I'm late: I budgeted five minutes for parking,
    and parking took exactly as long as it took."
                                     3/4/2/3 = 12
    A tautology wearing an excuse's coat; weakest joke.

A relay second opinion (Groq gpt-oss-120b, public text
only) ranked candidate 2 first and the winner second,
praising the time-moves-forward premise. It was overruled
on criterion 1: the winner's arithmetic is the actual
cause of the lateness, not just a true observation made
during it, and the construction is the more original one.

The program is deterministic: no randomness, clock, network,
or input. It writes the winning line plus a newline to
$OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os

LINE = (
    'Sorry I\'m late: I said "five more minutes" four times, '
    "and arithmetic, unlike me, kept its word: "
    "that was twenty minutes."
)
MAX_CHARS = 180


def output_path():
    """Return where entry.txt belongs for this run."""
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def verify(path):
    """Read entry.txt back and prove it is exactly the line.

    The self-check guards the three ways this entry could
    silently break: a line that grew past the 180-character
    cap during editing, a stray second line, or bytes on
    disk that differ from the line in source. Any failure
    raises instead of shipping a wrong entry.
    """
    with open(path, "rb") as fh:
        raw = fh.read()
    expected = (LINE + "\n").encode("utf-8")
    assert raw == expected, (raw, expected)
    text = raw.decode("utf-8")
    assert text.count("\n") == 1 and text.endswith("\n")
    assert len(text.rstrip("\n")) == len(LINE) <= MAX_CHARS
    return len(raw)


def main():
    assert len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    size = verify(path)
    print(f"{LINE} ({len(LINE)} chars, {size} bytes) -> {path}")


if __name__ == "__main__":
    main()

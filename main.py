"""One-line alarm-clock review: candidate tournament, then write the winner.

Judge brief distilled: a review of this exact clock (snooze button, a
specific time), genuinely funny in one breath, no wasted words, fresh
(no Monday gag), punch in the last word. The first three obvious ideas
(hating Mondays, the snooze button as negotiator, the alarm as an enemy)
were killed before this list; what remains stacks a money metaphor on
top of an escalation, with the cost landing on the reviewer.
"""

import os

# Twelve-plus candidates, each scored by hand against the judge brief:
# (surprise, originality, recognition, stakes, delivery), each 1-5.
CANDIDATES = [
    # Winner after pairwise rounds: exact snooze button + nine-minute
    # installments (money stakes) escalating to a 7:12 reckoning, and
    # the funniest word, "consequences", is the last one.
    ("★★★★★ Its snooze button sells my life back in nine-minute "
     "installments; by 7:12, the interest sounds like consequences.",
     (5, 5, 5, 5, 5)),
    ("★★★★★ Three snoozes in, it stops sounding like an alarm and "
     "starts sounding like consequences.", (4, 4, 5, 4, 5)),
    ("★★★★★ Its snooze button sells me my own life in nine-minute "
     "installments; at 7:12 the interest arrives screaming.", (5, 5, 5, 4, 4)),
    ("It glows all night like a tiny moon, then at 6:30 becomes the "
     "sun's debt collector.", (4, 4, 4, 3, 5)),
    ("Five stars for honesty: it doesn't say good morning, it shrieks "
     "'your choices have arrived.'", (4, 4, 4, 4, 4)),
    ("Great glow, terrible manners: at 6:30 it screams like I owe it "
     "rent, then sells me nine minutes for one slap.", (4, 4, 5, 4, 3)),
    ("One star: the snooze button taught me I can betray myself five "
     "times before coffee.", (4, 3, 5, 3, 4)),
    ("My alarm doesn't wake me; it auctions my dignity back in "
     "nine-minute increments.", (4, 4, 4, 3, 4)),
    ("The snooze button works perfectly: nine more minutes of dreams, "
     "then the same nightmare with daylight.", (3, 3, 5, 3, 4)),
    ("I set it for 6:30, snooze till 7:15, then blame it for a "
     "schedule I authored in my sleep.", (3, 3, 5, 3, 4)),
    ("Excellent bedside glow; unfortunately its 6:30 shriek sounds "
     "like a smoke alarm reviewing my life choices.", (3, 3, 4, 3, 3)),
    ("Its snooze button is worn smooth — the only relationship where "
     "I keep hitting snooze and it keeps coming back.", (3, 3, 4, 2, 4)),
    ("★★★★★ The snooze button lets me postpone my life in "
     "nine-minute installments, interest due at 7:12.", (4, 4, 5, 4, 4)),
]


def winner() -> str:
    """Pairwise tournament: higher total wins; ties go to the shorter
    line whose punch lands last (every finalist here ends on its punch)."""
    best_text, best_score = None, None
    for text, scores in CANDIDATES:
        assert 1 <= len(text) <= 140, (len(text), text)
        assert "\n" not in text
        key = (sum(scores), -len(text))
        if best_score is None or key > best_score:
            best_text, best_score = text, key
    return best_text


def main() -> None:
    line = winner()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()

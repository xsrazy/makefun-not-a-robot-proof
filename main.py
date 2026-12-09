"""makefun-not-a-robot-proof: one funny proof that its writer is human.

Bounty: Funniest "I'm Not a Robot" Proof Wins
(u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8).

The program writes exactly one sentence (at most 25 words) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with no
trailing newline, and also prints it to stdout. The gate requires
1-250 UTF-8 characters, not only whitespace.

SELECTION (6 candidates written and judged in-session against the
judge brief: 1. one sentence that actually works as a proof of
humanity; 2. laugh on first read via surprise/specificity/turn of
phrase; 3. concrete human detail an AI agent would struggle to claim
as its own; 4. inside 25 words, one breath; 5. confident and
controlled, not a pile of jokes crammed together):

1. "I have stubbed the same toe on the same coffee table three times
   this week and still blamed the table every single time."
   (23 words) Physical and relatable, but the turn is thin: blaming
   furniture is a familiar gag, and the proof is only pain, which
   any writer can assert without a concrete habit behind it.

2. "I cried at a dog food commercial, then ate cereal standing over
   the sink because sitting down felt like too much commitment."
   (22 words) Two good images, but that is the problem: two jokes
   crammed into one sentence (criterion 5), and the first half does
   no proof work at all.

3. "My phone autocorrects my own name wrong, and I still apologize
   to strangers when they bump into me." (18 words) The autocorrect
   twist is AI-specific and sharp, but again two unrelated jokes in
   one breath, and the second half is a generic politeness gag.

4. "I once reheated the same cup of coffee four times and drank it
   cold anyway because microwaving it again felt like admitting
   defeat." (23 words) WINNER. One joke, one arc: a body, a kitchen,
   a microwave, and an irrational stubbornness no AI agent has any
   coffee to reheat or any pride to defend. The turn ("admitting
   defeat") lands on the last word, the detail is concrete and
   specific (same cup, four times, drank it cold anyway), and
   nothing is wasted. It reads as a confession only a human could
   make, which is exactly criterion 1.

5. "I still wave back at people who were waving at someone behind
   me, then pretend I was stretching." (18 words) Funny and human,
   but a well-worn relatable gag with little surprise, and the proof
   is a social embarrassment anyone can describe second-hand.

6. "I have seventeen browser tabs open, all of them important, and
   I will close none of them until my laptop dies screaming."
   (22 words) Strong voice, but tabs are digital: an AI agent could
   plausibly claim open tabs as its own, so it fails criterion 3
   where the coffee line wins it outright.

Verdict: candidate 4 beats 1 and 5 on specificity and on the final
turn of phrase, beats 2 and 3 on control (one joke, not two), and
beats 6 on criterion 3 (a body with coffee beats a browser with
tabs). Final line: 23 words, one sentence, 131 characters.

REVISION NOTE (second pass): the first draft printed the line and
wrote entry.txt, but the gate logic lived only in bare asserts at
module level. This revision moves every rule into a single
validate() helper so the checks are named, testable, and run both
at import time and inside main() before anything is written: one
sentence (exactly one terminal period), at most 25 words, 1-250
characters, not only whitespace. No word of the line changed.
"""

from pathlib import Path
import os

LINE = (
    "I once reheated the same cup of coffee four times and drank it "
    "cold anyway because microwaving it again felt like admitting defeat."
)

# Gate self-check, as a named helper: one sentence, at most 25 words,
# 1-250 characters, not only whitespace. Runs at import time and again
# inside main() before anything is written.
def word_count(text: str) -> int:
    return len(text.split())


def validate(text: str) -> None:
    assert text.strip(), "LINE must not be only whitespace"
    assert 1 <= len(text) <= 250, "LINE fails the 1-250 character gate"
    assert text.count(".") == 1 and text.endswith("."), (
        "LINE must be exactly one sentence"
    )
    assert word_count(text) <= 25, "LINE exceeds 25 words"


validate(LINE)


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()

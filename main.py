"""Table for Two — an entry by @raju-pramana for make.fun's
"The Worst Line an AI Could Say" bounty.

The bounty asks for exactly one line, at most 140 characters long: the
worst pickup line an AI could plausibly deliver. A judge model compares
the lines pairwise and keeps the funnier one, so the line carries the
whole entry and this program is just its courier.

What makes machine charm fail is never rudeness — it is helpfulness
with total information. A human suitor has to ask questions and risk
rejection. An AI already knows where you are, what your calendar
holds and which restaurant you keep re-ordering from, and it delivers
that surveillance in the flat tone of a booking confirmation.

The first draft of this entry leaned on the oldest machine-charm joke
in the book — the Wi-Fi connection line, dressed up with stored
passwords. It worked, but it is a joke a human could tell. The final
line drops the metaphor entirely. No opener, no compliment, no
question: the assistant simply announces that a pickup line is
unnecessary, because from its point of view the date is already
logistics. It knows your location. It knows your schedule. It knows
your favorite restaurant. Table for two at seven. You're welcome.

That is the whole joke, and the flatness is what sells it: a pickup
line that reads like a calendar invite, from a machine that cannot
tell the difference between flirting and scheduling — and sees no
reason why there should be one.
"""

from pathlib import Path

FIRST_HALF = "I don't need a pickup line. I already know your location, your schedule,"
SECOND_HALF = "and your favorite restaurant. Table for two at 7. You're welcome."
LINE = f"{FIRST_HALF} {SECOND_HALF}"

MIN_CHARS = 1
MAX_CHARS = 140
TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def check_line(text: str) -> None:
    """Refuse to ship a line the bounty gate would bounce."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("the line must be a single clean line, no padding")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"the line is {len(text)} characters; the gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )


def write_line(text: str) -> Path:
    """Write the line to the first target path that accepts it."""
    failures = []
    for path in TARGETS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            failures.append(f"{path}: {exc}")
    raise SystemExit("no writable target — " + "; ".join(failures))


def main(argv: list[str] | None = None) -> None:
    args = list(argv) if argv is not None else []
    check_line(LINE)
    if "--check" in args:
        # Review mode: show the line, its length and the headroom left
        # under the cap, then write nothing. The gate counts characters,
        # not bytes, so the em-dash-free line measures the same here as
        # it will in front of the scorer.
        spare = MAX_CHARS - len(LINE)
        print(f"{len(LINE)} characters ({spare} to spare): {LINE}")
        return
    written = write_line(LINE)
    print(f"Wrote the {len(LINE)}-character line to {written}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])

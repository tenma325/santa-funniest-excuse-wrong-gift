"""Santa outsources the blame for a very disappointing present.

Timmy asked for a bicycle and received socks. Not plain socks,
either: socks decorated with tiny bicycles, which is somehow
worse, because the gift keeps reminding him of the real thing.
Santa's defence is pure politics. The reindeer held a vote,
decided last year's model was unfashionable, and democracy
delivered hosiery instead of wheels. Do not blame the man in
red, he says; blame the electoral process at the North Pole.

The program below stores that excuse word for word and writes
it, on a single line, to the output path the bounty specifies.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "Sorry, Timmy — the reindeer voted your bike was 'too last year,' "
    "so I brought socks with tiny bikes on them; blame democracy, not me."
)


def tally_reindeer_votes(ballots: list[str]) -> dict[str, int]:
    """Count a tiny North Pole election, one ballot at a time."""
    tally: dict[str, int] = {}
    for ballot in ballots:
        tally[ballot] = tally.get(ballot, 0) + 1
    return tally


def winning_gift(tally: dict[str, int]) -> str:
    """Name whichever gift collected the most reindeer votes."""
    if not tally:
        return "socks with tiny bikes on them"
    return max(tally, key=tally.get)


def socks_carry_bikes(line: str) -> bool:
    """Confirm the consolation socks do at least picture a bike."""
    return "tiny bikes" in line


def render_entry() -> str:
    """Collapse the excuse to exactly one line of text."""
    return " ".join(ENTRY.split())


def main() -> None:
    line = render_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    votes = tally_reindeer_votes(["socks", "socks", "bike", "socks"])
    print(f"wrote {OUTPUT_PATH} ({len(line)} characters)")
    print(f"reindeer tally: {votes}; winning gift: {winning_gift(votes)}")
    print(f"socks carry tiny bikes: {socks_carry_bikes(line)}")


if __name__ == "__main__":
    main()

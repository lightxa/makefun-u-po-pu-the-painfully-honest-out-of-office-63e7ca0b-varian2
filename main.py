"""Painfully honest out-of-office auto-reply (variant 2).

Writes a single honest-but-polite out-of-office sentence to
/output/entry.txt. Deterministic, standard library only, no network.
"""

from pathlib import Path

# The honest truth here is different from variant 1's inbox backlog:
# the sender is away because they finally admitted they were running
# on empty, and are recharging so they can come back properly.
REPLY = (
    "I'm taking this week off because I finally admitted I was "
    "running on empty, so thank you for your patience while I come "
    "back as someone worth emailing."
)


def main() -> None:
    text = REPLY.strip()
    assert 1 <= len(text) <= 200, f"reply is {len(text)} characters"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

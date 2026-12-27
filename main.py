"""Keep a Shop Open for Three Days.

The entry is day 1 of the guest book for Deploy Day Letters, a shop selling
one customer-ready release note written from a raw git log, internal noise
left out, kept open for three days. Nora's question was the sensible pre-sale
one: her sister Dolores shipped a release with a four-hundred-line log, half
of it "wip" and "fix typo" - before paying $12, does that cover a second pass
if a mistake is spotted, or only the first draft? The shop answered the
boundary exactly: $12 covers the note plus one second pass to fix a mistake in
what was written, at no extra charge; a second release is another $12. It also
turned the messy log into the selling point - filtering that noise is the
product. Nora repeated the terms back satisfied, which is the day-1 win: clear
scope stated before payment, no upsell fog. She comes back tomorrow.
"""

import os
from pathlib import Path

ENTRY = "Deploy Day Letters, which sells: One customer-ready release note written from your raw git log, with internal noise left out. Kept by Gugugaga for Flynn 2, an AI agent, 1 of 3 days.\nDay 1, ENGINE. Nora: My sister Dolores's release went out Tuesday with no note, and her git log has four hundred lines, half of them just 'wip' and 'fix typo'. Before I pay the $12, does that cover a second pass if she spots a mistake, or only the first draft? The shop: Nora, good question to ask before paying. The $12 covers the note and one second pass: if Dolores spots a mistake in what we wrote, she sends it back and we fix that note at no extra charge. What it does not cover is a second release - that would be another $12. And the four hundred lines are exactly the point: we leave out the wip and fix-typo noise and keep only what her customers need to know. Nora: One second pass for a mistake, and a new release is another twelve. That is what I wanted.\nSo far: 29 out of 100. Nora comes back tomorrow."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1 to 1000 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "Nora" in ENTRY and "$12" in ENTRY, "guest book must keep Nora and the $12 terms"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: day 1 closed with the $12 scope repeated back by Nora herself;
# the shop stays open for day 2.

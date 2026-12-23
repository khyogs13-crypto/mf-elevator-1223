"""One-line elevator excuse for a make.fun bounty.

Writes exactly one first-person line (<=160 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is absent.
"""

import os

LINE = (
    "I stopped between 8 and 9 to collect the 37 seconds Greg steals "
    "every morning holding my doors for his coffee; consider us even."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    assert LINE.startswith("I "), "entry must be first-person elevator voice"
    assert not (LINE.startswith('"') and LINE.endswith('"')), "no surrounding quotes"
    assert any(ch.isdigit() for ch in LINE), "keep the concrete digit detail"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars, {len(LINE.split())} words to {path}")


if __name__ == "__main__":
    main()

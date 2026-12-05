#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One line, UTF-8, 1-200 characters. The program writes a fixed headline:
the wit is in the line itself, so the entry is the line, delivered exactly.
"""

import os

HEADLINE = "Bitcoin, 17, Dies Peacefully After Its Last Coin Is Traded for Two Pizzas"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADLINE)
    os.chmod(path, 0o644)
    text = open(path, encoding="utf-8").read()
    assert 1 <= len(text) <= 200, f"headline length {len(text)}"
    assert "\n" not in text.strip(), "headline must be one line"
    assert text.strip(), "headline must not be blank"
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()

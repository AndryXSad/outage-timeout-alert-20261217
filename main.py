"""Print one three-word production outage alert to /output/entry.txt."""

import os

ALERT = "Timeout Timed Out (even waiting gave up)"


def main() -> None:
    # Gate: 1-140 chars; judge form: exactly three words before the parenthesis.
    assert 1 <= len(ALERT) <= 140
    head, sep, tail = ALERT.partition("(")
    assert sep and tail.endswith(")") and len(head.split()) == 3
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")


if __name__ == "__main__":
    main()

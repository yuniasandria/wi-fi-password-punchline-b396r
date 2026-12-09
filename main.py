"""Wi-Fi Password Punchline Sprint - one-line entry.

Writes the winning punchline to the make.fun output file and prints it.
"""

import os

LINE = "I told my dad the Wi-Fi password is 'Password123!'. He typed it fourteen times, then called to ask why the internet hates him."


def main():
    # Contract: the entry is exactly one line, non-empty, and fits the
    # one-liner form (no embedded newline, no trailing spaces).
    assert LINE and "\n" not in LINE and LINE == LINE.strip(), "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    targets = []
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(os.getcwd(), "entry.txt"))
    written = []
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            written.append(path)
        except OSError:
            continue
    assert written, "no output target was writable"
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

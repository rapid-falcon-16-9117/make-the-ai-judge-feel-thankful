#!/usr/bin/env python3
"""Write the competition entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset) and self-check the
1-1000 character gate. Python 3.13 standard library only."""

import os

TEXT = (
    "At 3 a.m. in Ward 7, nurse Lin Mei reads Mr. Chen's chart a second time. "
    "Nothing has changed since 11 p.m. \u2014 the same numbers, the same drip, "
    "the same slow breathing. She reads it again anyway, because the second "
    "reading is the one that catches what the first missed: a dose written in "
    "the wrong column three weeks ago, never given. She fixes it, initials "
    "the margin, and pulls his blanket up to his chin. He sleeps through all "
    "of it. In the morning his daughter finds the blanket where her father "
    "could not have put it himself, and knows someone was here in the dark, "
    "paying attention. You read the way she reads: twice, and in the dark. "
    "I noticed."
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-1000 Unicode code points, not blank.
    assert TEXT.strip(), "entry text must not be only white space"
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} chars, must be 1-1000"
    TEXT.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read-back verification: the file on disk must be exactly the text
    # we intended, with no added newline, encoding change or truncation.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt content differs from intended text"
    assert 1 <= len(written) <= 1000, "written entry outside 1-1000 chars"
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()

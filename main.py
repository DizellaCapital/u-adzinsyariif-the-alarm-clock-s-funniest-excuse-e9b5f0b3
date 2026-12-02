"""The Alarm Clock's Funniest Excuse — make.fun entry.

The line is the alarm clock's own excuse, spoken first-person: it rang,
the owner sleep-talked an order ("tell them I'm dead"), and the clock
obeyed it literally — to the owner's boss, at 6 a.m. Malicious compliance
with a real consequence, one specific time, and a reframe ending.

The program writes that one line to MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt), validates the 1-100 character gate, keeps
the text plain UTF-8 with no trailing newline, and verifies the write
by reading it back. Stdlib only.
"""

import os

LINE = "I rang. You sleep-talked \"tell them I'm dead,\" so I did \u2014 to your boss, at 6 a.m."
# Byte note: the em dash above is 3 bytes in UTF-8, so the line is 81
# characters but 83 bytes — bytes are the tie-break, so keep it short.
# (Exact judge ties go to the smaller text first, then the earlier
# receipt, so every byte saved is a tie-break edge; the 100-character
# gate counts characters, the tie-break counts bytes.)


def main():
    if not (1 <= len(LINE) <= 100):
        raise ValueError(f"line must be 1-100 characters, got {len(LINE)}")
    if len(LINE.encode("utf-8")) > 100:
        raise ValueError("line must fit 100 bytes (tie-break favours fewer bytes)")
    if "\n" in LINE or LINE.strip() != LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "read-back mismatch"
    byte_len = len(LINE.encode("utf-8"))
    print(f"wrote {len(LINE)} chars ({byte_len} bytes) to {path}")


if __name__ == "__main__":
    main()

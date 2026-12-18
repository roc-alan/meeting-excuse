"""Write the funniest excuse for missing a meeting to entry.txt.

One English sentence, at most 20 words, that an employee could
actually say to their boss: the meeting about reducing meetings
that ran long enough to prove its own point, and swallowed the
next meeting whole.
"""

import os

LINE = (
    "Sorry, I was stuck in a meeting about reducing meetings, "
    "and it ran long enough to prove its own point."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

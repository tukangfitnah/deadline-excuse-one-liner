"""Write the entry line to /output/entry.txt.

One line, 98 characters: the funniest excuse a human gives for
missing a deadline, for make.fun's "The Funniest Deadline Excuse"
bounty. Stdlib only, no network, no clock, no randomness: two runs
write byte-identical output.
"""
# Output contract: entry.txt holds the line plus one trailing newline (101 bytes total).

import os

LINE = "My dog didn't eat my report \u2014 he unionized the printer, and now they both refuse to work overtime."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

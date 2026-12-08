"""Entry for the make.fun bounty "The Office One-Liner Open".

Writes the one-line office joke to entry.txt.
"""

import os

# One line, no setup: the job ad is the setup.
ENTRY_TEXT = "My job description said 'other duties as assigned' - nobody warned me that meant my whole personality."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(out_path)


if __name__ == "__main__":
    main()

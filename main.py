#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt."""

import os
# Writing the entry text directly keeps the submission focused.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("Your Honor, Exhibit A Is Typing\n")


if __name__ == "__main__":
    main()

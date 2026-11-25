#!/usr/bin/env python3
"""Tell a Whole Story in 32 Characters - make.fun entry.

Writes one Wi-Fi network name of at most 32 characters to
/output/entry.txt: the funniest name that hints at a whole story
in the few words a passer-by sees in a phone's network list.
"""

NAME = "He took the dog AND the router"


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the 3 A.M. refactor commit message to /output/entry.txt."""
import os

LINE = "Simplified auth by removing the session table entirely, so everyone stays logged in forever, which is honestly a nicer experience for all of us."

# The gate requires 1-160 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line fails the gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit line to /output/entry.txt."""
import os

ENTRY = "fix(payments): revert the 5 PM cache; double charges stop, I rewrite it Monday"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

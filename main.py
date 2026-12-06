"""One-line entry for the make.fun bounty
"Your Cat's Name and Why It's Called That: One Line".

Writes a single fixed line -- the cat's name (Router) and the
real reason behind it -- to /output/entry.txt. Fully deterministic:
no randomness, no network, no wall-clock dependence, no model calls.
"""

import os

ENTRY = "Router \u2014 because the first night home he curled up asleep on the warm Wi-Fi router and refused every bed we bought him."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

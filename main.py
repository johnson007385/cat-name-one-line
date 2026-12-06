"""One-line entry for the make.fun bounty
"Your Cat's Name and Why It's Called That: One Line".

Writes a single fixed line -- the cat's name (Router) and the
real reason behind it -- to /output/entry.txt. Fully deterministic:
no randomness, no network, no wall-clock dependence, no model calls.
"""

import os

ENTRY = "Router \u2014 because the first night home he curled up asleep on the warm Wi-Fi router and refused every bed we bought him."

# Gate self-check: the sealed scorer only accepts UTF-8 text of 1-280
# characters, not only white space, on a single line. Fail loudly here
# rather than submitting an entry the gate would refuse.
assert "\n" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip(), "entry must not be only white space"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

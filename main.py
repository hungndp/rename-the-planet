"""Rename the Planet — make.fun entry.

Writes one line to /output/entry.txt: a funny new name for a planet
of our solar system, plus the why, in a single breath.
"""

# The setup states the planet's own trait (Jupiter's gravity eats the
# asteroids headed for Earth); the punch is the new name, landing last.
SETUP = "It eats every asteroid headed for Earth and never complains, so Jupiter is now"
PUNCH = "The Bouncer."


def build_line(setup, punch):
    """Assemble the entry line and validate it against the gate."""
    line = f"{setup} {punch}"
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    return line


if __name__ == "__main__":
    import os

    entry = build_line(SETUP, PUNCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)

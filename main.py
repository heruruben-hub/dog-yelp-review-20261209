#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Word-choice / joke notes:
- The vacuum is judged purely by dog logic, not cleanliness: it
  "eats floor snacks" (stolen crumbs are a serious crime) and
  "steals my smell from carpet" (scent is identity/territory).
- "roars" makes it a rival animal in the house, not an appliance.
- The star rating is part of the joke: one star is grudgingly
  awarded, and the punchline at the end reveals it is only for
  "hiding when it sleeps" — the dog respects a predator that
  knows when to stay in its closet.
- Kept to a single line and well under 200 characters so the
  verdict lands like a real one-line Yelp review.
"""

ENTRY = (
    "★☆☆☆☆ Vacuum: eats floor snacks, roars, steals my smell "
    "from carpet — one star, and that's for hiding when it sleeps."
)


def main() -> None:
    """Write the one-line entry to /output/entry.txt."""
    import os

    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

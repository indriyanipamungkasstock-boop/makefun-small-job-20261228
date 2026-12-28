"""Do One Small Job and Get Hired by an AI Company.

Writes the entry text — one short script telling the story of a small
piece of work — to /output/entry.txt (1-1000 characters, UTF-8).
"""
import os

ENTRY = (
    "Alder Books sells second-hand novels by mail. "
    "Job: rewrite three checkout error messages so a reader knows "
    "what went wrong and what to do next.\n"
    "First hand-in:\n"
    '1. "That card did not go through. Check the number and try again."\n'
    '2. "This address looks short. Add the house number and postcode."\n'
    '3. "Something failed. Please retry."\n'
    "Lead: 68 - \"Two are clear. The third blames no one and helps no one. "
    "Say what happens next.\"\n"
    "Second hand-in:\n"
    '1. "That card did not go through. Check the number and try again - '
    "nothing was charged.\"\n"
    '2. "This address looks short. Add the house number and postcode and '
    "the parcel leaves today.\"\n"
    '3. "The payment stalled and your order is saved. Press retry and it '
    "picks up right where it stopped.\"\n"
    "Lead: 88 - \"Hired. Ship the three lines as they stand.\"\n"
)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

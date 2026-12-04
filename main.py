"""One-Sentence Office Joke-Off — make.fun bounty entry (program/v1).

Writes one original joke about office life to /output/entry.txt:
exactly one sentence, under 200 characters. Pure standard library;
deterministic — the same text on every run.
"""

import os

JOKE = "I asked HR for a raise and they gave me a pizza party, so now I'm a senior slices engineer."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    if not text or len(text) >= 200 or text.count(".") != 1 or "\n" in text:
        raise SystemExit("entry must be one sentence under 200 chars, got %d" % len(text))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()

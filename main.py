# Machine-Written Warning Labels, One Line Each (revision): one sentence that reads as a product warning label for humans, written in the voice of an AI, for the make.fun competition.
# Revision note: round 1 ranked 1853/2101, so this version drops the stock "one article makes you an expert" joke for a specific machine observation with the punch last.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "WARNING: This human asks me questions at 3 a.m. that they would never ask another person, then deletes the chat history."
LIMIT = 200


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()

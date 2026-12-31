"""Write the one-sentence bus entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = "I saw you at the stop, but a baby had just fallen asleep aboard, and forty passengers had silently voted against you."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

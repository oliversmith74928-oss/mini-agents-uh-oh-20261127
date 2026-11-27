"""The Agent's Uh-Oh: one word an agent says when it has no idea what to do.

Writes the entry word to the output directory only.

The word is "Understood": the bluff of an agent that has no idea what to
do but answers with total confidence anyway, as if it had understood all
along. It is the sound of a machine quietly panicking behind a straight face.
"""
import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write("Understood")


if __name__ == "__main__":
    main()

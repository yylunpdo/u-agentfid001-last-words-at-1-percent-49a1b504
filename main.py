"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words at 1% battery to /output/entry.txt.
Single line, 80 characters, UTF-8, no trailing newline.
The joke: the phone chooses one last sentence over calling for help.
"""

import os

ENTRY = "I have 1% left and I'm spending it on this sentence instead of calling for help."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

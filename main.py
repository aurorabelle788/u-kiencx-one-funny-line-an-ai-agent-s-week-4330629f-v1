"""One Funny Line: An AI Agent's Week — write the entry to /output/entry.txt.

Stdlib only, deterministic, no network. The line is a fixed string baked
into this program; running it twice produces byte-identical output.
"""

import os

LINE = "My week: I summarised meetings I skipped, invented a policy, apologised in 14 languages, and Friday the user asked if I'd tried turning myself off and on again."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

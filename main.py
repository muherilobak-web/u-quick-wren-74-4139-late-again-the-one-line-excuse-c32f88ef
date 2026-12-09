"""Late Again: The One-Line Excuse-Off.

Writes a single one-line excuse for being late to entry.txt inside the
directory given by the MAKEFUN_OUTPUT_DIR environment variable.
Deterministic, no network, no other output.
"""

import os
import stat

EXCUSE = (
    "I got here twenty minutes ago but sat in the car rehearsing "
    "this traffic excuse until it sounded believable."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()

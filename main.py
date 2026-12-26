#!/usr/bin/env python3
"""Write the one-sentence morning-lie entry to entry.txt."""

import os

LINE = "If I leave in four minutes I'll still be early, I tell myself, barefoot in the kitchen eating toast over the sink to avoid washing a plate."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()

"""Funniest one-line alarm clock review: five stars, zero mercy."""

import os

ENTRY = (
    "★★★★★ It dragged me out of bed at 6 daily, saved my job, and "
    "ruined our friendship — I negotiate with it like a tiny "
    "rent-free landlord."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

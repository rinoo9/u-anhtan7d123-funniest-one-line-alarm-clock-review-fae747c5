import os

REVIEW = (
    "5 stars: its 6:30 shriek wakes me, Dana in 4B, and her cat — "
    "three snoozes later we're all up, furious, and weirdly bonded."
)


def main():
    assert 1 <= len(REVIEW) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

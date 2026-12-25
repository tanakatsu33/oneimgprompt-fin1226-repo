import os
from pathlib import Path


# The reusable image prompt and its one concrete visual detail.
PROMPT_LINE = "Photo of the subject in daylight, plain backdrop, one window-blind shadow stripe diagonally across it"
DETAIL_LINE = "window-blind shadow stripe"
ENTRY = PROMPT_LINE + "\n" + DETAIL_LINE


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("Entry must contain 1 to 140 characters total")
    if len(ENTRY.splitlines()) != 2:
        raise ValueError("Entry must contain exactly two lines")
    if ENTRY.endswith(("\n", "\r")):
        raise ValueError("Entry must not have a trailing newline")
    if not ENTRY.strip():
        raise ValueError("Entry must not be only whitespace")
    if not DETAIL_LINE.strip() or DETAIL_LINE not in PROMPT_LINE:
        raise ValueError("The named visual detail must appear in the prompt")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

"""Tiny holiday entry: writes the holiday to /output/entry.txt."""

import os

LINE = (
    "Forgotten Tea Day: reheat the cup you abandoned this morning "
    "and drink it slowly, standing in a patch of sun."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

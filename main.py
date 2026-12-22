"""Your Phone at 3%: one original funny sentence, at most 140 characters."""

import os

LINE = (
    "I'm at 3%, holding your login code, boarding pass, and ride's plate "
    "hostage — bring USB-C, no flashlight, and nobody gets logged out."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"{len(LINE)}/140 chars -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()

"""Write one tiny invented holiday to the make.fun entry file."""
import os
from pathlib import Path

LINE = "Jar Fairy Day — Secretly loosen one stubborn jar lid, then let the next person feel mighty."


def output_path() -> Path:
    if os.environ.get("ENTRY_OUTPUT"):
        return Path(os.environ["ENTRY_OUTPUT"])
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> Path:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return path


if __name__ == "__main__":
    main()

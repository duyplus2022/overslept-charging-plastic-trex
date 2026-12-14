import os
from pathlib import Path

ENTRY = "I overslept because my toddler unplugged my phone at 2% so his plastic T-Rex could charge."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    temporary = output_dir / "entry.txt.tmp"
    temporary.write_text(ENTRY, encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

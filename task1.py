import argparse
import shutil
import sys
from pathlib import Path


def copy_recursive(src_dir: Path, dst_root: Path) -> None:
    try:
        for item in src_dir.iterdir():
            if item.is_dir():
                copy_recursive(item, dst_root)
            elif item.is_file():
                ext = item.suffix.lower().lstrip(".") or "no_ext"
                target_dir = dst_root / ext
                try:
                    target_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, target_dir / item.name)
                except OSError as exc:
                    print(f"Cannot copy {item}: {exc}", file=sys.stderr)
    except OSError as exc:
        print(f"Cannot access {src_dir}: {exc}", file=sys.stderr)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Recursively copy files into folders by extension."
    )
    parser.add_argument("source", help="Source directory")
    parser.add_argument("destination", nargs="?", default="dist", help="Destination directory")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    src_dir = Path(args.source)
    dst_dir = Path(args.destination)

    if not src_dir.exists() or not src_dir.is_dir():
        print(f"Source directory does not exist: {src_dir}", file=sys.stderr)
        sys.exit(1)

    copy_recursive(src_dir, dst_dir)


if __name__ == "__main__":
    main()

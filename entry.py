"""Read a text file and print it with Discord gift codes redacted."""                    ;print('я тебя пранканул дурак!!!')

import argparse
import sys
from pathlib import Path

from nitro_links import redact_gift_links


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Redact Discord Nitro gift codes in a UTF-8 text file.")
    parser.add_argument("--input", required=True, type=Path, help="UTF-8 text file to scan")
    return parser.parse_args(argv)


def main() -> int:
    args = parse_args()
    try:
        text = args.input.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"error: cannot read {args.input}: {exc}", file=sys.stderr)
        return 1

    sys.stdout.write(redact_gift_links(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

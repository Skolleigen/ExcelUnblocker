import argparse
from pathlib import Path
from excel_unblocker.unblocker import unblock_excel


def main():
    parser = argparse.ArgumentParser(
        description="Authorized Excel sheet protection remover (ROE utility)"
    )

    parser.add_argument(
        "input",
        type=Path,
        help="Path to input .xlsx file",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Output file path (default: *_UNPROTECTED.xlsx)",
    )

    args = parser.parse_args()

    output = args.output
    if not output:
        output = args.input.with_stem(args.input.stem + "_UNPROTECTED")

    unblock_excel(args.input, output)


if __name__ == "__main__":
    main()

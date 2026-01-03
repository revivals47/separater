import argparse
from pathlib import Path

from .core import DemucsRequest, run_demucs


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="demucs_cli",
        description="Minimal CLI wrapper around Demucs.",
    )
    parser.add_argument(
        "input",
        type=Path,
        help="Input file or directory.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Output directory.",
    )
    parser.add_argument(
        "-m",
        "--model",
        default="htdemucs",
        help="Demucs model name (default: htdemucs).",
    )
    parser.add_argument(
        "--stems",
        choices=["all", "vocals"],
        default="all",
        help="Stems mode: all or vocals (default: all).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the demucs command without running it.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose structured logs.",
    )
    args = parser.parse_args(argv)

    req = DemucsRequest(
        input_path=args.input,
        output_dir=args.output,
        model=args.model,
        stems=args.stems,
        dry_run=args.dry_run,
        verbose=args.verbose,
    )
    return run_demucs(req)


if __name__ == "__main__":
    raise SystemExit(main())

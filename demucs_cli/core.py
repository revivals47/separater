import json
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from shutil import which


@dataclass(frozen=True)
class DemucsRequest:
    input_path: Path
    output_dir: Path | None = None
    model: str = "htdemucs"
    stems: str = "all"  # "all" or "vocals"
    dry_run: bool = False
    verbose: bool = False


def log(event: str, verbose: bool, **fields: object) -> None:
    record = {"event": event, **fields}
    if verbose or record.get("level") in {"error"}:
        print(json.dumps(record, ensure_ascii=True))


def build_demucs_command(req: DemucsRequest) -> list[str]:
    cmd: list[str] = [sys.executable, "-m", "demucs"]
    if req.output_dir:
        cmd.extend(["-o", str(req.output_dir)])
    if req.model:
        cmd.extend(["-n", req.model])
    if req.stems == "vocals":
        cmd.extend(["--two-stems", "vocals"])
    cmd.append(str(req.input_path))
    return cmd


def run_demucs(req: DemucsRequest) -> int:
    """
    Execute Demucs with preflight checks. A GUI can import this function,
    populate DemucsRequest from UI inputs, and call it directly.
    """
    if not req.input_path.exists():
        log("error", True, level="error", message="missing input file", path=str(req.input_path))
        return 2

    try:
        import demucs  # noqa: F401
    except Exception:
        log("error", True, level="error", message="demucs not found in this Python environment")
        return 3

    if which("ffmpeg") is None:
        log("error", True, level="error", message="ffmpeg not found in PATH")
        return 4

    if req.output_dir and not req.dry_run:
        req.output_dir.mkdir(parents=True, exist_ok=True)

    cmd = build_demucs_command(req)
    if req.dry_run:
        log("dry_run", req.verbose, command=" ".join(cmd))
        return 0

    log("start", req.verbose, command=" ".join(cmd))
    result = subprocess.run(cmd)
    if result.returncode != 0:
        log("error", True, level="error", message="demucs failed", exit_code=result.returncode)
    else:
        log("success", req.verbose, exit_code=0)
    return result.returncode


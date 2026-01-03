# Demucs CLI Wrapper

Minimal, CLI-first wrapper for Demucs.

## Usage

Run against a file or directory:

```bash
python -m demucs_cli input.wav
python -m demucs_cli /path/to/folder
```

Common options:

```bash
python -m demucs_cli input.wav -o /tmp/out
python -m demucs_cli input.wav --model htdemucs
python -m demucs_cli input.wav --stems vocals
python -m demucs_cli input.wav --dry-run
```

## Notes

- Uses the Demucs CLI via the current Python interpreter.
- No external dependencies beyond Demucs and the standard library.


# Demucs CLI Wrapper

Minimal, CLI-first wrapper for Demucs.

## Project Intent

This project provides a clean, minimal CLI wrapper around Demucs, with a
future goal of offering a globally friendly GUI. The CLI is designed to be
stable and scriptable, while the core execution logic is kept importable so
that a GUI can call it directly.

## Project Intent (日本語)

このプロジェクトはDemucsのためのシンプルで最小限のCLIラッパーです。
将来的には、世界的に使いやすいGUIを提供することを目的としています。
CLIは安定性とスクリプトからの使いやすさを重視し、コアの実行ロジックは
GUIから直接呼び出せるように分離しています。

## Project Intent (Español)

Este proyecto ofrece un CLI limpio y mínimo para Demucs, con el objetivo
futuro de proporcionar una GUI fácil de usar a nivel global. El CLI está
diseñado para ser estable y utilizable en scripts, mientras que la lógica
central de ejecución se mantiene importable para que una GUI la invoque
directamente.

## Project Intent (Français)

Ce projet fournit un CLI propre et minimal pour Demucs, avec l’objectif
futur de proposer une interface graphique conviviale à l’échelle mondiale.
Le CLI est conçu pour être stable et scriptable, tandis que la logique
d’exécution principale reste importable afin qu’une GUI puisse l’appeler
directement.

## Project Intent (简体中文)

本项目提供一个干净、极简的 Demucs CLI 封装，未来目标是提供全球通用、
易于使用的 GUI。CLI 强调稳定性与脚本化使用，核心执行逻辑保持可导入，
以便 GUI 可以直接调用。

### Future GUI Note

A GUI can import `demucs_cli.core.DemucsRequest` and `demucs_cli.core.run_demucs`,
populate a request from UI inputs (file picker, model selection, output folder),
and execute the same logic used by the CLI without duplicating functionality.

### Future GUI Note (日本語)

GUIは `demucs_cli.core.DemucsRequest` と `demucs_cli.core.run_demucs` を
インポートし、UI入力（ファイル選択、モデル選択、出力先）からリクエストを
構築して、CLIと同じ処理を直接呼び出せます。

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

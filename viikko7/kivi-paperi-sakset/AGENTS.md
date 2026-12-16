# Repository guidance

- This is a small, dependency-free Python project. `.python-version` and `pyproject.toml` require Python 3.14+.
- `src/index.py` is the interactive entry point. Modules in `src/` use flat imports, so run the entry-point script rather than `python -m src.index`.
- Game flow is implemented by `KiviPaperiSakset` (template method); `pelitehdas.py` chooses the player-vs-player, basic AI, or improved AI implementation. Keep shared round/score behavior in the base class and opponent behavior in subclasses/AI modules.
- The accepted moves are `k`, `p`, and `s`; an invalid move ends the game. The improved AI has a fixed memory size of 10 in `kps_parempi_tekoaly.py`.
- No test files or test/lint/typecheck configuration are present. `pytest` is mentioned only in `.gitignore`; verify changes by running the game or focused Python checks unless a test suite is added.
- Reuse the existing game logic and classes as much as possible. Do not reimplement the rock-paper-scissors game logic when building the web interface.
- If the application runs on macOS, do not use port 5000 because it is reserved. Prefer port 8000.
- Keep the original game architecture working. Do not modify the backup directory `../kivi-paperi-sakset-original`.
- Use uv for running the project and managing dependencies. Run the game with `uv run python src/index.py`.

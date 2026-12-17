# Repository guidance

- This is a small Python project using Flask for its web interface. `.python-version` and `pyproject.toml` require Python 3.14+; manage dependencies with `uv`.
- `src/index.py` is the interactive CLI entry point; run it with `uv run python src/index.py`. `src/web.py` starts the Flask interface with `uv run python src/web.py` on port 8000. Modules in `src/` use flat imports, so run entry-point scripts rather than `python -m src.*`.
- Game flow is implemented by `KiviPaperiSakset` (template method); `pelitehdas.py` chooses the player-vs-player, basic AI, or improved AI implementation. Keep shared round/score behavior in the base class and opponent behavior in subclasses/AI modules.
- The accepted moves are `k`, `p`, and `s`; an invalid move ends the game. The improved AI has a fixed memory size of 10 in `kps_parempi_tekoaly.py`.
- No test files or test/lint/typecheck configuration are present. `pytest` is mentioned only in `.gitignore`; verify changes by running the game or focused Python checks unless a test suite is added.
- Reuse the existing game logic and classes as much as possible. Do not reimplement the rock-paper-scissors game logic when building the web interface.
- The web interface runs on port 8000; do not use port 5000.
- Keep the original game architecture working. Do not modify the backup directory `../kivi-paperi-sakset-original`.
- Use uv for running the project and managing dependencies. Run the CLI game with `uv run python src/index.py` and the web game with `uv run python src/web.py`.

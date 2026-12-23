# Contributing to Wednesday Platformer

Thanks for your interest in contributing! Whether you're adding a new level, fixing a bug, or building a fun mechanic, contributions are welcome.

## Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/MustD/arcade.git
   cd arcade
   ```
2. Install dependencies and run the game with [uv](https://docs.astral.sh/uv/):
   ```bash
   uv sync
   uv run platformer
   ```

## Making Changes

- Create a feature branch from `main`:
  ```bash
  git checkout -b feat/my-new-level
  ```
- Keep changes focused and small (e.g., new levels in `src/platformer/levels.py`, mechanics in `src/platformer/main.py` or `src/platformer/entities.py`).
- If you add third-party assets, make sure they are permissively licensed (e.g., CC0) and document their attribution in `assets/LICENSE.txt`.

## Before Opening a Pull Request

Run a quick check to make sure everything compiles and loads cleanly:

```bash
uv run python -m compileall -q src
uv run platformer
```

Then open a Pull Request describing what you changed and how to test it.

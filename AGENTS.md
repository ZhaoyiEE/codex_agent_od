# Repository Guidelines

## Project Structure & Module Organization
This repository is currently minimal (no source files yet). Use the structure below as the default layout when adding code:
- `src/`: application or library source code
- `tests/`: automated tests mirroring `src/` modules
- `assets/`: static files (images, fixtures, sample data)
- `docs/`: design notes, architecture decisions, usage docs

Keep modules focused and small. Prefer grouping by feature (for example, `src/auth/`, `src/api/`) over large utility dumps.

## Build, Test, and Development Commands
No build system is committed yet. When introducing one, expose standard entry points and document them in this file:
- `npm run dev` or `make dev`: run local development workflow
- `npm test` or `make test`: run full test suite
- `npm run lint` or `make lint`: run static checks
- `npm run build` or `make build`: create production artifacts

If a command is added, ensure it works from repository root.

## Coding Style & Naming Conventions
- Indentation: 2 spaces for frontend configs (JSON/YAML), 4 spaces for Python.
- Naming: `snake_case` for Python files, `kebab-case` for CLI/config files, `PascalCase` for classes, `camelCase` for variables/functions in JS/TS.
- Keep functions single-purpose and prefer explicit types/contracts where supported.
- Add a formatter/linter early (for example, `ruff`/`black` for Python or `eslint`/`prettier` for JS/TS) and run it before PRs.

## Testing Guidelines
- Place tests under `tests/` with names like `test_<module>.py` or `<module>.test.ts`.
- Include unit tests for new logic and regression tests for bug fixes.
- Target meaningful coverage for critical paths (authentication, persistence, API boundaries).

## Commit & Pull Request Guidelines
- Follow Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`.
- Keep commits scoped and atomic.
- PRs should include: summary, rationale, testing notes, and linked issue (`Closes #123`) when applicable.
- Include screenshots or sample output for UI/CLI behavior changes.

## Security & Configuration Tips
- Never commit secrets. Use `.env` files locally and commit only `.env.example`.
- Pin key dependency versions and review updates before merging.

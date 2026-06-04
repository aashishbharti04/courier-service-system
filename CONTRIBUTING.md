# Contributing to Courier Service System

First off — thank you for taking the time to contribute! 🎉 This project is open
source and welcomes contributions of all kinds: bug reports, feature ideas,
documentation, and code.

By participating, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

## Ways to Contribute

- 🐛 **Report bugs** using the [bug report template](.github/ISSUE_TEMPLATE/bug_report.md).
- 💡 **Suggest features** using the [feature request template](.github/ISSUE_TEMPLATE/feature_request.md).
- 📖 **Improve documentation** in `README.md` or `docs/`.
- 🧑‍💻 **Submit code** via a pull request.

## Development Setup

```bash
git clone https://github.com/aashishbharti04/courier-service-system.git
cd courier-service-system

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -e ".[dev]"
```

Run the app with the zero-config SQLite backend:

```bash
courier-service
```

See [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md) for a deeper guide.

## Before You Open a Pull Request

Please make sure all checks pass locally:

```bash
ruff check .          # lint
black --check .       # formatting
mypy                  # type checking
pytest                # tests
```

The same checks run in CI on every pull request.

### Pull Request Guidelines

1. **Branch** off `main` with a descriptive name (e.g. `feat/order-status`, `fix/login-edge-case`).
2. **Keep changes focused** — one logical change per PR.
3. **Add tests** for new behavior and bug fixes.
4. **Update docs** (README/`docs/`) and `CHANGELOG.md` under an _Unreleased_ heading.
5. **Write a clear description** using the PR template; link any related issues.

## Coding Standards

- **Style:** [black](https://github.com/psf/black) (line length 100).
- **Linting:** [ruff](https://github.com/astral-sh/ruff).
- **Types:** add type hints; `mypy` must pass.
- **Architecture:** respect the layering — `cli → services → repositories → database`.
  Put SQL only in `repositories/`, business rules in `services/`, and rendering in `ui.py`.
- **Security:** never concatenate user input into SQL; always use parameter binding.
- **Commits:** clear, present-tense messages (e.g. "Add order status field").

## Reporting Security Issues

Please **do not** open public issues for security vulnerabilities. See
[SECURITY.md](SECURITY.md) for responsible disclosure instructions.

## Questions?

Open a [discussion or issue](https://github.com/aashishbharti04/courier-service-system/issues),
or reach out via the contacts in the README. Happy shipping! 📦

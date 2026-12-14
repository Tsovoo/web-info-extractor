
# AGENTS.md

## 1. Project Goal

Build a simple Python web information extractor.

The application accepts a webpage URL and extracts:
- The webpage title.
- Valid HTTP and HTTPS hyperlinks.
- The number of unique hyperlinks.

## 2. Development Tools

- Python 3.12
- uv for environment and dependency management
- requests for HTTP requests
- beautifulsoup4 for HTML parsing
- pytest for automated testing
- Ruff for code quality

## 3. Project Structure

- pyproject.toml: Project configuration and dependencies.
- uv.lock: Locked dependency versions.
- src/web_info_extractor/: Main application package.
- tests/: Automated tests.
- README.md: Project documentation.
- AGENTS.md: Coding Agent instructions.

## 4. Coding Standards

- Follow PEP 8 conventions.
- Use descriptive variable and function names.
- Use type hints.
- Keep functions small and focused.
- Handle HTTP errors appropriately.
- Always set an HTTP request timeout.
- Separate HTML parsing from HTTP fetching.
- Avoid unnecessary dependencies.
- Keep core business code under 150 lines.

## 5. Coding Agent Instructions

- Inspect existing files before making changes.
- Follow the project structure and coding standards.
- Explain the implementation plan before major changes.
- Make small and focused modifications.
- Do not overwrite existing files without checking them.
- Do not manually modify uv.lock.
- Do not claim tests passed unless they were actually executed.
- Report errors and explain corrections.
- Automated tests must not depend on real websites.
- Do not add GUI or web server functionality.

## 6. Project Structure

The project uses a src layout:

```text
web-info-extractor/
├── AGENTS.md
├── pyproject.toml
├── uv.lock
├── .pre-commit-config.yaml
├── src/
│   └── web_info_extractor/
│       ├── __init__.py
│       ├── parser.py
│       └── extractor.py
└── tests/
    ├── test_cli.py
    ├── test_extractor.py
    └── test_parser.py
```

## 7. Testing Requirements

- Use pytest for automated testing.
- Tests must not depend on real website availability.
- Use Mock, Fake, or Stub for HTTP requests.
- Test normal behavior, missing titles, invalid links,
  duplicate links, and HTTP errors.
- Do not use pragma: no cover or artificial coverage exclusions.
- Maintain 100% statement coverage.
- Maintain at least 50% branch coverage.

Run tests:

```bash
uv run pytest -v
```

Run coverage:

```bash
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

## 8. Code Quality

Use Ruff for linting and formatting.

Run lint:

```bash
uv run ruff check .
```

Run format check:

```bash
uv run ruff format --check .
```

## 9. Pre-commit Requirements

Use pre-commit to automatically check code before Git commits.

Install Git hooks:

```bash
uv run pre-commit install
```

Run all hooks:

```bash
uv run pre-commit run --all-files
```

Both Ruff lint and Ruff format hooks must pass.

## 10. Development Workflow

- Use uv to manage dependencies and the Python environment.
- Keep uv.lock synchronized with pyproject.toml.
- Keep runtime dependencies separate from development dependencies.
- Write meaningful tests for every new feature.
- Run pytest, Ruff, and pre-commit before committing.
- Use meaningful Git commit messages.
- Do not commit virtual environments, coverage files,
  passwords, API keys, or other sensitive information.
- Keep business logic simple and maintainable.
- Keep core business code within 150 lines where practical.

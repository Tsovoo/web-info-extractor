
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

# Playwright E2E Test Suite

A Python-based end-to-end test suite for the Playwright TodoMVC demo application. It uses Playwright, pytest, and the pytest-playwright plugin to verify common user workflows in a real browser.

## What is tested

- Adding a single todo
- Adding multiple todos
- Rejecting empty todo input
- Editing an existing todo
- Completing a todo
- Updating the remaining-item count
- Filtering active todos
- Filtering completed todos
- Viewing all todos
- Verifying todo persistence after page reload
- Deleting one todo
- Deleting all todos

## Requirements

- Python 3.11 or later
- Internet access to load the demo application

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```powershell
pip install -r requirements.txt
```

Install the Chromium browser used by the tests:

```powershell
playwright install chromium
```

On Linux CI environments, install browser system dependencies as well:

```bash
playwright install --with-deps chromium
```

## Run the tests

Run the test suite in headless mode:

```bash
pytest -v
```

Run the tests with an HTML report:

```bash
pytest tests/ --html=report.html --self-contained-html -v
```

To see the browser while tests run:

```bash
pytest --headed -v
```

## Project structure

```text
.
├── .github/workflows/test.yml  # GitHub Actions workflow
├── conftest.py                 # Shared Playwright fixtures
├── requirements.txt            # Python dependencies
└── tests/                      # End-to-end test cases
```

## Continuous integration

GitHub Actions runs the tests on pushes to `main` and on pull requests targeting `main`. The workflow installs Chromium and uploads the HTML test report as an artifact, including when tests fail.

## Test application

The suite currently targets the public Playwright TodoMVC demo at:

`https://demo.playwright.dev/todomvc`

The application URL is configured in `conftest.py`.

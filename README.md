# Playwright E2E Test Suite

![Playwright Tests](https://github.com/sidd-24/playwright-e2e-suite/actions/workflows/test.yml/badge.svg)

A Python-based end-to-end test suite for the Playwright TodoMVC demo application. It uses Playwright, pytest, and the pytest-playwright plugin to verify common user workflows in a real browser.

![The TodoMVC demo app with three todos, one of them completed](docs/app-under-test.png)

*The public demo app that the tests check.*

## What is tested

16 tests cover these behaviours:

- Adding a single todo
- Adding multiple todos
- Rejecting empty input and input of spaces only
- Editing an existing todo, and cancelling an edit with Escape
- Completing a todo
- Marking all todos as complete
- Updating the remaining-item count
- Filtering active todos
- Filtering completed todos
- Viewing all todos
- Keeping todos and their completed state after a page reload
- Deleting one todo
- Deleting all todos
- Clearing completed todos

The tests compare the exact todos on the page, not only how many there are. A bug that deletes the wrong todo would pass a test that only counts them.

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

The suite also passes in Firefox and WebKit (the engine behind Safari):

```bash
playwright install firefox webkit
pytest --browser firefox --browser webkit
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

GitHub Actions runs the tests on pushes to `main` and on pull requests targeting `main`. The workflow installs Chromium and uploads the HTML test report as an artifact, including when tests fail. For each failed test the artifact also holds a Playwright trace, a step-by-step recording of the page that opens with `playwright show-trace trace.zip`.

## Test application

The suite currently targets the public Playwright TodoMVC demo at:

`https://demo.playwright.dev/todomvc`

The application URL is configured in `conftest.py`.

# PytestCars

PytestCars is a Python test automation project that combines:

- UI testing with Playwright and Pytest
- API testing with Playwright's API request context
- Page Object Model-style UI abstractions
- Environment and test-data loading through JSON files
- HTML, HTML Plus, video, screenshot, logging, and optional Allure reporting

The project currently targets CarGurus for UI scenarios and JSONPlaceholder for API scenarios.

## Table of contents

- [Architecture](#architecture)
- [Project structure](#project-structure)
- [Environment setup](#environment-setup)
- [Configuration](#configuration)
- [Running tests](#running-tests)
- [Reports and artifacts](#reports-and-artifacts)
- [Test coverage](#test-coverage)
- [Module reference](#module-reference)
- [Adding tests](#adding-tests)
- [Troubleshooting and current conventions](#troubleshooting-and-current-conventions)

## Architecture

The test suite is organized around three reusable layers:

```text
pytest test entry points
        |
        +-- tests/ui/ ---- Page interactions ---- pages/ + components/
        |                         |
        |                         +-- tests/conftest.py supplies Playwright Page/Browser
        |
        +-- tests/api/ ---- HTTP resource wrappers ---- api/
                                  |
                                  +-- tests/conftest.py supplies APIRequestContext

shared support:
config/env_data.json + config/get_env_data.py + utils/get_data.py
data/*.json
utils/create_logs.py
pytest.ini
.env
```

### UI test flow

1. Pytest discovers tests under `tests/` as configured by `pytest.ini`.
2. `tests/conftest.py` creates a Playwright browser, context, and page.
3. The UI test loads a URL from `config/env_data.json`.
4. Page classes expose business actions and locate elements for the test.
5. The test verifies the browser title, page content, validation messages, dialogs, or popups.
6. Pytest HTML Plus and HTML reports are generated; browser video recording is stored under `reports/videos/`.

### API test flow

1. `api_request_context` is created as a Playwright API session with an environment-specific base URL.
2. A resource client (`PostsAPI`, `UsersAPI`, or `CommentsAPI`) extends `BaseAPIClient`.
3. The resource client sends HTTP requests and returns a Playwright `APIResponse`.
4. Tests validate status codes, headers, response payloads, timing, CRUD behavior, and invalid IDs.
5. API calls and response details are written to `logs/logs.txt`.

## Project structure

```text
PytestCars/
|-- .env                         # Local environment variables loaded by python-dotenv
|-- .venv/                       # Local virtual environment
|-- api/
|   |-- base_client.py           # Shared GET/POST/PUT/PATCH/DELETE/HEAD wrapper
|   |-- posts_api.py             # Posts resource operations
|   |-- users_api.py             # Users resource operations
|   `-- comments_api.py          # Comments resource operations
|-- components/
|   `-- alert_handler.py         # Browser dialog handling
|-- config/
|   |-- env_data.json            # UI/API environment URLs and credentials
|   `-- get_env_data.py          # Environment data loader
|-- data/
|   |-- test_data.json           # Reserved test-data JSON
|   `-- user_data.json           # User/account fixture data
|-- logs/
|   `-- logs.txt                 # Runtime application test log
|-- pages/
|   |-- base_page.py             # Shared Playwright interaction methods
|   `-- home_page.py             # CarGurus search page object
|-- reports/
|   |-- html/index.html          # Standard pytest-html report
|   |-- html-plus/report.html    # pytest-html-plus report
|   |-- html-plus/*.json         # pytest-html-plus report metadata/results
|   `-- videos/*.webm            # Recorded browser sessions
|-- tests/
|   |-- conftest.py              # Shared fixtures and custom pytest options
|   |-- testcase.md              # Manual/API test-case catalog
|   |-- api/                     # JSONPlaceholder API tests
|   `-- ui/                      # Browser/UI tests
|-- utils/
|   |-- get_data.py              # JSON and project-root data helpers
|   |-- create_logs.py           # Root logger setup
|   `-- send_email.py            # Optional SMTP email attachment helper
|-- main.py                      # PyCharm sample script; not part of the test flow
|-- test_main.py                 # Standalone environment-variable sample tests
|-- pytest.ini                   # Pytest discovery and report configuration
`-- requirements.txt             # Pinned Python dependencies
```

## Environment setup

### Prerequisites

- macOS, Linux, or Windows
- Python 3.10 or newer is recommended
- Internet access for external UI/API targets
- A graphical environment for headed UI tests
- Chromium, Firefox, or WebKit for Playwright UI tests

The existing environment was created with Python 3.14, but the project does not enforce or document a Python version in
a package/build manifest.

### macOS/Linux setup

From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install
```

To send dependencies to requirements.txt file:

```bash
pip freeze > requirements.txt
```

To install only Chromium:

```bash
python -m playwright install chromium
```

To install all configured browser engines:

```bash
python -m playwright install chromium firefox webkit
```

### Windows setup

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install
```

### Verify the setup

```bash
python --version
python -m pytest --version
python -m playwright --version
```

## Configuration

### Pytest configuration

`pytest.ini` configures:

- Test discovery directory: `tests`
- Test filename pattern: `test_*.py`
- Verbose output
- Standard pytest HTML report: `reports/html/index.html`
- Self-contained HTML report
- HTML Plus output: `reports/html-plus`
- Failure screenshots
- HTML Plus failed-only output

The parallel configuration `-n auto` / `-n 3` is currently commented out.

### Environment variables

`tests/conftest.py` loads `.env` with `python-dotenv`.

| Variable              | Purpose                                                           | Current default/file value                           |
|-----------------------|-------------------------------------------------------------------|------------------------------------------------------|
| `TEST_ENV`            | UI environment key                                                | `QA`                                                 |
| `UI_TEST_ENV`         | Alternate UI environment name; not used by the conftest loader    | `QA`                                                 |
| `API_TEST_ENV`        | API environment key                                               | `LOCAL`                                              |
| `BROWSER`             | UI browser: `chrome`, `firefox`, or `safari`                      | Set to a lowercase value to match the implementation |
| `RUN_LOCATION`        | Reserved runtime-location setting; not used by the fixtures       | `LOCAL`                                              |
| `DB_HOST` / `DB_PORT` | Reserved database settings; database fixtures are not implemented | Example values only                                  |
| `API_KEY`             | Reserved API key setting; API requests do not currently use it    | Example value only                                   |

Environment precedence in `tests/conftest.py`:

1. A Pytest command-line option, if supplied.
2. An environment variable loaded from `.env`, if the command-line option is absent.

Because browser values are checked with lowercase comparisons, use:

```text
BROWSER=chrome
BROWSER=firefox
BROWSER=safari
```

Do not commit real credentials or secrets. If credentials are added to `.env`, add `.env` to `.gitignore`; the project
currently has no `.gitignore`.

### Custom Pytest options

| Option           | Purpose                                                    | Default                                        |
|------------------|------------------------------------------------------------|------------------------------------------------|
| `--env`          | Selects a key under `config/env_data.json`'s `UI` section  | `qa`                                           |
| `--api_env`      | Selects a key under `config/env_data.json`'s `API` section | No CLI default; `.env` supplies `API_TEST_ENV` |
| `--browser_name` | Selects `chrome`, `firefox`, or `safari`                   | No CLI default; `.env` supplies `BROWSER`      |

Example:

```bash
pytest --env qa --api_env local --browser_name chrome
```

The environment loader converts the selected key to uppercase before looking it up in JSON.

### Environment JSON

`config/env_data.json` contains these areas:

- `UI`: URL and credentials for QA, DEV, QA1, DEV1-DEV3, and PROD variants
- `API`: base URLs for QA, LOCAL, and DEV
- `DB`: reserved for future database configuration

The API environment currently points to `https://jsonplaceholder.org`.

The UI environment name in `.env` is `QA`, while `get_env_data.py` receives it and normalizes it to uppercase. UI tests
can override it with `--env`.

### Test data JSON

- `data/user_data.json` contains reusable form/account payload examples for user automation.
- `data/test_data.json` currently contains no test-data entries.
- `utils/get_data.py` resolves these files relative to the project root, so test execution does not depend on the
  shell's working directory.

## Running tests

Activate the virtual environment before running commands.

### Full suite

```bash
pytest
```

The `testpaths = tests` setting means root-level `test_main.py` is not run by this command.

### API tests

```bash
pytest tests/api --api_env local
```

### UI tests

```bash
pytest tests/ui --env qa --browser_name chrome
```

Chrome is headed by default (`headless=False`). Use UI tests in an environment with display access.

Firefox:

```bash
pytest tests/ui --env qa --browser_name firefox
```

WebKit/Safari engine:

```bash
pytest tests/ui --env qa --browser_name safari
```

### Individual test files and tests

```bash
pytest tests/ui/test_home_page.py
pytest tests/api/test_posts.py
pytest tests/api/test_users.py::TestUsersAPI::test_get_all_users
pytest tests/ui/test_alert.py::TestAlertPage::test_tabs_and_popups
```

### Parallel execution

Parallel execution requires xdist and is currently not enabled in `pytest.ini`.

```bash
pytest -n auto
pytest -n 3
```

### Generate/inspect HTML reports

Reports are created automatically through `pytest.ini`:

```text
reports/html/index.html
reports/html-plus/report.html
reports/html-plus/final_report.json
reports/html-plus/plus_metadata.json
```

Open a report in a browser, for example:

```bash
open reports/html/index.html
open reports/html-plus/report.html
```

On Windows:

```powershell
start reports\html\index.html
```

### Allure reporting

Allure dependencies are included, but `pytest.ini` does not define an Allure results directory. Run:

```bash
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

The Allure CLI must be installed separately.

## Reports and artifacts

| Artifact                | Location                                  | Generated by                        |
|-------------------------|-------------------------------------------|-------------------------------------|
| Standard HTML report    | `reports/html/index.html`                 | `pytest-html`                       |
| HTML Plus report        | `reports/html-plus/report.html`           | `pytest-html-plus`                  |
| HTML Plus metadata      | `reports/html-plus/plus_metadata.json`    | `pytest-html-plus`                  |
| HTML Plus final results | `reports/html-plus/final_report.json`     | `pytest-html-plus`                  |
| Browser videos          | `reports/videos/*.webm`                   | `pytest-playwright` browser context |
| Failure screenshots     | Context configured for `pytest-html-plus` | HTML Plus plugin                    |
| Logs                    | `logs/logs.txt`                           | `utils/create_logs.py`              |

The video directory is configured by `browser_context_args` in `tests/conftest.py`. Browser context cleanup and video
paths are not fully deterministic for every fixture path; the existing video files can be treated as retained run
artifacts.

## Test coverage

### UI tests

`tests/ui/test_home_page.py`

- Search for used cars by make, model, and postal code
- Verify page title and search-results heading
- Verify browser-native postal-code validation when the postal code is blank

`tests/ui/test_alert.py`

- Handle a login dialog and accept it
- Open a popup/new tab and verify its content

UI tests use soft assertions from `pytest-check` and standard Pytest assertions.

### API tests

`tests/api/test_posts.py`

- List posts
- Get one post
- Create, update, patch, and delete posts
- Head the posts collection
- Test invalid IDs
- Check status, JSON content, payload fields, and a 2-second timing threshold

`tests/api/test_users.py`

- List users
- Get/search users
- Create, update, patch, and delete users
- Test invalid IDs
- Check status, headers, fields, and a 2-second timing threshold

`tests/api/test_comments.py`

- List comments
- Get/search comments
- Create, update, patch, and delete comments
- Test invalid IDs
- Check status, headers, fields, and a 2-second timing threshold

`tests/api/test_json_placeholder.py`

- Basic direct request against `/users`

JSONPlaceholder is a mock API. POST, PUT, PATCH, and DELETE operations may return realistic mock responses without
permanently persisting changes. Existing tests intentionally account for that behavior in several assertions.

The manual test catalog in `tests/testcase.md` describes UI and JSONPlaceholder scenarios in more detail.

## Module reference

### `tests/conftest.py`

Provides the central Playwright and environment fixtures:

- `pytest_addoption`: defines `--browser_name`, `--env`, and `--api_env`
- `page_instance`: creates a headed Chromium, Firefox, or WebKit browser page
- `browser_context_args`: sets viewport, HTTPS behavior, video recording, locale, timezone, geolocation, permissions,
  and user agent
- `screenshot_on_failure`: captures a screenshot after a failed test
- `api_request_context`: creates a Playwright API request session using the configured API base URL

### `api/`

- `BaseAPIClient`: wraps Playwright request methods and logs endpoints, status, body, and headers.
- `PostsAPI`: `/posts` operations.
- `UsersAPI`: `/users` operations, including query-param search and safe JSON reads.
- `CommentsAPI`: `/comments` operations, including query-param search and safe JSON reads.

### `pages/`

- `BasePage`: common navigate, click, fill, select, hover, text, attribute, count, and visibility operations.
- `HomePage`: CarGurus vehicle-search locators and actions.

### `components/`

- `AlertHandler`: handles browser dialog events and accepts dialogs.

### `config/`

- `env_data.json`: centralized UI/API environment values.
- `get_env_data.py`: resolves UI and API environment keys from JSON and the process environment.

### `utils/`

- `get_data.py`: loads environment, user, and test JSON relative to the project root.
- `create_logs.py`: creates `logs/logs.txt` and configures Python root logging.
- `send_email.py`: standalone SMTP helper that attaches a file to Gmail email. It is not integrated into Pytest fixtures
  and contains placeholder credential logic.

### Root-level files

- `main.py`: generated PyCharm sample code, not part of the automation flow.
- `test_main.py`: environment-variable demonstration tests; excluded from normal runs by `testpaths = tests`.
- `pytest.ini`: discovery, reporting, and output configuration.
- `requirements.txt`: dependencies and versions used by the project environment.

## Adding tests

### Add a UI test

1. Create or update a page object under `pages/`.
2. Keep element locators and low-level interaction details in the page object.
3. Keep assertions and test intent in `tests/ui/`.
4. Add the test class to `TestHomePage`-style inheritance or request `page_instance` directly.
5. Use `--env` for environment-specific URLs.
6. Use `--browser_name` for browser selection.

### Add an API test

1. Add a resource client method under `api/`.
2. Request `api_request_context` from the test fixture or a class fixture.
3. Use `--api_env` to select the API base URL.
4. Assert status, headers, payload shape, and timing in `tests/api/`.

### Add test data

Use `utils/get_data.py` for project-root-relative JSON loading, or add a direct function for a new JSON file. Avoid
duplicating absolute paths inside test modules.

## Troubleshooting and current conventions

### Browser value is invalid

Use lowercase `chrome`, `firefox`, or `safari` in `.env` or `--browser_name`. The current conftest implementation
compares browser names case-sensitively.

### Browser cannot launch

Install the browser engine:

```bash
python -m playwright install chromium
python -m playwright install firefox
python -m playwright install webkit
```

On macOS, ensure the terminal has permission to run a visible application for headed browser tests.

### UI environment key is missing

Verify `TEST_ENV` or `--env` matches a key under `config/env_data.json`'s `UI` section. Keys are normalized to
uppercase.

### API environment key is missing

Verify `API_TEST_ENV` or `--api_env` matches a key under `config/env_data.json`'s `API` section. Keys are normalized to
uppercase.

### External service or UI selectors change

- API changes: update `api/*_api.py` and the relevant `tests/api/test_*.py`.
- UI element changes: update locators in `pages/home_page.py`.
- Environment URL changes: update `config/env_data.json`.

### Existing report logs can be stale

HTML reports and `logs/logs.txt` are output artifacts. Re-running tests overwrites or appends according to plugin/logger
behavior. Browser videos accumulate under `reports/videos/`.

### Mock API behavior differs from real CRUD

For JSONPlaceholder:

- response status or payload behavior may differ from permanent CRUD services
- invalid IDs can return a mock `200`
- create/update operations may echo mock or existing values rather than the submitted payload

Use `tests/testcase.md` to distinguish positive scenarios from mocked-server limitations.
import os
from dotenv import load_dotenv, dotenv_values
import pytest
from playwright.sync_api import Playwright, Browser, BrowserContext, Page
from config.get_env_data import load_api_env_data

TIMEOUT: int = 30000
page: Page
browser: Browser
context: BrowserContext
load_dotenv(verbose=True)


# load_dotenv(override=True) # .env key values will take preference if this is true, otherwise command line argument takes preference


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default=None, help="run tests using command-line options"
    )
    parser.addoption(
        "--env", action="store", default='qa', help="select environment for ui tests using command-line options"
    )
    parser.addoption(
        "--api_env", action="store", default=None, help="select environment for api tests using command-line options"
    )


# @pytest.fixture(params=["chrome", "firefox", "safari"], scope="function")
@pytest.fixture(params=["chrome"], scope="function")
def page_instance(request, playwright: Playwright, browser_context_args):
    global browser
    global context
    global page

    is_headless = os.getenv("RUN_LOCATION", "") == "CI"
    command_line_environment = request.config.getoption("--env")
    env_file_environment = os.getenv("TEST_ENV", "")
    if command_line_environment:
        os.environ["TEST_ENV"] = command_line_environment
    else:
        os.environ["TEST_ENV"] = env_file_environment

    # browser_name = request.param -- to run from the list of params
    default_browser = request.config.getoption("--browser_name")
    env_file_browser = os.getenv("BROWSER", "")
    if default_browser:
        browser_name = default_browser
    else:
        browser_name = env_file_browser

    if browser_name == "":
        raise ValueError("BROWSER environment variable not set.")

    if browser_name.lower() == 'chrome':
        browser = playwright.chromium.launch(headless=is_headless)
    elif browser_name.lower() == 'firefox':
        browser = playwright.firefox.launch(headless=is_headless)
    elif browser_name.lower() == 'safari':
        browser = playwright.webkit.launch(headless=is_headless)
    else:
        print("Invalid browser name provided. Correct options are :: chrome, firefox, safari.")
        raise ValueError(
            f'Invalid browser name provided:: {browser_name}. Correct options are :: chrome, firefox, safari.')

    context = browser.new_context(**browser_context_args)
    # context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.set_default_timeout(TIMEOUT)
    yield page
    # context.tracing.stop(path=f"reports/traces/{request.node.name}_trace.zip")
    # page.close()
    # context.close()
    # browser.close()


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configure browser context with custom settings"""
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
        # "record_video_dir": "./reports/videos/",
        # "record_video_size": {"width": 1920, "height": 1080},
        "locale": "en-US",
        "timezone_id": "America/New_York",
        "geolocation": {"longitude": 12.492507, "latitude": 41.889938},
        "permissions": ["geolocation"],
        "user_agent": "Custom User Agent String"
    }


# @pytest.fixture(autouse=True)
@pytest.fixture()
def screenshot_on_failure(request):
    yield
    item = request.node
    if item.rep_call.failed:
        page.screenshot(path="screenshots/screenshot.png", full_page=True)
        # allure.attach(page.screenshot(path="screenshots/screenshot.png"), name="screenshot",
        #               attachment_type=AttachmentType.PNG)

    page.close()
    context.close()
    browser.close()


@pytest.fixture(scope="session")
def api_request_context(request, playwright: Playwright):
    command_line_environment = request.config.getoption("--api_env")
    env_file_environment = os.getenv("API_TEST_ENV", "")
    if command_line_environment:
        os.environ["API_TEST_ENV"] = command_line_environment
    else:
        os.environ["API_TEST_ENV"] = env_file_environment

    print(f'Running api tests in :: {os.environ["API_TEST_ENV"]} environment.')
    env_data = load_api_env_data()  # Dynamically load env data
    base_url = env_data['base_url']

    request_context = playwright.request.new_context(
        base_url=base_url,
        extra_http_headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
    )

    yield request_context
    request_context.dispose()

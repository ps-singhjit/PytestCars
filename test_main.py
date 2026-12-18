import re
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import playwright
import os
from dotenv import load_dotenv, dotenv_values

load_dotenv(verbose=True)
config = {
    **dotenv_values(".env"),
    **os.environ
}


def test_print_env_variables():
    print(os.getenv("BROWSER"))
    print(os.getenv("TEST_ENV"))
    print(os.getenv("DB_COMBINED"))
    print(os.getenv("API_TEST_ENV"))
    print("_____-------______------_____")
    print(config)
    print(config.get("API_KEY"))
    print(config["TEST_ENV"])

# def test_has_title(page: Page):
#     page.goto("https://playwright.dev/")
#
#     # Expect a title "to contain" a substring.
#     expect(page).to_have_title(re.compile("Playwright"))
#
# def test_get_started_link(page: Page):
#     page.goto("https://playwright.dev/")
#
#     # Click the get started link.
#     page.get_by_role("link", name="Get started").click()
#
#     # Expects page to have a heading with the name of Installation.
#     expect(page.get_by_role("heading", name="Installation")).to_be_visible()

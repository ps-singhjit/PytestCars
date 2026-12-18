from playwright.sync_api import Page, Locator, expect
from utils.create_logs import logger

log = logger()

TIMEOUT: int = 30000


class BasePage:
    """Base page class with common functionality"""

    def __init__(self, page: Page):
        self.page = page
        self.timeout = TIMEOUT

    def navigate_to(self, url: str) -> None:
        """Navigate to specified URL"""
        log.info(f'Navigating to URL :: {url}')
        self.page.goto(url, timeout=self.timeout)
        self.page.wait_for_load_state("networkidle")

    def click(self, locator: Locator) -> None:
        """Click on specified locator"""
        log.info(f'Clicking on {locator}')
        locator.click(timeout=self.timeout)

    def check(self, locator: Locator) -> None:
        """Check specified locator"""
        log.info(f'Checking {locator}')
        locator.check(timeout=self.timeout)

    def fill(self, locator: Locator, text: str) -> None:
        """Type text into specified locator"""
        log.info(f'Typing text :: {text} into {locator}')
        locator.fill(text, timeout=self.timeout)

    def move_to(self, locator: Locator) -> None:
        """Move to specified locator"""
        log.info(f'Moving to {locator}')
        locator.hover(timeout=self.timeout)

    def get_inner_text(self, locator: Locator) -> str:
        """Get text from specified locator"""
        log.info(f'Getting text from {locator}')
        return locator.inner_text(timeout=self.timeout)

    def get_text_content(self, locator: Locator) -> str:
        """Get text from specified locator"""
        log.info(f'Getting text from {locator}')
        return locator.text_content(timeout=self.timeout)

    def get_value(self, locator: Locator) -> str:
        """Get value from specified locator"""
        log.info(f'Getting value from {locator}')
        return locator.input_value(timeout=self.timeout)

    def get_attribute(self, locator: Locator, attribute: str) -> str:
        """Get attribute from specified locator"""
        log.info(f'Getting attribute :: {attribute} from {locator}')
        return locator.get_attribute(attribute, timeout=self.timeout)

    def get_count(self, locator: Locator) -> int:
        """Get count of specified locator"""
        log.info(f'Getting count of {locator}')
        return locator.count()

    def is_checked(self, locator: Locator) -> bool:
        """Get state of specified locator"""
        log.info(f'Getting state of {locator}')
        return locator.is_checked(timeout=self.timeout)

    def select_option(self, locator: Locator, option: str) -> None:
        """Select option from dropdown"""
        log.info(f'Selecting option :: {option} from {locator}')
        locator.select_option(option, timeout=self.timeout)

    def is_visible(self, locator: Locator) -> bool:
        """Find if element is visible"""
        log.info(f'Finding if element {locator} is visible')
        return locator.is_visible(timeout=self.timeout)

    def is_enabled(self, locator: Locator) -> bool:
        """Find if element is enabled"""
        log.info(f'Finding if element {locator} is enabled')
        return locator.is_enabled(timeout=self.timeout)

    def is_editable(self, locator: Locator) -> bool:
        """Find if element is editable"""
        log.info(f'Finding if element {locator} is editable')
        return locator.is_editable(timeout=self.timeout)

    def get_selected_option(self, locator: Locator) -> str:
        """Get selected option from dropdown"""
        log.info(f'Get selected option from {locator}')
        return locator.evaluate("element => element.value")

    def get_validation_message(self, locator: Locator) -> str:
        """Get validation message"""
        log.info(f'Getting validation message')
        return locator.evaluate("el => el.validationMessage")

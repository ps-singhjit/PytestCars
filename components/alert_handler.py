from playwright.sync_api import Page, expect, Locator
from pages.base_page import BasePage


class AlertHandler(BasePage):

    def __init__(self, page: Page):
        self.page = page
        super().__init__(page)

    def dialog_handler(self, dialog):
        self.page.wait_for_timeout(2000)
        dialog_message = dialog.message
        print(f'dialog_message:: {dialog_message}')
        dialog.accept()

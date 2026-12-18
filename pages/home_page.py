from playwright.sync_api import Page
from pages.base_page import BasePage


class HomePage(BasePage):

    def __init__(self, page: Page):
        # __ is used to declare any variable or method as Private
        # _ is used to declare any variable or method as Protected
        super().__init__(page)
        self.page = page
        self.__shop_menu = page.get_by_role("menubar").get_by_text("Shop")
        self.__shop_used_cars = page.get_by_role("menuitem").get_by_text("Used cars")
        self.__makes_dropdown = page.locator("#car-picker-make-select")
        self.__model = page.locator("#car-picker-model-select")
        self.__postal_code = page.get_by_test_id("car-picker-zip-code-input")
        self.__search_btn = page.get_by_role("button").get_by_text("Search")
        self.__content_header = page.locator("h1[data-cg-st='srp-header-title'] span").nth(0)

    def select_user_cars(self):
        self.move_to(self.__shop_menu)
        self.click(self.__shop_used_cars)
        # self.__shop_menu.hover()
        # self.__shop_used_cars.click()

    def select_make(self, make: str):
        self.select_option(self.__makes_dropdown, make)
        # self.__makes_dropdown.select_option(make)

    def select_model(self, model: str):
        self.select_option(self.__model, model)
        # self.__model.select_option(label=model)

    def enter_postal_code(self, postal_code: str):
        self.fill(self.__postal_code, postal_code)
        # self.__postal_code.fill(postal_code)

    def click_search_btn(self):
        self.click(self.__search_btn)
        # self.__search_btn.click()

    def get_content_header_inner_text(self) -> str:
        return self.get_inner_text(self.__content_header)
        # return self.__content_header.inner_text()

    def get_content_header_text_cont(self):
        return self.get_text_content(self.__content_header)
        # return self.__content_header.text_content()

    def postal_code_get_validation_message(self) -> str:
        # Locate the Postal code input field
        return self.get_validation_message(self.__postal_code)
        # return self.__postal_code.evaluate("el => el.validationMessage")

from pytest_check import check  # for soft assertions

import pytest

from config import get_env_data
from config.get_env_data import load_env_data
from pages.home_page import HomePage
from tests.ui.base_test import BaseTest


def get_make_model_postal_code():
    return [
        # ("Acura", "MDX", "T2P 1J9"),
        # ("Honda", "Pilot", "L4T 2P2"),
        # ("Toyota", "4Runner", "L4T 2P2"),
        ("Lexus", "TX", "L4T 2P2"),
    ]


class TestHomePage(BaseTest):

    @pytest.mark.parametrize("make,model,postal_code", get_make_model_postal_code())
    def test_search_user_cars(self, make, model, postal_code, page_instance):
        env_data = load_env_data()  # Dynamically load env data
        url = env_data['url']
        page_instance.goto(url)
        # page_instance.goto("https://www.cargurus.ca/")

        home_page = HomePage(page_instance)
        home_page.select_user_cars()
        home_page.select_make(make)
        home_page.select_model(model)
        home_page.enter_postal_code(postal_code)
        home_page.click_search_btn()

        validation_msg = f'Used {make} {model}'
        validation_msg1 = f'Used {make} {model}s'
        print(f'Page Title :: {page_instance.title()}')
        page_title = page_instance.title()
        with check:  # soft assert - option A
            assert validation_msg1 in page_title, f"Page title:: {page_title} does not contain validation message:: {validation_msg}"
        check.is_in(validation_msg1, page_title)  # soft assert - option B

        text_content_header = home_page.get_content_header_text_cont()
        inner_content_header = home_page.get_content_header_inner_text()
        print(f'text_content_header :: {text_content_header}')
        print(f'inner_content_header :: {inner_content_header}')
        assert validation_msg in text_content_header, f"Content header is not matching with validation message {validation_msg}"
        assert validation_msg in inner_content_header, f"Content header is not matching with validation message {validation_msg}"
        page_instance.wait_for_timeout(2000)

    @pytest.mark.parametrize("make,model,postal_code", get_make_model_postal_code())
    def test_search_without_postalcode(self, make, model, postal_code, page_instance):
        # page_instance.goto("https://www.cargurus.ca/")
        env_data = load_env_data()  # Dynamically load env data
        url = env_data['url']
        page_instance.goto(url)
        home_page = HomePage(page_instance)
        home_page.select_user_cars()
        home_page.select_make(make)
        home_page.select_model(model)
        home_page.click_search_btn()

        validation_msg = home_page.postal_code_get_validation_message()
        print(f'Actual validation_msg :: {validation_msg}')
        exp_validation_msg = "Please fill out this field."
        assert exp_validation_msg == validation_msg, f"Postal code Expected validation message :: {exp_validation_msg} is not matching with Actual :: {validation_msg}"
        page_instance.wait_for_timeout(2000)

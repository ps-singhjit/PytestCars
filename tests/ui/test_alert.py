import pytest
import allure
from components.alert_handler import AlertHandler
from utils.get_data import get_credentials_data


class TestAlertPage:

    def test_alert(self, page_instance):
        alert_handler = AlertHandler(page_instance)
        page_instance.on("dialog", alert_handler.dialog_handler)
        env_data = get_credentials_data("DEV")  # Statically loading env data
        url = env_data['url']
        page_instance.goto(url)
        # page_instance.goto("https://mail.rediff.com/cgi-bin/login.cgi")
        page_instance.get_by_role("button", name="Log In").click()

    def test_tabs_and_popups(self, page_instance):
        env_data = get_credentials_data("PROD")  # Statically loading env data
        url = env_data['url']
        page_instance.goto(url)
        # page_instance.goto('https://demoqa.com/browser-windows')
        with page_instance.expect_popup() as popup_info:
            page_instance.get_by_role("button", name="New Tab").click()

        new_popup = popup_info.value
        new_popup.wait_for_load_state()
        sample_page_heading = new_popup.locator("#sampleHeading").text_content()
        print(f'New Tab Heading:: {sample_page_heading}')
        page_instance.wait_for_timeout(1000)
        new_popup.close()

        print(f'Page title:: {page_instance.title()}')
        page_instance.wait_for_timeout(1000)

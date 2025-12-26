import time
import allure
import pytest

from pages.login_page_not_authorize import BaseLoginPage
from locators.login_page_locators import LoginPageLocators
from selenium.webdriver.support import expected_conditions as EC
from conftest import screenshot_test

@pytest.mark.screenshot
@allure.suite("Скриншот тесты")
class TestScreenshotLogin:

    @allure.title("Скриншот страницы логина")
    def test_screenshot_login_page(self, driver, screenshot_test):
        login_page = BaseLoginPage(driver)
        login_page.open(login_page.BASE_URL)
        login_page.should_be_loaded()
        time.sleep(1)

        screenshot_test(
            driver=driver,
            name="login_page_full.png",
            mask=[LoginPageLocators.VERSION]
        )

    @allure.title("Скриншот popup авторизации")
    def test_screenshot_auth_popup(self, driver, screenshot_test):
        login_page = BaseLoginPage(driver)
        login_page.open(login_page.BASE_URL)
        login_page.should_be_loaded()
        login_page.wait.until(
            EC.visibility_of_element_located(LoginPageLocators.TITLE)
        )
        time.sleep(1)

        screenshot_test(
            driver=driver,
            name="login_page_auth_popup.png",
            element=LoginPageLocators.AUTH_POPUP
        )
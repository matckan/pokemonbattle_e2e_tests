from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
import time


class BaseLoginPage(BasePage):

    URL = f"{BasePage.BASE_URL}/login"
    TITLE = 'Битва Покемонов'

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def should_be_loaded(self):
        time.sleep(2)
        try:
            element = self.driver.find_element(*LoginPageLocators.VERSION)
            return element.is_displayed()
        except:
            return False

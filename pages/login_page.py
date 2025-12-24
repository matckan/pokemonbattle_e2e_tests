from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
import os


class LoginPage(BasePage):

    URL = f"{BasePage.BASE_URL}/login"
    TITLE = 'Битва Покемонов'

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def login(self, email, password):
        self.driver.find_element(*LoginPageLocators.LOGIN_INPUT).send_keys(email or os.getenv("EMAIL"))
        self.driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password or os.getenv("PASSWORD"))
        self.driver.find_element(*LoginPageLocators.ENTER_BUTTON).click()
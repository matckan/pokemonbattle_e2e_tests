from conftest import driver
from pages.base_page import BasePage
from locators.payment_3ds_page_locators import Payment3dsPageLocators
from pages.payment_success_page import PaymentPremiumSuccess
from test_data.constants import CODE_PUSH
from selenium.webdriver.support.ui import WebDriverWait


class Payment3DsPage(BasePage):
    URL = f"{BasePage.BASE_URL}/payment_3ds"

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def should_be_loaded(self):
        try:
            element = self.driver.find_element(*Payment3dsPageLocators.CODE_INPUT)
            return element.is_displayed()
        except:
            return False

    def payment_premium(self):
        self.driver.find_element(*Payment3dsPageLocators.CODE_INPUT).send_keys(CODE_PUSH)
        self.driver.find_element(*Payment3dsPageLocators.PAY_BUTTON).click()

        return PaymentPremiumSuccess(self.driver)


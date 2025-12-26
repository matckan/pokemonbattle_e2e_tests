from pages.payment_3ds_page import Payment3DsPage
from test_data.constants import PREMIUM_DAYS, TEST_VALID_CARD, TEST_INVALID_CARD, SECURE_CODE, CARD_NAME, CARD_CVV, CARD_DATA
from conftest import driver
from pages.base_page import BasePage
from locators.payment_page_locators import PaymentPageLocators
import time
from test_data.constants import INVALID_DATE_CARD, INVALID_CARD


class PaymentPage(BasePage):
    URL = f"{BasePage.BASE_URL}/payment/0"

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def should_be_loaded(self):
        try:
            element = self.driver.find_element(*PaymentPageLocators.PAYMENT_HEADER)
            return element.is_displayed()
        except:
            return False

    def go_to_payment_3ds_page(self):
        element = self.driver.find_element(*PaymentPageLocators.CARD_NUMBER_INPUT)
        self.driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));",
                                   element, TEST_VALID_CARD)
        self.driver.find_element(*PaymentPageLocators.CARD_DATA_INPUT).send_keys(CARD_DATA)
        self.driver.find_element(*PaymentPageLocators.CVV_INPUT).send_keys(CARD_CVV)
        self.driver.find_element(*PaymentPageLocators.NAME_INPUT).send_keys(CARD_NAME)
        time.sleep(1)
        self.driver.find_element(*PaymentPageLocators.ENABLED_PAYMENT_BUTTON).click()

        return Payment3DsPage(self.driver)

    def fill_payment_form(self):
        element = self.driver.find_element(*PaymentPageLocators.CARD_NUMBER_INPUT)
        self.driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));",
                                   element, TEST_VALID_CARD)
        self.driver.find_element(*PaymentPageLocators.CARD_DATA_INPUT).send_keys(CARD_DATA)
        self.driver.find_element(*PaymentPageLocators.CVV_INPUT).send_keys(CARD_CVV)
        self.driver.find_element(*PaymentPageLocators.NAME_INPUT).send_keys(CARD_NAME)
        time.sleep(1)
        self.driver.find_element(*PaymentPageLocators.ENABLED_PAYMENT_BUTTON)

    def fill_invalid_card(self):
        self.driver.find_element(*PaymentPageLocators.CARD_NUMBER_INPUT).send_keys(INVALID_CARD)

    def fill_invalid_date(self):
        self.driver.find_element(*PaymentPageLocators.CARD_DATA_INPUT).send_keys(INVALID_DATE_CARD)





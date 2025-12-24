from conftest import driver
from pages.base_page import BasePage
from locators.payment_success_page_locators import PaymentSuccessPageLocators


class PaymentPremiumSuccess(BasePage):

    def __init__(self, driver):
        super().__init__(driver)


    def should_be_loaded(self):
        try:
            element = self.driver.find_element(*PaymentSuccessPageLocators.BACK_LINK)
            return element.is_displayed()
        except:
            return False

    def go_back_to_shop(self):
        self.driver.find_element(*PaymentSuccessPageLocators.BACK_LINK).click()
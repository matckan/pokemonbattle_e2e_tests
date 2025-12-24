from conftest import driver
from pages.base_page import BasePage
from locators.pokemon_premium_locators import PokemonPremiumLocators
from pages.payment_page import PaymentPage
from test_data.constants import PREMIUM_DAYS


class PremiumPage(BasePage):
    URL = f"{BasePage.BASE_URL}/premium"

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def should_be_loaded(self):
        try:
            element = self.driver.find_element(*PokemonPremiumLocators.POK_PREMIUM_HEADER)
            return element.is_displayed()
        except:
            return False

    def go_to_payment_page(self):
        days_input = self.driver.find_element(*PokemonPremiumLocators.COUNT_DAYS_INPUT)
        days_input.clear()
        days_input.send_keys(PREMIUM_DAYS)
        self.driver.find_element(*PokemonPremiumLocators.GO_TO_PAYMENT_BUTTON).click()

        return PaymentPage(self.driver)


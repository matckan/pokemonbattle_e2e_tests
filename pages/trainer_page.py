from pages.base_page import BasePage
from locators.trainer_page_locators import TrainerPageLocators
from pages.premium_page import PremiumPage
from test_data.constants import TRAINER_ID


class TrainerPage(BasePage):
    URL = f"{BasePage.BASE_URL}/trainer/{TRAINER_ID}"

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def should_be_loaded(self):
        try:
            element = self.driver.find_element(*TrainerPageLocators.MY_TRAINER_ID)
            return element.is_displayed()
        except:
            return False

    def is_premium_link_visible(self):
        try:
            element = self.find(TrainerPageLocators.POK_PREMIUM)
            return element.is_displayed()
        except:
            return False

    def go_to_premium_page(self):
        if not self.is_premium_link_visible():
            raise Exception("Иконка ведущая на страницу Pokemon Premium не отображается")

        self.click(TrainerPageLocators.POK_PREMIUM)

        return PremiumPage(self.driver)







from pages.base_page import BasePage
from locators.pokemons_list_page_locators import PokemonsListPageLocators
from pages.trainer_page import TrainerPage

class PokemonsListPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def is_trainer_link_visible(self):
        try:
            element = self.find(PokemonsListPageLocators.TRAINER_ID)
            return element.is_displayed()
        except:
            return False

    def go_to_trainer_page(self):
        if not self.is_trainer_link_visible():
            raise Exception("Иконка ведущая на страницу тренера не отображается")

        self.click(PokemonsListPageLocators.TRAINER_ID)

        return TrainerPage(self.driver)

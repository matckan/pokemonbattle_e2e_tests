from locators.trainer_page_locators import TrainerPageLocators
from test_data.constants import TRAINER_ID
from pages.pokemons_list_page import PokemonsListPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestTrainerPage:
    def test_trainer_page(self, authorized_user):
        wait = WebDriverWait(authorized_user, 1)

        PokemonsListPage(authorized_user).go_to_trainer_page()

        assert authorized_user.current_url == f"https://pokemonbattle.ru/trainer/{TRAINER_ID}"

        trainer_id = wait.until(
            EC.visibility_of_element_located(TrainerPageLocators.MY_TRAINER_ID)
        )

        achievement = wait.until(
            EC.visibility_of_element_located(TrainerPageLocators.ACHIEVEMENT_BEGINNING_BUTTON_IS_ACTIVE)
        )





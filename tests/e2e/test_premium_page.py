from locators.pokemon_premium_locators import PokemonPremiumLocators
from locators.trainer_page_locators import TrainerPageLocators
from locators.pokemons_list_page_locators import PokemonsListPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestPremiumPage:
    def test_premium_page(self, authorized_user):
        wait = WebDriverWait(authorized_user, 1)

        wait.until(EC.element_to_be_clickable(PokemonsListPageLocators.TRAINER_ID)).click()
        wait.until(EC.element_to_be_clickable(TrainerPageLocators.POK_PREMIUM)).click()
        wait.until(EC.url_contains("/premium"))

        assert "/premium" in authorized_user.current_url

        header = wait.until(EC.visibility_of_element_located(PokemonPremiumLocators.POK_PREMIUM_HEADER))
        payment_button = wait.until(EC.visibility_of_element_located(PokemonPremiumLocators.GO_TO_PAYMENT_BUTTON))
        days_input = wait.until(EC.visibility_of_element_located(PokemonPremiumLocators.COUNT_DAYS_INPUT))

        assert header.is_displayed()
        assert payment_button.is_displayed()
        assert days_input.is_displayed()
        assert "active" not in payment_button.get_attribute("class")
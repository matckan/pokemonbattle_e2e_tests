import pytest
import allure
from locators.pokemon_premium_locators import PokemonPremiumLocators
from conftest import screenshot_test, driver
from pages.pokemons_list_page import PokemonsListPage
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage
from test_data.constants import DAYS_COUNT_30_to_180, DAYS_COUNT_180_TO_365, DAYS_COUNT_OVER_365, DAYS_COUNT_UNDER_30


@allure.suite("Скриншотные тесты блока премиум-подписки")
@pytest.mark.screenshot
class TestScreenPremiumCountDays:
    @allure.title("Скриншот блока премиум-подписки (до 30 дней)")
    def test_screenshot_premium_count_days_under_30(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Ввод количества дней до 30"):
            premium_page.enter_days_and_wait(DAYS_COUNT_UNDER_30)

        with allure.step("Создание скриншота блока премиум-подписки"):
            screenshot_test(
                driver=authorized_user,
                name="premium_days_under_30.png",
                element=PokemonPremiumLocators.PREMIUM_BLOCK,
                threshold=0.10
            )

    @allure.title("Скриншот блока премиум-подписки (30-180 дней)")
    def test_screenshot_premium_count_days_30_180(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Ввод количества дней 30-180"):
            premium_page.enter_days_and_wait(DAYS_COUNT_30_to_180)

        with allure.step("Создание скриншота блока премиум-подписки"):
            screenshot_test(
                driver=authorized_user,
                name="premium_days_30_180.png",
                element=PokemonPremiumLocators.PREMIUM_BLOCK,
                threshold=0.10
            )

    @allure.title("Скриншот блока премиум-подписки (180-365 дней)")
    def test_screenshot_premium_count_days_180_365(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Ввод количества дней 180-365"):
            premium_page.enter_days_and_wait(DAYS_COUNT_180_TO_365)

        with allure.step("Создание скриншота блока премиум-подписки"):
            screenshot_test(
                driver=authorized_user,
                name="premium_days_180_365.png",
                element=PokemonPremiumLocators.PREMIUM_BLOCK,
                threshold=0.10
            )

    @allure.title("Скриншот блока премиум-подписки (более 365 дней)")
    def test_screenshot_premium_count_days_over_365(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Ввод количества дней более 365"):
            premium_page.enter_days_and_wait(DAYS_COUNT_OVER_365)

        with allure.step("Создание скриншота блока премиум-подписки"):
            screenshot_test(
                driver=authorized_user,
                name="premium_days_over_365.png",
                element=PokemonPremiumLocators.PREMIUM_BLOCK,
                threshold=0.10
            )
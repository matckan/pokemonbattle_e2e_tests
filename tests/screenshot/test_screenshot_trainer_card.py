import time
import pytest
import allure
from conftest import screenshot_test, driver
from pages.pokemons_list_page import PokemonsListPage
from locators.trainer_page_locators import TrainerPageLocators


@allure.suite("Скриншотные тесты карточки тренера")
@pytest.mark.screenshot
class TestScreenshotTrainerCard:
    @allure.title("Скриншот карточки тренера")
    def test_screenshot_trainer_card(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу тренера"):
            PokemonsListPage(authorized_user).go_to_trainer_page()

        with allure.step("Маскировка динамических элементов на странице"):
            authorized_user.execute_script("""
                var achievements = document.querySelectorAll('[class*="achievements_icon"]');
                achievements.forEach(function(ach) {
                    ach.classList.remove('active');
                    ach.style.opacity = '0.6';
                    ach.style.filter = 'grayscale(50%)';
                });

                var pokeballsCount = document.querySelector('.single_page_body_content_inner_top_list_attr_one:nth-child(3) .single_page_body_content_inner_top_list_attr_one_text');
                if (pokeballsCount) pokeballsCount.style.opacity = '0';

                var pokeballsDots = document.querySelectorAll('.single_page_body_content_inner_top_list_attr_one:nth-child(3) .single_page_body_content_inner_top_list_attr_one_slide_i');
                pokeballsDots.forEach(function(dot) {
                    dot.style.opacity = '0';
                });

                var levelNumber = document.querySelector('.single_page_body_content_inner_top_list_attr_one.last_child .single_page_body_content_inner_top_list_attr_one_text');
                if (levelNumber) levelNumber.style.opacity = '0';

                var levelDots = document.querySelectorAll('.single_page_body_content_inner_top_list_attr_one.last_child .single_page_body_content_inner_top_list_attr_one_slide_i');
                levelDots.forEach(function(dot) {
                    dot.style.opacity = '0';
                });

                var premiumBadge = document.querySelector('[class*="premium"], [class*="Premium"]');
                if (premiumBadge) premiumBadge.style.opacity = '0';
            """)
            time.sleep(1)

        with allure.step("Создание скриншота карточки тренера"):
            screenshot_test(
                driver=authorized_user,
                name="trainer_page_block.png",
                element=TrainerPageLocators.TRAINER_BLOCK
            )
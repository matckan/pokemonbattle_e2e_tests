import time
import pytest
import allure
from conftest import screenshot_test
from pages.pokemons_list_page import PokemonsListPage
from pages.premium_page import PremiumPage
from pages.trainer_page import TrainerPage
from locators.payment_page_locators import PaymentPageLocators


@allure.suite("Скриншотные тесты формы оплаты")
@pytest.mark.screenshot
class TestScreenshotPaymentForm:
    @allure.title("Скриншот пустой формы оплаты")
    def test_screenshot_payment_form_empty(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Переход на страницу оплаты"):
            payment_page = premium_page.go_to_payment_page()
            payment_page.should_be_loaded()

        with allure.step("Создание скриншота пустой формы оплаты"):
            screenshot_test(
                driver=authorized_user,
                name="payment_form_empty.png",
                element=PaymentPageLocators.PAYMENT_FORM,
                threshold=0.10
            )

    @allure.title("Скриншот заполненной формы оплаты")
    def test_screenshot_payment_form_filled(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Переход на страницу оплаты и заполнение формы"):
            payment_page = premium_page.go_to_payment_page()
            payment_page.should_be_loaded()
            payment_page.fill_payment_form()

        with allure.step("Создание скриншота заполненной формы оплаты"):
            screenshot_test(
                driver=authorized_user,
                name="payment_form_filled.png",
                element=PaymentPageLocators.PAYMENT_FORM,
                threshold=0.10
            )

    @allure.title("Скриншот формы оплаты с неверным номером карты")
    def test_screenshot_payment_form_invalid_card(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Переход на страницу оплаты и ввод неверного номера карты"):
            payment_page = premium_page.go_to_payment_page()
            payment_page.should_be_loaded()
            payment_page.fill_invalid_card()
            time.sleep(1)

        with allure.step("Создание скриншота формы с неверным номером карты"):
            screenshot_test(
                driver=authorized_user,
                name="payment_form_invalid_card.png",
                element=PaymentPageLocators.PAYMENT_FORM,
                threshold=0.10
            )

    @allure.title("Скриншот формы оплаты с неверной датой карты")
    def test_screenshot_payment_form_invalid_data_card(self, authorized_user, screenshot_test):
        with allure.step("Переход на страницу премиум-подписки"):
            PokemonsListPage(authorized_user).go_to_trainer_page()
            TrainerPage(authorized_user).go_to_premium_page()
            premium_page = PremiumPage(authorized_user)
            premium_page.should_be_loaded()

        with allure.step("Переход на страницу оплаты и ввод неверной даты карты"):
            payment_page = premium_page.go_to_payment_page()
            payment_page.should_be_loaded()
            payment_page.fill_invalid_date()
            time.sleep(1)

        with allure.step("Создание скриншота формы с неверной датой карты"):
            screenshot_test(
                driver=authorized_user,
                name="payment_form_invalid_data_card.png",
                element=PaymentPageLocators.PAYMENT_FORM,
                threshold=0.10
            )
import allure
from selenium.webdriver.support import expected_conditions as EC
import pytest
from selenium.webdriver.support.wait import WebDriverWait
from locators.trainer_page_locators import TrainerPageLocators
from pages.pokemons_list_page import PokemonsListPage
from pages.trainer_page import TrainerPage
from pages.premium_page import PremiumPage
from pages.payment_page import PaymentPage
from pages.payment_3ds_page import Payment3DsPage
from pages.payment_success_page import PaymentPremiumSuccess
from locators.payment_success_page_locators import PaymentSuccessPageLocators
from locators.pokemon_premium_locators import PokemonPremiumLocators
from test_data.constants import PREMIUM_DAYS


@allure.suite("UI Тесты премиум подписки")
class TestPremiumPurchased:
    @allure.title("Покупка премиум подписки и проверка UI")
    @pytest.mark.usefixtures("auto_cancel_premium_before_test", "auto_cancel_premium_after_test")
    def test_premium_is_active_ui(self, authorized_user):
        with allure.step("Настройка неявного ожидания"):
            authorized_user.implicitly_wait(1)

        with allure.step("Переход на страницу тренера"):
            pokemon_list_page = PokemonsListPage(authorized_user).go_to_trainer_page()
            assert pokemon_list_page.should_be_loaded()

        with allure.step("Переход на страницу премиума"):
            trainer_page = TrainerPage(authorized_user).go_to_premium_page()
            assert trainer_page.should_be_loaded()

        with allure.step("Переход на страницу оплаты"):
            premium_page = PremiumPage(authorized_user).go_to_payment_page()
            assert premium_page.should_be_loaded()

        with allure.step("Заполнение данных карты и переход на 3DS"):
            payment_page = PaymentPage(authorized_user).go_to_payment_3ds_page()
            assert payment_page.should_be_loaded()

        with allure.step("Ввод 3DS кода и подтверждение оплаты"):
            payment_3ds_page = Payment3DsPage(authorized_user).payment_premium()
            assert payment_3ds_page.should_be_loaded()

        with allure.step("Проверка успешной оплаты"):
            authorized_user.find_element(*PaymentSuccessPageLocators.SUCCESS_HEADER)

        with allure.step("Возврат в магазин"):
            PaymentPremiumSuccess(authorized_user).go_back_to_shop()

        with allure.step("Проверка иконки премиума на главной"):
            authorized_user.find_element(*PokemonPremiumLocators.SUCCESS_PREMIUM)
            authorized_user.find_element(*PokemonPremiumLocators.success_premium(PREMIUM_DAYS))

        with allure.step("Настройка явного ожидания и переход на страницу тренера"):
            wait = WebDriverWait(authorized_user, 1)
            PokemonsListPage(authorized_user).go_to_trainer_page()

        with allure.step("Ожидание загрузки страницы тренера"):
            wait.until(
                EC.presence_of_element_located(TrainerPageLocators.MY_TRAINER_ID)
            )

        with allure.step("Проверка двух иконок премиума на странице тренера"):
            wait.until(
                lambda driver: len(driver.find_elements(*TrainerPageLocators.PREMIUM_ICONS)) == 2
            )
            premium_icons = authorized_user.find_elements(*TrainerPageLocators.PREMIUM_ICONS)
            assert len(premium_icons) == 2

        with allure.step("Проверка количества дней премиума"):
            authorized_user.find_element(*TrainerPageLocators.premium_days_left(PREMIUM_DAYS))

        with allure.step("Переход на страницу премиума с тренерской страницы"):
            TrainerPage(authorized_user).go_to_premium_page()

        with allure.step("Проверка одной иконки премиума на странице премиума"):
            wait.until(
                lambda driver: len(driver.find_elements(*TrainerPageLocators.PREMIUM_ICONS)) == 1
            )
            premium_icons = authorized_user.find_elements(*TrainerPageLocators.PREMIUM_ICONS)
            assert len(premium_icons) == 1

        with allure.step("Проверка элементов активного премиума"):
            premium_connected_text = authorized_user.find_element(*PokemonPremiumLocators.PREMIUM_CONNECTED_TEXT)
            cancel_button = authorized_user.find_element(*PokemonPremiumLocators.CANCEL_SUBSCRIPTION_BUTTON)
            assert premium_connected_text.is_displayed()
            assert cancel_button.is_displayed()

    @allure.title("Отмена премиум подписки и проверка UI")
    @pytest.mark.usefixtures("auto_buy_premium_before_test", "auto_cancel_premium_after_test")
    def test_premium_cancel_ui(self, authorized_user):
        with allure.step("Настройка неявного ожидания"):
            authorized_user.implicitly_wait(1)

        with allure.step("Переход на страницу тренера"):
            pokemon_list_page = PokemonsListPage(authorized_user).go_to_trainer_page()
            assert pokemon_list_page.should_be_loaded()

        with allure.step("Переход на страницу премиума"):
            trainer_page = TrainerPage(authorized_user).go_to_premium_page()
            assert trainer_page.should_be_loaded()

        with allure.step("Нажатие кнопки 'Отменить подписку'"):
            cancel_button = authorized_user.find_element(*PokemonPremiumLocators.CANCEL_SUBSCRIPTION_BUTTON)
            assert cancel_button.is_displayed()
            cancel_button.click()

        with allure.step("Подтверждение отмены подписки"):
            authorized_user.find_element(*PokemonPremiumLocators.CANCEL_SUBSCRIPTION_BUTTON_2).click()
            authorized_user.find_element(*PokemonPremiumLocators.CANCEL_SUBSCRIPTION_BUTTON_2)

        with allure.step("Проверка сообщения об отмене подписки"):
            authorized_user.find_element(*PokemonPremiumLocators.CANCELED_PREMIUM)

        with allure.step("Проверка отсутствия иконок премиума на странице премиума"):
            premium_icons = authorized_user.find_elements(*TrainerPageLocators.PREMIUM_ICONS)
            assert len(premium_icons) == 0

        with allure.step("Переход на страницу тренера и проверка отсутствия иконок"):
            pokemon_list_page = PokemonsListPage(authorized_user).go_to_trainer_page()
            assert pokemon_list_page.should_be_loaded()
            assert len(premium_icons) == 0

        with allure.step("Переход на страницу премиума с тренерской страницы"):
            trainer_page = TrainerPage(authorized_user).go_to_premium_page()
            assert trainer_page.should_be_loaded()

        with allure.step("Проверка формы покупки премиума (кнопка и поле ввода)"):
            authorized_user.find_element(*PokemonPremiumLocators.GO_TO_PAYMENT_BUTTON)
            authorized_user.find_element(*PokemonPremiumLocators.COUNT_DAYS_INPUT)
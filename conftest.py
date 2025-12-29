import os
from selenium.webdriver import Chrome
from pages.login_page import LoginPage
from dotenv import load_dotenv
import random
import time
import pytest
import allure
from api_client import ApiClient
from config.api_config import POKEMON_API_URL, headers, LAVKA_API_URL
from test_data.constants import PREMIUM_DAYS, TEST_VALID_CARD, TEST_INVALID_CARD, SECURE_CODE, CARD_NAME, CARD_CVV, CARD_DATA
import sys
import os
import io
import pytest
from PIL import Image, ImageChops
from pathlib import Path


@pytest.fixture
def driver():
    driver = Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def authorized_user(driver):
    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login(os.getenv("EMAIL"), os.getenv("PASSWORD"))
    time.sleep(1)

    yield driver


@pytest.fixture(scope="session", autouse=True)
def load_envs():
    load_dotenv()


@pytest.fixture(scope="function")
def session():
    import requests
    session = requests.Session()
    yield session
    session.close()


@pytest.fixture(scope="function")
def pokemon_api_client(session):
    return ApiClient(session, base_url=POKEMON_API_URL)


@pytest.fixture(scope="function")
def lavka_api_client(session):
    return ApiClient(session, base_url=LAVKA_API_URL)


@pytest.fixture
def valid_card():
    return {
    "card_number": TEST_VALID_CARD,
    "secure_code": SECURE_CODE,
    "card_name": CARD_NAME,
    "card_cvv": CARD_CVV,
    "card_actual": CARD_DATA
  }


@pytest.fixture
def premium_purchase_data(valid_card):
    return {
  "order_type": "premium",
  "details": {
    **valid_card,
    "days": PREMIUM_DAYS
  }
}


@allure.title("Проверка и отмена активной подписки")
@pytest.fixture
def ensure_no_premium(lavka_api_client: ApiClient, pokemon_api_client: ApiClient):
    with allure.step("Проверяем есть ли подписка у нашего тренера"):
        response = pokemon_api_client.get("me", headers=headers)
        body = response.json()["data"][0]
        if body["is_premium"] is True:
            lavka_api_client.post("cancel_premium", headers=headers)

            time.sleep(2)

            response = pokemon_api_client.get("me", headers=headers)
            body = response.json()["data"][0]

            if body["is_premium"] is False:
                print("Существующая подписка успешно отменена")
            else:
                pytest.skip("Не удалось отменить существующую подписку")


@allure.title("Подготовка к тесту по покупки премиум подписки")
@pytest.fixture
def premium_setup(ensure_no_premium, valid_card, auto_cancel_premium_after_test, premium_purchase_data, lavka_api_client: ApiClient,pokemon_api_client: ApiClient):
    with allure.step("Проверяем карту на валидность"):
        try:
            response = lavka_api_client.post("luhn_check", json={

                                  "card_number": TEST_VALID_CARD
                                                                        })
            body = response.json()
            if response.status_code != 200:
                pytest.skip("Не удалось проверить карту")

            if body["status"] != "success":
                pytest.skip("Карта не прошла валидацию")

            print("Карта прошла валидацию")

        except Exception:
            pytest.skip("Не удалось проверить карту")

    yield premium_purchase_data


@allure.title("Покупаем подписку перед прогоном тестов")
@pytest.fixture
def auto_buy_premium_before_test(lavka_api_client: ApiClient, pokemon_api_client: ApiClient, premium_setup):
    with allure.step("покупаем премиум подписку перед прогоном тестов"):
        lavka_api_client.post("payments", headers=headers, json=premium_setup)

    yield


@allure.title("Отменяем подписку ПЕРЕД тестом")
@pytest.fixture
def auto_cancel_premium_before_test(lavka_api_client: ApiClient, pokemon_api_client: ApiClient):
    with allure.step("отменяем подписку"):
        lavka_api_client.post("cancel_premium", headers=headers)

    yield


@allure.title("Отменяем подписку ПОСЛЕ теста")
@pytest.fixture
def auto_cancel_premium_after_test(lavka_api_client: ApiClient, pokemon_api_client: ApiClient):
    yield

    with allure.step("отменяем подписку для возврата системы в исходное состояние"):
        lavka_api_client.post("cancel_premium", headers=headers)

def hide_element(driver, locator):
    if hasattr(locator, "get_attribute"):
        elems = [locator]
    elif isinstance(locator, tuple):
        elems = driver.find_elements(*locator)
    else:
        raise Exception("Некорректный элемент/локатор!")

    for el in elems:
        driver.execute_script(
            "arguments[0].style.transition='none';"
            "arguments[0].style.opacity='0';", el
        )

@pytest.fixture
def screenshot_test(assert_snapshot, request, browser_name):
    def run(
            driver,
            name: str,
            element=None,
            threshold: float = 0.15,
            baseline_dir: str = Path(
                request.node.fspath).parent.resolve() / "__snapshots__" / browser_name / sys.platform,
            diff_dir: str = Path(
                request.node.fspath).parent.resolve() / "__screenshot_diffs__",
            mask: list = None
    ):

        if mask:
            for loc in mask:
                try:
                    hide_element(driver, loc)
                except Exception:
                    pass


        if element is None:
            png = driver.get_screenshot_as_png()
        else:
            if isinstance(element, tuple):
                element = driver.find_element(*element)
            png = element.screenshot_as_png

        try:
            assert_snapshot(png, name=name, threshold=threshold)
            return
        except (AssertionError, ValueError):

            if not os.path.exists(diff_dir):
                os.makedirs(diff_dir)

            baseline_path = os.path.join(baseline_dir, name)

            if name.lower().endswith(".png"):
                name = name[:-4]

            actual_path = os.path.join(diff_dir, f"{name}.actual.png")
            base_copy = os.path.join(diff_dir, f"{name}.baseline.png")
            diff_path = os.path.join(diff_dir, f"{name}.diff.png")

            actual = Image.open(io.BytesIO(png)).convert("RGBA")
            baseline = Image.open(baseline_path).convert("RGBA")

            actual.save(actual_path)
            baseline.save(base_copy)

            if actual.size != baseline.size:
                w = min(actual.width, baseline.width)
                h = min(actual.height, baseline.height)
                actual = actual.crop((0, 0, w, h))
                baseline = baseline.crop((0, 0, w, h))


            diff = ImageChops.difference(baseline, actual)
            mask_img = diff.convert("L").point(lambda v: 255 if v > 10 else 0, mode='1')
            red = Image.new("RGBA", actual.size, (255, 0, 0, 255))
            highlight = actual.convert("RGBA").copy()
            highlight.paste(red, mask=mask_img)

            highlight.save(diff_path)
            pytest.fail(
                f"Snapshot mismatch for '{name}'. "
                f"See {actual_path}, {base_copy}, {diff_path}"
            )

    return run
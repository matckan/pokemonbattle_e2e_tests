from selenium.webdriver.common.by import By


class LoginPageLocators:

    LOGIN_INPUT = (By.ID, "k_email")
    PASSWORD_INPUT = (By.ID, "k_password")
    ENTER_BUTTON = (By.XPATH, "//button[text()='Войти']")
    VERSION = (By.CSS_SELECTOR, ".k_footer_container_version")
    AUTH_POPUP = (By.CLASS_NAME, "style_1_popup_white_in_auth")
    TITLE = (By.CSS_SELECTOR, ".style_1_popup_white_title")
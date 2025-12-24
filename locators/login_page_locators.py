from selenium.webdriver.common.by import By


class LoginPageLocators:

    LOGIN_INPUT = (By.ID, "k_email")
    PASSWORD_INPUT = (By.ID, "k_password")
    ENTER_BUTTON = (By.XPATH, "//button[text()='Войти']")
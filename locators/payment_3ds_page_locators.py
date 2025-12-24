from selenium.webdriver.common.by import By


class Payment3dsPageLocators:
    CODE_INPUT = (By.CSS_SELECTOR, ".threeds_number")
    PAY_BUTTON = (By.XPATH, "//button[@class='style_1_base_button_payment' and text()='Оплатить']")
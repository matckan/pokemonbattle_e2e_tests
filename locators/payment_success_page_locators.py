from selenium.webdriver.common.by import By


class PaymentSuccessPageLocators:
    SUCCESS_HEADER = (By.XPATH, "//h3[text()='Покупка прошла успешно']")
    BACK_LINK = (By.CSS_SELECTOR, ".style_1_base_link_blue.link_back")
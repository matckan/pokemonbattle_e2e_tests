from selenium.webdriver.common.by import By


class PaymentPageLocators:
    CARD_NUMBER_INPUT = (By.CSS_SELECTOR, '.card_number')
    CARD_DATA_INPUT = (By.CSS_SELECTOR, '.card_date')
    CVV_INPUT = (By.CSS_SELECTOR, '.card_csv')
    NAME_INPUT = (By.CSS_SELECTOR, '.card_name')
    ENABLED_PAYMENT_BUTTON = (By.XPATH, "//button[text()='Оплатить' and not(contains(@class, 'disable'))]")
    PAYMENT_HEADER = (By.CSS_SELECTOR, '.payment_header_content_title_text')
    PAYMENT_FORM = (By.CSS_SELECTOR, '.payment_form_card')
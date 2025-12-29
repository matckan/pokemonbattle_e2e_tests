from selenium.webdriver.common.by import By

class PokemonPremiumLocators:
    GO_TO_PAYMENT_BUTTON = (By.CSS_SELECTOR, ".k_buy_premium")
    POK_PREMIUM_HEADER = (By.XPATH, "//div[@class='login__content profile k_page_main_premium']//div[@class='profile-mobile-wrapper']/h1[@class='profile__title']")
    COUNT_DAYS_INPUT = (By.CSS_SELECTOR, ".k_input_days")
    PREMIUM_CONNECTED_TEXT = (By.XPATH, "//div[@class='k_title_premium'][text()='Премиум подключен!']")
    CANCEL_SUBSCRIPTION_BUTTON = (By.ID, "cancel-premium")
    CANCEL_SUBSCRIPTION_BUTTON_2 = (By.ID, "cancel-go-premium")
    CANCELED_PREMIUM = (By.XPATH, "//div[contains(@class, 'k_pre_title_premium') and contains(@class, 'k_big_font_premium') and text()='Вы отменили подписку :(']")
    COST_PER_DAY = (By.CSS_SELECTOR, ".k_skidka_premium")
    SUCCESS_PREMIUM = (By.XPATH, "//div[@class='k_title_premium'][text()='Премиум успешно подключен!']")
    PREMIUM_BLOCK = (By.CSS_SELECTOR, ".k_page_main_premium .profile-mobile-wrapper")
    @staticmethod
    def success_premium(days):
        return By.XPATH, f"//div[contains(@class, 'k_page_ok_premium')]//div[@class='history-info-duration-num' and text()='{days}']"




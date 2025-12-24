from selenium.webdriver.common.by import By


class TrainerPageLocators:
    ACHIEVEMENT_BEGINNING_BUTTON_IS_ACTIVE = (By.CSS_SELECTOR, '.beginning-icon.active')
    MY_TRAINER_ID = (By.XPATH, "//div[@class='copy_number_id'][text()='48786']")
    POK_PREMIUM = (By.CSS_SELECTOR, '.k_trainer_in_button.k_cart_trainer_premium')
    PREMIUM_ICONS = (By.CSS_SELECTOR, '.header_mobile_list_one_link_profile_premium_text.style_1_caption_12_500')

    @staticmethod
    def premium_days_left(days):
        return By.XPATH, f"//div[@class='history-info-duration-num'][text()='{days}']"

from selenium.webdriver.common.by import By


class TrainerPageLocators:
    MY_TRAINER_ID = (By.XPATH, "//div[@class='copy_number_id'][text()='48786']")
    POK_PREMIUM = (By.CSS_SELECTOR, '.k_trainer_in_button.k_cart_trainer_premium')
    PREMIUM_ICONS = (By.CSS_SELECTOR, '.header_mobile_list_one_link_profile_premium_text.style_1_caption_12_500')
    LEVEL = (By.CSS_SELECTOR, '.single_page_body_content_inner_top_list_attr_one.last_child')
    POKEBALLS = (By.XPATH, "//div[contains(@class, 'single_page_body_content_inner_top_list_attr_one') and .//span[text()='Покеболы']]")
    TRAINER_BLOCK = (By.CSS_SELECTOR, '.single_page_body_content_inner_top_list_attr')

    @staticmethod
    def premium_days_left(days):
        return By.XPATH, f"//div[@class='history-info-duration-num'][text()='{days}']"


class Achievements:
    ACHIEVEMENT_BEGINNING = (By.CSS_SELECTOR, '.beginning-icon')
    ACHIEVEMENT_BEGINNING_ACTIVE = (By.CSS_SELECTOR, '.beginning-icon.active')

    ACHIEVEMENT_OUT_OF_BATTLES = (By.CSS_SELECTOR, '.out_of_battles-icon')
    ACHIEVEMENT_OUT_OF_BATTLES_ACTIVE = (By.CSS_SELECTOR, '.out_of_battles-icon.active')

    ACHIEVEMENT_SELF_KNOCKOUT = (By.CSS_SELECTOR, '.self_knockout-icon')
    ACHIEVEMENT_SELF_KNOCKOUT_ACTIVE = (By.CSS_SELECTOR, '.self_knockout-icon.active')

    ACHIEVEMENT_MAX_LEVEL = (By.CSS_SELECTOR, '.max_level-icon')
    ACHIEVEMENT_MAX_LEVEL_ACTIVE = (By.CSS_SELECTOR, '.max_level-icon.active')

    ACHIEVEMENT_ONE_VS_SEVEN = (By.CSS_SELECTOR, '.one_vs_seven-icon')
    ACHIEVEMENT_ONE_VS_SEVEN_ACTIVE = (By.CSS_SELECTOR, '.one_vs_seven-icon.active')

    ACHIEVEMENT_FIVE_BATTLES = (By.CSS_SELECTOR, '.five_battles-icon')
    ACHIEVEMENT_FIVE_BATTLES_ACTIVE = (By.CSS_SELECTOR, '.five_battles-icon.active')

    ACHIEVEMENT_THREE_DEFENDS = (By.CSS_SELECTOR, '.three_defends-icon')
    ACHIEVEMENT_THREE_DEFENDS_ACTIVE = (By.CSS_SELECTOR, '.three_defends-icon.active')






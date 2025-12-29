from selenium.webdriver.common.by import By


class PokemonsListPageLocators:
    TRAINER_ID = (By.CSS_SELECTOR, ".header_card_trainer")
    RANDOM_POKEMON_CARD = (By.XPATH, "//div[@class='pokemons_list_card '][1]")
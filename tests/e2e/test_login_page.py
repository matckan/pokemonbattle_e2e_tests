from locators.pokemons_list_page_locators import PokemonsListPageLocators


class TestTrainerPageLogin:
    def test_trainer_page_login(self, authorized_user):
        assert authorized_user.current_url == "https://pokemonbattle.ru/"
        trainer_element = authorized_user.find_element(*PokemonsListPageLocators.TRAINER_ID)
        random_pokemon = authorized_user.find_element(*PokemonsListPageLocators.RANDOM_POKEMON_CARD)
        assert trainer_element.is_displayed(), "Trainer ID не отображается"
        assert random_pokemon.is_displayed(), "Карта Покемона не отображается"
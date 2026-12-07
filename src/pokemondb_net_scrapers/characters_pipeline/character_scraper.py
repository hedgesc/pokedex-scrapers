from pokedex_models.character import Character
from pokedex_models.character_seed import CharacterSeed
from pokemondb_net_scrapers.characters_pipeline.html import CharacterDetailPage
from pokemondb_net_scrapers.urls import serebii_net_image


class CharacterScraper:
    def __init__(self, url: str) -> None:
        self._page = CharacterDetailPage(url)

    def build_character(self, seed: CharacterSeed) -> Character:
        character = Character(
            name=seed.name,
            nameId=seed.nameId,
            characterId=seed.characterId,
            pokemonId=seed.pokemonId,
            generation=seed.generation,
            thumbnailUrl=seed.thumbnailUrl,
            types=list(seed.types),
        )
        tabs = self._page.select_tabs()

        if not tabs:
            return character

        _tab, panel = tabs[0]
        final_evolution = self._page.select_final_evolution_name_id()

        if final_evolution:
            character.finalEvolutionId = final_evolution

        character.imageUrl2 = serebii_net_image(character.pokemonId)
        character.imageUrl1 = panel.select_image()
        stats = panel.select_stats()
        character.hp = stats.hp or 0
        character.attack = stats.attack or 0
        character.defense = stats.defense or 0
        character.specialAttack = stats.specialAttack or 0
        character.specialDefense = stats.specialDefense or 0
        character.speed = stats.speed or 0
        character.total = stats.total or 0
        types = panel.select_types()

        if types:
            character.types = types

        character.abilities = panel.select_abilities()
        return character

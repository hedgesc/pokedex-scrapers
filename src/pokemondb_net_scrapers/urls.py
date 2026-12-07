"""Site-specific URL helpers for pokemondb.net (and related image hosts)."""

from pokemondb_net_scrapers.config import settings


def character_detail_url(name_id: str) -> str:
  return settings.base_dex_url + name_id


def dex_game_url(name_id: str) -> str:
  return settings.base_dex_url + "game/" + name_id


def serebii_net_image(pokemon_id: str) -> str:
  return "https://www.serebii.net/pokemon/art/{0}.png".format(pokemon_id)

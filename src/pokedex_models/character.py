from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_snake


class Character(BaseModel):
  # Auto-generates snake_case aliases (characterId -> character_id, etc.) so
  # model_dump(by_alias=True) / pokedex_models.csv line up with CSV headers.
  # populate_by_name keeps the camelCase field names usable for construction.
  model_config = ConfigDict(alias_generator=to_snake, populate_by_name=True)

  name: str
  nameId: str = ''
  characterId: int = 0
  pokemonId: str = ''
  total: int = 0
  hp: int = 0
  attack: int = 0
  defense: int = 0
  specialAttack: int = 0
  specialDefense: int = 0
  speed: int = 0
  alternateName: str = ''
  generation: int = 0
  finalEvolutionId: str = ''
  types: list[str] = Field(default_factory=list)
  abilities: list[str] = Field(default_factory=list)
  thumbnailUrl: str = ''
  # to_snake would otherwise produce image_url_1/image_url_2 - override to
  # match the header's image_url1/image_url2 columns.
  imageUrl1: str = Field(default='', alias='image_url1')
  imageUrl2: str = Field(default='', alias='image_url2')
  isVisible: bool = True
  isAlternateForm: bool = False

  def __init__(self, name: str, **data) -> None:
    # Keeps the old Character(name) construction style working. Site scrapers
    # are responsible for filling nameId (slug rules are site-specific).
    super().__init__(name=name, **data)

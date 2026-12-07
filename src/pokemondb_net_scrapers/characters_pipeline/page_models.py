"""HTML-adjacent DTOs used while parsing pokemondb.net character pages.

These are site-specific scrape intermediates, not shared domain models.
"""

from pydantic import BaseModel


class BaseStats(BaseModel):
  total: int | None = None
  hp: int | None = None
  attack: int | None = None
  defense: int | None = None
  specialAttack: int | None = None
  specialDefense: int | None = None
  speed: int | None = None


class CharacterTab(BaseModel):
  index: int
  name: str
  panel: str

  def __init__(self, index: int | None = None, tab=None, **data) -> None:
    if tab is not None:
      data.setdefault("index", index)
      data.setdefault("name", tab.get_text())
      data.setdefault("panel", tab["href"])
    super().__init__(**data)

  def isAlternateForm(self) -> bool:
    return self.index > 0


class DexMovesTab(BaseModel):
  name: str
  panelId: str

  def __init__(self, tab=None, **data) -> None:
    if tab is not None:
      data.setdefault("name", tab.get_text())
      data.setdefault("panelId", tab["href"])
    super().__init__(**data)

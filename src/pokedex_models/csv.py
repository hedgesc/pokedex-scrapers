"""CSV dump helpers for domain models.

These format a model into headers / row values suitable for the stdlib
``csv`` module. They do not open files or choose output paths — that stays
with the consumer.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel

from pokedex_models.character import Character
from pokedex_models.dex import Dex
from pokedex_models.dex_character import DexCharacter, GameCharacter
from pokedex_models.game_character_move import GameCharacterMove
from pokedex_models.move import Move

# Stable CSV column order per model (snake_case aliases). Order matches the
# historical toCsvString() layouts so existing consumers stay compatible.
_CSV_FIELDNAMES: dict[type[BaseModel], tuple[str, ...]] = {
    Character: (
        "character_id",
        "pokemon_id",
        "generation",
        "name",
        "total",
        "hp",
        "attack",
        "defense",
        "special_attack",
        "special_defense",
        "speed",
        "name_id",
        "alternate_name",
        "types",
        "abilities",
        "final_evolution_id",
        "is_visible",
        "thumbnail_url",
        "image_url1",
        "image_url2",
    ),
    Dex: (
        "dex_id",
        "name_id",
        "name",
        "alternate_name",
        "generation",
    ),
    GameCharacter: (
        "game_id",
        "character_id",
        "pokemon_id",
        "thumbnail_url",
    ),
    DexCharacter: (
        "game_id",
        "character_id",
        "pokemon_id",
        "thumbnail_image",
    ),
    Move: (
        "move_id",
        "name",
        "name_id",
        "type",
        "category",
        "power",
        "accuracy",
        "pp",
        "effect",
        "probability",
    ),
    GameCharacterMove: (
        "game_character_move_id",
        "dex_id",
        "character_id",
        "move_id",
        "generation",
        "is_suggested",
        "power",
        "accuracy",
        "learned_by",
        "learned_by_id",
    ),
}


def csv_fieldnames(model_class: type[BaseModel]) -> list[str]:
    """Return the stable snake_case CSV header columns for ``model_class``."""
    if model_class not in _CSV_FIELDNAMES:
        raise ValueError(f"No CSV fieldnames registered for {model_class.__name__}")

    return list(_CSV_FIELDNAMES[model_class])


def _format_list(values: list[Any]) -> str:
    return "{" + ",".join(str(v) for v in values) + "}"


def _format_value(value: Any) -> str:
    if isinstance(value, bool):
        return "t" if value else "f"

    if isinstance(value, list):
        return _format_list(value)

    if value is None:
        return ""

    return str(value)


def to_csv_dict(model: BaseModel) -> dict[str, str]:
    """Return a snake_case dict of CSV cell values for ``csv.DictWriter``."""
    fieldnames = csv_fieldnames(type(model))
    dumped = model.model_dump(by_alias=True)
    return {name: _format_value(dumped.get(name)) for name in fieldnames}


def to_csv_row(model: BaseModel) -> list[str]:
    """Return CSV cell values in ``csv_fieldnames`` order for ``csv.writer``."""
    return list(to_csv_dict(model).values())

from pydantic import BaseModel, ConfigDict, model_validator
from pydantic.alias_generators import to_snake

from pokedex_models.game_move import GameMove


class GameCharacterMove(BaseModel):
    model_config = ConfigDict(alias_generator=to_snake, populate_by_name=True)

    characterId: int
    dexName: str
    dexNameId: str = ""
    generation: int
    moveName: str = ""
    moveNameId: str = ""
    power: str = ""
    accuracy: str = ""
    learnedBy: str = ""
    learnedById: str = ""
    gameCharacterMoveId: int = 0
    dexId: int = 0
    moveId: int = 0
    isSuggested: bool = False

    def __init__(self, *args, **data) -> None:
        # The fourth positional argument is a GameMove, not a stored field.
        # It is expanded into move columns before validation.
        for field_name, value in zip(("characterId", "dexName", "generation", "game_move"), args):
            data.setdefault(field_name, value)
        super().__init__(**data)

    @model_validator(mode="before")
    @classmethod
    def _expand_game_move(cls, data):
        if not isinstance(data, dict):
            return data

        game_move = data.pop("game_move", None)
        if isinstance(game_move, GameMove):
            data.setdefault("moveName", game_move.moveName)
            data.setdefault("moveNameId", game_move.moveNameId)
            data.setdefault("power", game_move.power)
            data.setdefault("accuracy", game_move.accuracy)
            data.setdefault("learnedBy", game_move.learnedBy)
            data.setdefault("learnedById", game_move.learnedById)

        return data

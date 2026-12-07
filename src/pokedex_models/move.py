from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_snake


class Move(BaseModel):
    # Auto-generates snake_case aliases (moveId -> move_id, etc.) so
    # model_dump(by_alias=True) / pokedex_models.csv line up with CSV headers.
    # populate_by_name keeps the camelCase field names usable for construction.
    model_config = ConfigDict(alias_generator=to_snake, populate_by_name=True)

    name: str
    nameId: str
    type: str
    category: str
    power: str
    accuracy: str
    pp: str
    effect: str
    probability: str
    # Assigned by the site scraper after scraping (sequential across the whole
    # scrape) - left at 0 until then.
    moveId: int = 0

    def __init__(self, *args, **data) -> None:
        # pydantic's generated __init__ only accepts keyword arguments - this
        # keeps the existing Move(name, nameId, type, category, power,
        # accuracy, pp, effect, probability) positional-call convention
        # working.
        for fieldName, value in zip(
            ('name', 'nameId', 'type', 'category', 'power', 'accuracy', 'pp', 'effect', 'probability'), args
        ):
            data.setdefault(fieldName, value)
        super().__init__(**data)

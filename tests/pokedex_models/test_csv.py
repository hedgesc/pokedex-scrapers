from pokedex_models.character import Character
from pokedex_models.csv import csv_fieldnames, to_csv_dict, to_csv_row
from pokedex_models.dex import Dex
from pokedex_models.dex_character import DexCharacter, GameCharacter
from pokedex_models.game_character_move import GameCharacterMove
from pokedex_models.game_move import GameMove
from pokedex_models.move import Move


def makeCharacter(**overrides):
	c = Character(
		"Bulbasaur",
		characterId=1,
		pokemonId="0001",
		generation=1,
		total=318,
		hp=45,
		attack=49,
		defense=49,
		specialAttack=65,
		specialDefense=65,
		speed=45,
		nameId="bulbasaur",
		alternateName="",
		types=["Grass", "Poison"],
		abilities=["Overgrow", "Chlorophyll"],
		finalEvolutionId="venusaur",
		isVisible=True,
		thumbnailUrl="thumb.png",
		imageUrl1="img1.png",
		imageUrl2="img2.png",
	)

	for k, v in overrides.items():
		setattr(c, k, v)

	return c


def test_character_csv_fieldnames():
	assert csv_fieldnames(Character) == [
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
	]


def test_character_to_csv_dict_formats_lists_and_bools():
	d = to_csv_dict(makeCharacter())

	assert d["types"] == "{Grass,Poison}"
	assert d["abilities"] == "{Overgrow,Chlorophyll}"
	assert d["is_visible"] == "t"
	assert d["name"] == "Bulbasaur"
	assert d["character_id"] == "1"


def test_character_to_csv_row_matches_fieldnames_order():
	c = makeCharacter()
	row = to_csv_row(c)
	fields = csv_fieldnames(Character)

	assert len(row) == len(fields)
	assert row[fields.index("types")] == "{Grass,Poison}"
	assert row[fields.index("is_visible")] == "t"


def test_character_to_csv_dict_with_single_type_and_ability():
	d = to_csv_dict(makeCharacter(types=["Grass"], abilities=["Overgrow"]))
	assert d["types"] == "{Grass}"
	assert d["abilities"] == "{Overgrow}"


def test_character_to_csv_dict_with_empty_lists():
	d = to_csv_dict(makeCharacter(types=[], abilities=[]))
	assert d["types"] == "{}"
	assert d["abilities"] == "{}"


def test_character_to_csv_dict_false_is_visible():
	d = to_csv_dict(makeCharacter(isVisible=False))
	assert d["is_visible"] == "f"


def test_dex_to_csv_row():
	d = Dex(1, "red-blue-yellow", "Red/Blue/Yellow", "Red, Blue & Yellow", 1)
	assert to_csv_row(d) == [
		"1",
		"red-blue-yellow",
		"Red/Blue/Yellow",
		"Red, Blue & Yellow",
		"1",
	]


def test_game_character_to_csv_row():
	gc = GameCharacter("bulbasaur", "0001", "thumb.png")
	gc.gameId = 1
	gc.characterId = 5
	assert to_csv_row(gc) == ["1", "5", "0001", "thumb.png"]


def test_dex_character_to_csv_row():
	dc = DexCharacter("bulbasaur", "0001", "thumb.png")
	dc.gameId = 1
	dc.characterId = 5
	assert to_csv_row(dc) == ["1", "5", "0001", "thumb.png"]


def test_move_to_csv_row():
	m = Move("Tackle", "tackle", "Normal", "Physical", "40", "100", "35", "Inflicts regular damage.", "—")
	m.moveId = 1
	assert to_csv_row(m) == [
		"1",
		"Tackle",
		"tackle",
		"Normal",
		"Physical",
		"40",
		"100",
		"35",
		"Inflicts regular damage.",
		"—",
	]


def test_game_character_move_to_csv_row():
	move = GameMove("Tackle", "tackle", "40", "100")
	move.setLearnedByInfo("Lv.", "7")

	row = GameCharacterMove(5, "Sword/Shield", 8, move, dexNameId="sword-shield")
	row.gameCharacterMoveId = 1
	row.dexId = 15
	row.moveId = 33
	row.isSuggested = True

	assert to_csv_row(row) == ["1", "15", "5", "33", "8", "t", "40", "100", "Lv.", "7"]


def test_csv_fieldnames_unknown_model_raises():
	class NotRegistered:
		pass

	try:
		csv_fieldnames(NotRegistered)  # type: ignore[arg-type]
		assert False, "expected ValueError"
	except ValueError as exc:
		assert "NotRegistered" in str(exc)

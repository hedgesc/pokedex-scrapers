from pokedex_models.character import Character
from pokedex_models.character_seed import CharacterSeed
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


# --- Character -------------------------------------------------------------

def test_character_defaults():
	c = Character("Bulbasaur")
	assert c.abilities == []
	assert c.thumbnailUrl == ""
	assert c.imageUrl1 == ""
	assert c.imageUrl2 == ""
	assert c.isVisible is True
	assert c.nameId == ""


def test_character_model_dump_default_uses_field_names():
	c = makeCharacter()
	dumped = c.model_dump()

	assert dumped["characterId"] == 1
	assert dumped["imageUrl1"] == "img1.png"
	assert dumped["imageUrl2"] == "img2.png"


def test_character_model_dump_by_alias_uses_snake_case():
	c = makeCharacter()
	dumped = c.model_dump(by_alias=True)

	assert dumped["character_id"] == 1
	assert dumped["pokemon_id"] == "0001"
	assert dumped["special_attack"] == 65
	assert dumped["special_defense"] == 65
	assert dumped["name_id"] == "bulbasaur"
	assert dumped["alternate_name"] == ""
	assert dumped["final_evolution_id"] == "venusaur"
	assert dumped["is_visible"] is True
	assert dumped["thumbnail_url"] == "thumb.png"
	# to_snake would otherwise produce image_url_1/image_url_2 - these are
	# explicitly overridden to match csv header columns.
	assert dumped["image_url1"] == "img1.png"
	assert dumped["image_url2"] == "img2.png"


def test_character_populate_by_name_allows_construction_by_alias():
	c = Character.model_validate({"name": "Pikachu", "character_id": 25, "image_url1": "a.png"})

	assert c.characterId == 25
	assert c.imageUrl1 == "a.png"


# --- Dex ---------------------------------------------------------------

def test_dex_model_dump_by_alias_uses_generation_column():
	d = Dex(1, "red-blue-yellow", "Red/Blue/Yellow", "Red, Blue & Yellow", 1)
	dumped = d.model_dump(by_alias=True)

	assert dumped["dex_id"] == 1
	assert dumped["name_id"] == "red-blue-yellow"
	# to_snake would leave "gen" unchanged - it's explicitly aliased to
	# match the header's generation column.
	assert dumped["generation"] == 1


def test_dex_populate_by_name_allows_construction_by_alias():
	d = Dex.model_validate({
		"dex_id": 2,
		"name_id": "gold-silver-crystal",
		"name": "Gold/Silver/Crystal",
		"alternate_name": "",
		"generation": 2,
	})

	assert d.dexId == 2
	assert d.gen == 2


def test_dex_construction_by_keyword_field_name():
	d = Dex(dexId=3, nameId="ruby-sapphire", name="Ruby/Sapphire", alternateName="", gen=3)

	assert d.dexId == 3
	assert d.gen == 3


# --- GameCharacter -------------------------------------------------------

def test_game_character_defaults():
	gc = GameCharacter("bulbasaur", "0001", "thumb.png")
	assert gc.gameId == 0
	assert gc.characterId == 0


def test_game_character_model_dump_by_alias_uses_snake_case():
	gc = GameCharacter("bulbasaur", "0001", "thumb.png")
	gc.gameId = 1
	gc.characterId = 5
	dumped = gc.model_dump(by_alias=True)

	assert dumped["game_id"] == 1
	assert dumped["character_id"] == 5
	assert dumped["pokemon_id"] == "0001"
	assert dumped["thumbnail_url"] == "thumb.png"
	assert dumped["name_id"] == "bulbasaur"


def test_game_character_populate_by_name_allows_construction_by_alias():
	gc = GameCharacter.model_validate({
		"name_id": "bulbasaur",
		"pokemon_id": "0001",
		"thumbnail_url": "thumb.png",
		"game_id": 1,
		"character_id": 5,
	})

	assert gc.nameId == "bulbasaur"
	assert gc.gameId == 1
	assert gc.characterId == 5


# --- Move ------------------------------------------------------------------

def test_move_defaults_before_move_id_set():
	m = Move("Tackle", "tackle", "Normal", "Physical", "40", "100", "35", "Inflicts regular damage.", "—")
	assert m.moveId == 0


def test_move_model_dump_by_alias_uses_snake_case():
	m = Move("Tackle", "tackle", "Normal", "Physical", "40", "100", "35", "Inflicts regular damage.", "—")
	m.moveId = 1
	dumped = m.model_dump(by_alias=True)

	assert dumped["move_id"] == 1
	assert dumped["name"] == "Tackle"
	assert dumped["name_id"] == "tackle"
	assert dumped["type"] == "Normal"
	assert dumped["category"] == "Physical"
	assert dumped["pp"] == "35"


def test_move_populate_by_name_allows_construction_by_alias():
	m = Move.model_validate({
		"name": "Tackle",
		"name_id": "tackle",
		"type": "Normal",
		"category": "Physical",
		"power": "40",
		"accuracy": "100",
		"pp": "35",
		"effect": "Inflicts regular damage.",
		"probability": "—",
		"move_id": 1,
	})

	assert m.nameId == "tackle"
	assert m.moveId == 1


# --- DexCharacter ------------------------------------------------------

def test_dex_character_defaults():
	dc = DexCharacter("bulbasaur", "0001", "thumb.png")
	assert dc.gameId == 0
	assert dc.characterId == 0


# --- GameMove -------------------------------------------------------------

def test_game_move_defaults_before_learned_by_set():
	m = GameMove("Thunderbolt", "thunderbolt", "90", "100")
	assert m.learnedBy == ""
	assert m.learnedById == ""


def test_game_move_set_learned_by_info():
	m = GameMove("Thunderbolt", "thunderbolt", "90", "100")
	m.setLearnedByInfo("TM", "25")
	assert m.learnedBy == "TM"
	assert m.learnedById == "25"


# --- GameCharacterMove --------------------------------------------------

def test_game_character_move_copies_fields_from_game_move():
	move = GameMove("Tackle", "tackle", "40", "100")
	move.setLearnedByInfo("Lv.", "7")

	row = GameCharacterMove(5, "Sword/Shield", 8, move, dexNameId="sword-shield")

	assert row.characterId == 5
	assert row.generation == 8
	assert row.dexNameId == "sword-shield"
	assert row.moveName == "Tackle"
	assert row.moveNameId == "tackle"
	assert row.power == "40"
	assert row.accuracy == "100"
	assert row.learnedBy == "Lv."
	assert row.learnedById == "7"


# --- CharacterSeed ------------------------------------------------------

def test_character_seed_does_not_derive_name_id():
	# Slug rules are site-specific; scrapers fill nameId.
	seed = CharacterSeed("Mr. Mime")
	assert seed.nameId == ""
	assert seed.characterId == 0

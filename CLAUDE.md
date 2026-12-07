# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A multi-package monorepo that scrapes Pokémon/game/move data. Domain models and HTTP helpers are site-agnostic; pokemondb.net-specific HTML parsing and Scrapers live in their own package so another site scraper can be added without rewriting the relational models.

## Commands

Install (editable, with dev/test deps):
```
pip install -e ".[dev]"
```

Run tests:
```
python -m pytest
python -m pytest tests/pokemondb_net_scrapers/test_config.py
python -m pytest tests/pokemondb_net_scrapers/test_config.py::test_default_base_url
```
`pyproject.toml` sets `testpaths = ["tests"]` and `pythonpath = ["src"]`, so pytest can locate packages even without the editable install, but prefer the editable install for normal development. Test subdirs under `tests/` deliberately have **no** `__init__.py` so they do not shadow the real packages in `src/`.

## Architecture

One distribution (`pokedex-scrapers`) installs three import packages under `src/`:

```
src/
  pokedex_models/          # site-agnostic pydantic domain models + csv dump helpers
  scraping_shared/         # site-agnostic HTTP / BeautifulSoup helpers
  pokemondb_net_scrapers/  # pokemondb.net config, HTML, Scrapers, facade
tests/
  pokedex_models/
  scraping_shared/
  pokemondb_net_scrapers/
```

**Dependency direction:** site packages may import `pokedex_models` and `scraping_shared`; those two never import a site package. A future `serebii_net_scrapers` would follow the same rule.

### `pokedex_models`

Relational CSV row types (`Character`, `CharacterSeed`, `Dex`, `DexCharacter`, `GameCharacter`, `Move`, `GameMove`, `GameCharacterMove`). Pydantic `BaseModel`s with `alias_generator=to_snake` and `populate_by_name` so `model_dump(by_alias=True)` yields snake_case keys.

- No site URLs, slug derivation, or file I/O on these models.
- `pokedex_models.csv` exposes `csv_fieldnames`, `to_csv_row`, and `to_csv_dict` (list cells as `{a,b}`, bools as `t`/`f`). Consumers write files themselves.

### `scraping_shared`

`web.getHtml` / `createHtmlParserFromUrl` / `getHtmlParser` — the only shared fetch/parse entry points.

### `pokemondb_net_scrapers`

- **`config.py`** — `Settings` singleton (`settings`), `POKEMONDB_` env / `.env` overrides, computed pokemondb.net URLs.
- **`facade.py`** — public API re-exported from the package root: `list_seed_characters`, `build_character`, `list_moves`, `list_dex_characters`, `build_character_moves`.
- **`urls.py`** — site URL / image helpers (e.g. serebii art URL used when building a Character).
- **`utils/parsing.py`** — pokemondb.net slug rules (`convertToId`, `convertToDexNameId`). Scrapers fill `nameId` / `dexNameId` using these; shared models do not.
- **`characters_pipeline/`**, **`dexes_pipeline/`**, **`moves_pipeline/`** — each has HTML page classes plus a `*Scraper` that scrapes via `_page` and returns `pokedex_models` instances. Site-only HTML DTOs (`BaseStats`, `CharacterTab`, `DexMovesTab`) live in `characters_pipeline/page_models.py`.
- **`shared/infocard_html.py`** — pokemondb.net infocard markup shared across character/dex pipelines (not in `scraping_shared` because it is site-specific).

**Style note:** older code uses camelCase for methods/attributes (`convertToId`, model field names like `characterId`); newer pipeline/facade code uses snake_case for methods. Match the surrounding file. Model fields stay camelCase with snake_case aliases.

`archive_v1/`, `archive_v2/`, and `archive_v3/` are unmaintained reference snapshots. Do not import from or update them.

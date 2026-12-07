# pokedex-scrapers

A multi-package Python project for scraping pokedex data. Site scrapers share domain models and HTTP helpers so a second source (e.g. serebii.net) can reuse them without rewriting the relational row types.

## Packages

| Package | Role |
| --- | --- |
| `pokedex_models` | Site-agnostic pydantic models (`Character`, `Move`, `Dex`, joins…) plus CSV dump helpers |
| `scraping_shared` | Site-agnostic HTTP fetch / BeautifulSoup helpers |
| `pokemondb_net_scrapers` | pokemondb.net config, HTML pages, Scrapers, and facade |

Install once; hatch ships all three import packages in the `pokedex-scrapers` distribution.

## Setup

Requires Python >= 3.14.0.

```
git clone https://github.com/chedges27/pokedex-scrapers.git
cd pokedex-scrapers
pip install -e ".[dev]"
```

## Using the pokemondb.net facade

```python
from pokedex_models.csv import csv_fieldnames, to_csv_row
import pokemondb_net_scrapers as scrapers
import csv

seeds = scrapers.list_seed_characters()
characters = [scrapers.build_character(seed) for seed in seeds[:10]]

with open("characters.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(csv_fieldnames(type(characters[0])))
    for character in characters:
        writer.writerow(to_csv_row(character))
```

This package does **not** write CSV files itself. `pokedex_models.csv` formats headers and row values (`list[str]` / `dict` with `{a,b}` list cells and `t`/`f` bools); the consumer owns paths and I/O.

Other facade entry points: `list_moves()`, `list_dex_characters(dex_id)`, `build_character_moves(seed)`.

## Running tests

```
python -m pytest
```

Tests live under `tests/<package>/` (mirroring the three packages), not inside `src/`.

```
python -m pytest tests/pokedex_models
python -m pytest tests/pokemondb_net_scrapers/test_config.py::test_default_base_url
```

## Versioning

The package version is derived from git tags via [hatch-vcs](https://github.com/ofek/hatch-vcs) — there is no version string to bump by hand. To cut a release, tag the commit (`vX.Y.Z`) and push the tag:

```
git tag v0.1.0
git push origin v0.1.0
```

Building from that exact commit produces a wheel/sdist versioned `0.1.0`. Commits after a tag get a dev version (e.g. `0.1.1.dev3+g<sha>`).

To install a specific version in a Docker image, install directly from the git tag:

```dockerfile
RUN pip install "pokedex-scrapers @ git+https://github.com/chedges27/pokedex-scrapers.git@v0.1.0"
```

or build the wheel for that tag first and `COPY` it into the image.

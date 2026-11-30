<p align="center">
  <img src="https://raw.githubusercontent.com/DeszczynskiPrzemyslaw/tibiadata-api-py/main/assets/tibiadatalogo.png" alt="TibiaData logo" width="100" height="100">
  &nbsp;&nbsp;&nbsp;
  <img src="https://raw.githubusercontent.com/DeszczynskiPrzemyslaw/tibiadata-api-py/main/assets/pythonlogo.png" alt="Python logo" width="100" height="100">
</p>

<h1 align="center">tibiadata-api-py</h1>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.13%2B-3776AB?logo=python&amp;logoColor=white" alt="Python 3.13 or newer"></a>
  <a href="https://docs.tibiadata.com/"><img src="https://img.shields.io/badge/TibiaData_API-v5-4B7086" alt="TibiaData API v5"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-438A5E" alt="MIT license"></a>
</p>

A synchronous Python client for the [TibiaData API](https://tibiadata.com/).
It requests JSON data from TibiaData and converts the responses into Pydantic
models, so their fields can be accessed as Python attributes.

- **Library version:** `1.0.0`
- **API version:** TibiaData API v5, using `https://api.tibiadata.com/v5`.
- **Python:** >= 3.13
- **License:** [MIT](LICENSE).

TibiaData provides information from Tibia's website. This client is a separate
project and is not an official TibiaData or CipSoft client.

For API details, see the [official TibiaData documentation](https://docs.tibiadata.com/),
its [Swagger specification](https://docs.tibiadata.com/swagger.json), and the
[TibiaData API version overview](https://tibiadata.com/docs/).

## Installation

Install the library with pip:

```bash
python -m pip install tibiadata-api-py
```

## Quick start

```python
from tibia_data_api import Client

client = Client()

response = client.worlds()

if response and response.worlds:
    for world in response.worlds.regular_worlds or []:
        print(world.name, world.players_online)

client.session.close()
```

The client builds a URL for the selected method, makes a synchronous HTTP
request through a cached session, and parses the JSON into a response model.
Fields can be absent or `None`; check them before accessing nested data.

For example, a character response has both a response wrapper and a nested
character object:

```python
from tibia_data_api import Client

client = Client()
response = client.character("Pishzinho")

if response and response.character and response.character.character:
    character = response.character.character
    print(character.name, character.level, character.world)

client.session.close()
```

### Looking up spells

`spell()` accepts either a spell ID or an exact formula:

```python
from tibia_data_api import Client

client = Client()
by_id = client.spell("woundcleansing")
by_formula = client.spell("exura ico")

if by_formula and by_formula.spell:
    print(by_formula.spell.name)

client.session.close()
```

Formula lookup uses the local map in [`options.py`](tibia_data_api/options.py).
It ignores letter case and whitespace at the start and end of the formula.
Known spell IDs take precedence over matching formulas; unknown values are sent
to the API unchanged as IDs. Formula entries containing placeholders must be
matched as written in the map. The map is a snapshot and can become outdated.

### Parameter suggestions

The client provides type-based editor suggestions for world names, house towns,
highscore categories and vocations. These are local lists in
[`options.py`](tibia_data_api/options.py), not live API data. They may be
outdated and are intended only as a convenience: they do not enforce values at
runtime, although a type checker may flag values not present in the lists.

For `highscores()`, TibiaData's hosted API currently restricts the vocation
filter to `"all"`; other listed values may be rejected. See the
[official endpoint documentation](https://docs.tibiadata.com/#highscores-of-tibia-1).

## Methods and response models

Each method returns the Pydantic response model shown below when the response
can be parsed. Models are defined in [`tibia_data_api/models.py`](tibia_data_api/models.py).
The last column links to the corresponding TibiaData API operation and schema.

| Client method | Response model | Main data | TibiaData API |
| --- | --- | --- | --- |
| `boostableBosses()` | `BoostableBossesResponse` | `boostable_bosses`: boosted boss and boss list | [Boostable bosses](https://docs.tibiadata.com/#list-of-boostable-bosses-1) |
| `character(name)` | `CharacterResponse` | `character`: character, account and related data | [Character](https://docs.tibiadata.com/#show-one-character-1) |
| `creature(race)` | `CreatureResponse` | `creature`: details for a creature race ID | [Creature](https://docs.tibiadata.com/#show-one-creature-1) |
| `creatures()` | `CreaturesResponse` | `creatures`: boosted creature and creature list | [Creatures](https://docs.tibiadata.com/#list-of-creatures-1) |
| `fansites()` | `FansitesResponse` | `fansites`: promoted and supported fansites | [Fansites](https://docs.tibiadata.com/#promoted-and-supported-fansites-1) |
| `guild(name)` | `GuildResponse` | `guild`: guild details and members | [Guild](https://docs.tibiadata.com/#show-one-guild-1) |
| `guilds(world)` | `GuildsResponse` | `guilds`: active guilds and guilds in formation | [Guilds](https://docs.tibiadata.com/#list-all-guilds-from-a-world-1) |
| `highscores(world, category="experience", vocation="all", page=1)` | `HighscoresResponse` | `highscores`: ranking entries and page information | [Highscores](https://docs.tibiadata.com/#highscores-of-tibia-1) |
| `house(world, house_id)` | `HouseResponse` | `house`: house details and status | [House](https://docs.tibiadata.com/#house-view-1) |
| `houses(world, town)` | `HousesResponse` | `houses`: house and guildhall lists | [Houses](https://docs.tibiadata.com/#list-of-houses-1) |
| `killStatistics(world)` | `KillstatisticsResponse` | `killstatistics`: entries and totals | [Kill statistics](https://docs.tibiadata.com/#the-killstatistics-1) |
| `newsArchive(days=90)` | `NewsListResponse` | `news`: archive entries | [News archive](https://docs.tibiadata.com/#show-news-archive-with-days-filter-1) |
| `news(news_id)` | `NewsResponse` | `news`: one article | [News article](https://docs.tibiadata.com/#show-one-news-entry-1) |
| `newsLatest()` | `NewsListResponse` | `news`: latest articles | [Latest news](https://docs.tibiadata.com/#show-newslist-90-days-1) |
| `newsNewsticker()` | `NewsListResponse` | `news`: news ticker entries | [Newsticker](https://docs.tibiadata.com/#show-news-tickers-90-days-1) |
| `spell(spell_id)` | `SpellResponse` | `spell`: spell details | [Spell](https://docs.tibiadata.com/#show-one-spell-1) |
| `spells()` | `SpellsResponse` | `spells`: spell list | [Spells](https://docs.tibiadata.com/#list-all-spells-1) |
| `world(name)` | `WorldResponse` | `world`: world details and online players | [World](https://docs.tibiadata.com/#show-one-world-1) |
| `worlds()` | `WorldsResponse` | `worlds`: regular and tournament worlds | [Worlds](https://docs.tibiadata.com/#list-of-all-worlds-1) |

Response models also expose `information`, which can include API version,
timestamp, source URLs and status. Their fields are optional and additional
JSON fields not defined in the models are ignored. This makes partial responses
possible but also means a newly added API field is not automatically exposed.

## Errors

Client methods return their response model or raise a subclass of
`TibiaDataApiException`. The exception types are available from
`tibia_data_api`:

- `TibiaDataTimeoutError`: the connection or read timeout was exceeded.
- `TibiaDataRequestError`: the request could not be completed; timeouts are
  also a subclass of this exception.
- `TibiaDataResponseError`: an HTTP error, invalid JSON or invalid model data.
  Its `status_code` and `error_code` attributes provide details when available.

For example:

```python
from tibia_data_api import Client, TibiaDataRequestError, TibiaDataResponseError

client = Client(stale_if_error=False)

try:
    response = client.world("Nonexistentworldxyz")
    if response.world:
        print(response.world.name)
except TibiaDataResponseError as error:
    print(error.status_code, error.error_code, str(error))
except TibiaDataRequestError as error:
    print(error)
finally:
    client.session.close()
```

The original connection, timeout, JSON parsing and model validation exceptions
are preserved as the exception's `__cause__` when applicable.

By default, the timeout is `(3.05, 20)` seconds for connection and read. To
configure it, pass a number or a `(connect, read)` tuple to `Client`:

```python
client = Client(timeout=(5, 30))
```

The read timeout limits the wait between received bytes, not the total request
duration. See the [Requests timeout documentation](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts).

## Cache

The client uses a `requests-cache` SQLite cache named
`tibia_api_cache_v5.sqlite` in the system's user cache directory, under
`tibia_data_api`. Only HTTP 200 responses are eligible for caching. The
configured default expiry is 5 minutes, with
shorter settings for worlds (60 seconds) and guilds (120 seconds), and a
15-minute setting for boostable bosses, creatures, fansites, highscores and
spells. Other endpoints use the default. The session also respects HTTP cache
headers, so server-provided policies can affect the actual expiry.

**Stale fallback is enabled by default.** If a refresh fails, an expired
response may be returned for up to 300 seconds after its expiry. This includes
connection errors and HTTP errors such as 404 or 500: older data can therefore
be returned instead of an exception. The response model does not indicate that
the fallback was used. To disable it and receive errors from failed refreshes:

```python
client = Client(stale_if_error=False)
```

Changing the configured API version in [`api_config.py`](tibia_data_api/api_config.py)
also changes the cache name; supporting a new API version still requires
checking its endpoints and response models.

## Tests

Run the tests from a repository checkout:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

Integration tests require a working TibiaData API.

## License

This project is distributed under the [MIT License](LICENSE).

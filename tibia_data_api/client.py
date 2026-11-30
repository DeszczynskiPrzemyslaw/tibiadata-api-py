from pydantic import ValidationError
from requests.exceptions import HTTPError, RequestException, Timeout
from requests_cache import CachedSession
from .exceptions import TibiaDataRequestError, TibiaDataResponseError, TibiaDataTimeoutError
from .models import *
from .options import HighscoreCategory, SPELL_FORMULAS, Town, Vocation, World
from . import api_config

class Client:
    """
    Client for TibiaData API endpoints.

    Endpoint methods return a response model or raise a ``TibiaDataApiException``
    subclass. By default, cached responses can be used for up to five minutes
    after expiry if a request fails; use ``stale_if_error=False`` to disable it.
    """

    ENDPOINTS = {
        'boostableBosses': 'boostablebosses/',
        'character': 'character/{name}',
        'creature': 'creature/{race}',
        'creatures': 'creatures',
        'fansites': 'fansites',
        'guild': 'guild/{name}',
        'guilds': 'guilds/{world}',
        'highscores': 'highscores/{world}/{category}/{vocation}/{page}',
        'house': 'house/{world}/{house_id}',
        'houses': 'houses/{world}/{town}',
        'killStatistics': 'killstatistics/{world}',
        'newsArchive': 'news/archive/{days}',
        'news': 'news/id/{news_id}',
        'newsLatest': 'news/latest',
        'newsNewsticker': 'news/newsticker',
        'spell': 'spell/{spell_id}',
        'spells': 'spells',
        'world': 'world/{name}',
        'worlds': 'worlds',
    }

    def __init__(self, timeout: float | tuple[float, float] = (3.05, 20), stale_if_error: bool = True):
        """
        Initialize the client and its version-specific cached session.

        Args:
            timeout: Requests timeout in seconds, or a (connect, read) tuple.
            stale_if_error: Use cached responses for up to 300 seconds after
            expiry if a request fails, including HTTP error responses.
        """
        self.timeout = timeout
        self.base_url = api_config.api_base_url()
        self.session = CachedSession(
            cache_name=f'tibia_data_api/tibia_api_cache_{api_config.API_VERSION}',
            use_cache_dir=True,
            cache_control=True,
            expire_after=300,
            urls_expire_after={
                f'{self.base_url}/world/*': 60,
                f'{self.base_url}/worlds': 60,
                f'{self.base_url}/guild/*': 120,
                f'{self.base_url}/guilds/*': 120,
                f'{self.base_url}/boostablebosses': 900,
                f'{self.base_url}/creature/*': 900,
                f'{self.base_url}/creatures': 900,
                f'{self.base_url}/fansites': 900,
                f'{self.base_url}/highscores/*': 900,
                f'{self.base_url}/spell/*': 900,
                f'{self.base_url}/spells': 900,
            },
            allowable_codes=[200],
            stale_if_error=300 if stale_if_error else False,
            )

    def _request(self, response_class, endpoint, **params):
        """
        Request an endpoint and parse its JSON into a response model.

        Args:
            response_class: Model class used to parse the JSON response.
            endpoint: Key in ``ENDPOINTS`` identifying the route.
            **params: Values substituted into the endpoint's route template.

        Returns:
            An instance of ``response_class``.

        Raises:
            TibiaDataTimeoutError: The connection or read timeout was exceeded.
            TibiaDataRequestError: The request could not be completed.
            TibiaDataResponseError: The API returned an HTTP error, invalid
                JSON or data that cannot be parsed into the response model.
        """
        try:
            route = self.ENDPOINTS[endpoint].format(**params)
            response = self.session.get(f'{self.base_url}/{route}', timeout=self.timeout)
        except Timeout as exc:
            raise TibiaDataTimeoutError('The TibiaData request timed out') from exc
        except HTTPError as exc:
            if exc.response is None:
                raise TibiaDataRequestError('The TibiaData request failed') from exc
            response = exc.response
        except RequestException as exc:
            raise TibiaDataRequestError('The TibiaData request failed') from exc

        try:
            data = response.json()
        except ValueError as exc:
            raise TibiaDataResponseError(
                f'TibiaData returned invalid JSON (HTTP {response.status_code})',
                status_code=response.status_code,
            ) from exc

        if not 200 <= response.status_code < 300:
            information = data.get('information') if isinstance(data, dict) else None
            status = information.get('status') if isinstance(information, dict) else None
            message = status.get('message') if isinstance(status, dict) else None
            error_code = status.get('error') if isinstance(status, dict) else None
            raise TibiaDataResponseError(
                message if isinstance(message, str) and message else f'TibiaData returned HTTP {response.status_code}',
                status_code=response.status_code,
                error_code=error_code if isinstance(error_code, int) else None,
            )

        if not isinstance(data, dict):
            raise TibiaDataResponseError(
                'TibiaData returned an unexpected JSON structure',
                status_code=response.status_code,
            )
        try:
            return response_class(**data)
        except ValidationError as exc:
            raise TibiaDataResponseError(
                'TibiaData returned data that does not match the response model',
                status_code=response.status_code,
            ) from exc
    
    
    def boostableBosses(self) -> BoostableBossesResponse: 
        """Return a ``BoostableBossesResponse`` with boostable bosses and the boosted boss."""
        return self._request(BoostableBossesResponse, 'boostableBosses')
            
    def character(self, name) -> CharacterResponse:
        """Return a ``CharacterResponse`` for the character named ``name``."""
        return self._request(CharacterResponse, 'character', name=name)
    
    def creature(self, race) -> CreatureResponse:
        """Return a ``CreatureResponse`` for the creature race identifier ``race``."""
        return self._request(CreatureResponse, 'creature', race=race)
    
    def creatures(self) -> CreaturesResponse:
        """Return a ``CreaturesResponse`` with the creature list and boosted creature."""
        return self._request(CreaturesResponse, 'creatures')
    
    def fansites(self) -> FansitesResponse:
        """Return a ``FansitesResponse`` containing the fansite list."""
        return self._request(FansitesResponse, 'fansites')
    
    def guild(self, name) -> GuildResponse:
        """Return a ``GuildResponse`` for the guild named ``name``."""
        return self._request(GuildResponse, 'guild', name=name)
    
    def guilds(self, world: World) -> GuildsResponse:
        """Return a ``GuildsResponse`` listing guilds on the named ``world``."""
        return self._request(GuildsResponse, 'guilds', world=world)
    
    def highscores(
        self, 
        world: World,
        category: HighscoreCategory = 'experience',
        vocation: Vocation = 'all', 
        page=1,
    ) -> HighscoresResponse:
        """
        Return a ``HighscoresResponse`` for a world and ranking filters.
        
        **Important:**
        TibiaData accepts a vocation parameter, but currently restricts its
        hosted API to ``'all'``. Other vocation values are subject to this
        restriction.

        Args:
            world: Name of the world.
            category: Ranking category; defaults to ``'experience'``.
            vocation: Vocation filter; defaults to ``'all'``.
            page: Ranking page number; defaults to 1.
        """
        return self._request(
            HighscoresResponse,
            'highscores',
            world=world,
            category=category,
            vocation=vocation,
            page=page,
        )
    
    
    def house(self, world: World, house_id) -> HouseResponse:
        """Return a ``HouseResponse`` for ``house_id`` on the named ``world``."""
        return self._request(HouseResponse, 'house', world=world, house_id=house_id)
    
    
    def houses(self, world: World, town: Town) -> HousesResponse:
        """Return a ``HousesResponse`` for the named ``town`` and ``world``."""
        return self._request(HousesResponse, 'houses', world=world, town=town)
    
    
    def killStatistics(self, world: World) -> KillstatisticsResponse:
        """Return a ``KillstatisticsResponse`` for the named ``world``."""
        return self._request(KillstatisticsResponse, 'killStatistics', world=world)
    
    def newsArchive(self, days=90) -> NewsListResponse:
        """Return a ``NewsListResponse`` for the last ``days`` days, defaulting to 90."""
        return self._request(NewsListResponse, 'newsArchive', days=days)
    
    def news(self, news_id) -> NewsResponse:
        """Return a ``NewsResponse`` for the news article identified by ``news_id``."""
        return self._request(NewsResponse, 'news', news_id=news_id)
    
    def newsLatest(self) -> NewsListResponse:
        """Return a ``NewsListResponse`` containing the latest news articles."""
        return self._request(NewsListResponse, 'newsLatest')
    
    def newsNewsticker(self) -> NewsListResponse:
        """Return a ``NewsListResponse`` containing the latest news ticker entries."""
        return self._request(NewsListResponse, 'newsNewsticker')
    
    def spell(self, spell_id: str) -> SpellResponse:
        """
        Return a spell by its ID or by its exact formula.

        Known IDs take precedence over formulas. Formula matching ignores
        leading and trailing whitespace and letter case. Unknown values are
        sent to the API unchanged as spell IDs.
        """
        if spell_id not in SPELL_FORMULAS.values():
            spell_id = SPELL_FORMULAS.get(spell_id.strip().casefold(), spell_id)
        return self._request(SpellResponse, 'spell', spell_id=spell_id)

    def spells(self) -> SpellsResponse:
        """Return a ``SpellsResponse`` containing the spell list."""
        return self._request(SpellsResponse, 'spells')
    
    def world(self, name: World) -> WorldResponse:
        """Return a ``WorldResponse`` for the world named ``name``."""
        return self._request(WorldResponse, 'world', name=name)
    
    def worlds(self) -> WorldsResponse:
        """Return a ``WorldsResponse`` containing the world lists and statistics."""
        return self._request(WorldsResponse, 'worlds')

import io
import json
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import Mock, patch

import requests
from requests.adapters import BaseAdapter
from requests_cache import CachedSession
from urllib3.response import HTTPResponse

from tibia_data_api import (
    Client,
    TibiaDataApiException,
    TibiaDataRequestError,
    TibiaDataResponseError,
    TibiaDataTimeoutError,
    models,
)


FIXTURES = Path(__file__).parent / 'fixtures'


def read_fixture(name):
    return json.loads((FIXTURES / f'{name}.json').read_text(encoding='utf-8'))


def nested_value(value, path):
    for part in path:
        value = value[part] if isinstance(part, int) else getattr(value, part)
    return value


class ClientResponseTests(unittest.TestCase):
    def setUp(self):
        session_patcher = patch('tibia_data_api.client.CachedSession', autospec=True)
        self.session_class = session_patcher.start()
        self.addCleanup(session_patcher.stop)
        self.client = Client()
        self.session = self.session_class.return_value

    def respond_with(self, name):
        response = Mock()
        response.status_code = 200
        response.text = (FIXTURES / f'{name}.json').read_text(encoding='utf-8')
        response.json.return_value = read_fixture(name)
        self.session.get.return_value = response

    def test_endpoints_parse_saved_responses(self):
        """
        Catch broken routes or response parsing across the client.

        Check each endpoint's URL, response model, selected field and status
        against a saved API response.
        """

        cases = [
            ('boostableBosses', (), 'boostablebosses', 'boostablebosses/', models.BoostableBossesResponse, ('boostable_bosses', 'boosted', 'name'), 'Plagirath'),
            ('character', ('Pishzinho',), 'character', 'character/Pishzinho', models.CharacterResponse, ('character', 'character', 'name'), 'Pishzinho'),
            ('creature', ('defiler',), 'creature', 'creature/defiler', models.CreatureResponse, ('creature', 'race'), 'defiler'),
            ('creatures', (), 'creatures', 'creatures', models.CreaturesResponse, ('creatures', 'creature_list', 0, 'race'), 'acidblob'),
            ('fansites', (), 'fansites', 'fansites', models.FansitesResponse, ('fansites', 'promoted', 0, 'name'), 'GuildStats.eu'),
            ('guild', ('Rebels',), 'guild', 'guild/Rebels', models.GuildResponse, ('guild', 'name'), 'Rebels'),
            ('guilds', ('Nevia',), 'guilds', 'guilds/Nevia', models.GuildsResponse, ('guilds', 'active', 0, 'name'), 'Ashram'),
            ('highscores', ('Nevia',), 'highscores', 'highscores/Nevia/experience/all/1', models.HighscoresResponse, ('highscores', 'highscore_list', 0, 'rank'), 1),
            ('house', ('Nevia', 10301), 'house', 'house/Nevia/10301', models.HouseResponse, ('house', 'houseid'), 10301),
            ('houses', ('Nevia', 'Thais'), 'houses', 'houses/Nevia/Thais', models.HousesResponse, ('houses', 'house_list', 0, 'house_id'), 10301),
            ('killStatistics', ('Nevia',), 'killStatistics', 'killstatistics/Nevia', models.KillstatisticsResponse, ('killstatistics', 'world'), 'Nevia'),
            ('newsArchive', (), 'newsArchive', 'news/archive/90', models.NewsListResponse, ('news', 0, 'id'), 9072),
            ('news', (9059,), 'news', 'news/id/9059', models.NewsResponse, ('news', 'id'), 9059),
            ('newsLatest', (), 'newsLatest', 'news/latest', models.NewsListResponse, ('news', 0, 'id'), 9059),
            ('newsNewsticker', (), 'newsNewsticker', 'news/newsticker', models.NewsListResponse, ('news', 0, 'id'), 9072),
            ('spell', ('woundcleansing',), 'spell', 'spell/woundcleansing', models.SpellResponse, ('spell', 'spell_information', 'formula'), 'exura ico'),
            ('spells', (), 'spells', 'spells', models.SpellsResponse, ('spells', 'spell_list', 0, 'spell_id'), 'animatedeadrune'),
            ('world', ('Nevia',), 'world', 'world/Nevia', models.WorldResponse, ('world', 'name'), 'Nevia'),
            ('worlds', (), 'worlds', 'worlds', models.WorldsResponse, ('worlds', 'regular_worlds', 0, 'name'), 'Antica'),
        ]
        for method, args, fixture, route, response_type, path, expected in cases:
            with self.subTest(method=method):
                self.respond_with(fixture)
                self.session.get.reset_mock()
                result = getattr(self.client, method)(*args)
                self.assertIsInstance(result, response_type)
                self.assertEqual(nested_value(result, path), expected)
                self.assertEqual(result.information.status.http_code, 200)
                self.session.get.assert_called_once_with(f'{self.client.base_url}/{route}', timeout=(3.05, 20))

    def test_spell_accepts_ids_formulas_and_unknown_values(self):
        """
        Keep both ways of looking up a spell working as the client changes.

        Check the requested ID for known IDs, normalized formulas and unknown
        values, and verify that each call returns a spell response model.
        """
        
        self.respond_with('spell')
        cases = [
            ('woundcleansing', 'woundcleansing'),
            ('exura ico', 'woundcleansing'),
            ('  EXURA ICO  ', 'woundcleansing'),
            ('unknown-spell', 'unknown-spell'),
        ]
        for value, expected in cases:
            with self.subTest(value=value):
                self.session.get.reset_mock()
                result = self.client.spell(value)
                self.assertIsInstance(result, models.SpellResponse)
                self.session.get.assert_called_once_with(
                    f'{self.client.base_url}/spell/{expected}', timeout=(3.05, 20)
                )

    def test_nested_response_fields_are_preserved(self):
        """
        Prevent useful nested API data from being lost during parsing.

        Check selected character, house, world and guild fields in saved
        responses, including nested objects and list items.
        """
        
        self.respond_with('character')
        character = self.client.character('Pishzinho').character.character
        self.assertEqual(character.guild.name, 'Mi To Rybka')
        self.assertEqual(character.houses[0].houseid, 52010)
        self.assertEqual(character.level, 549)

        self.respond_with('house')
        house = self.client.house('Nevia', 10301).house
        self.assertTrue(house.status.is_rented)
        self.assertEqual(house.status.rental.owner, 'Zadoramux Yampibian')

        self.respond_with('world')
        world = self.client.world('Nevia').world
        self.assertEqual(world.online_players[0].name, 'Aanomander Rake')
        self.assertEqual(world.online_players[0].level, 483)

        self.respond_with('guild')
        guild = self.client.guild('Rebels').guild
        self.assertEqual(guild.members[0].name, 'Chivolli')
        self.assertEqual(guild.members[0].rank, 'Leader')

    def test_api_error_response_retains_status_information(self):
        """
        Keep API error details accessible when requested data does not exist.

        Check that a simulated 404 raises an exception containing the HTTP
        status, API error code and message.
        """
        
        response = self.session.get.return_value
        response.status_code = 404
        response.text = '{"information": {"status": {"http_code": 404}}}'
        response.json.return_value = {
            'information': {
                'status': {
                    'http_code': 404,
                    'error': 11002,
                    'message': 'the provided world does not exist',
                }
            }
        }
        with self.assertRaises(TibiaDataResponseError) as raised:
            self.client.world('Nonexistentworldxyz')
        self.assertIsInstance(raised.exception, TibiaDataApiException)
        self.assertEqual(raised.exception.status_code, 404)
        self.assertEqual(raised.exception.error_code, 11002)
        self.assertEqual(str(raised.exception), 'the provided world does not exist')

    def test_spell_id_takes_precedence_over_a_matching_formula(self):
        """
        Avoid changing an ID into a different spell when names overlap.

        Check that a known spell ID wins over a matching formula-map key.
        """
        
        self.respond_with('spell')
        with patch.dict('tibia_data_api.client.SPELL_FORMULAS', {'woundcleansing': 'animatedeadrune'}):
            self.client.spell('woundcleansing')
        self.session.get.assert_called_once_with(
            f'{self.client.base_url}/spell/woundcleansing', timeout=(3.05, 20)
        )

    def test_api_version_sets_request_url_and_cache_configuration(self):
        """
        Prevent requests and cache settings from targeting different API versions.

        Check the base URL, cache name and worlds cache rule after setting
        the API version to v6.
        """
        
        with patch('tibia_data_api.api_config.API_VERSION', 'v6'):
            client = Client()
        options = self.session_class.call_args.kwargs
        self.assertEqual(client.base_url, 'https://api.tibiadata.com/v6')
        self.assertEqual(options['cache_name'], 'tibia_data_api/tibia_api_cache_v6')
        self.assertTrue(options['use_cache_dir'])
        self.assertEqual(options['stale_if_error'], 300)
        self.assertIn('https://api.tibiadata.com/v6/worlds', options['urls_expire_after'])

    def test_highscores_and_news_archive_forward_non_default_arguments(self):
        """
        Catch route errors that default argument values would hide.

        Check that custom highscore filters, page and archive days appear in
        the requested URLs.
        """
        
        self.respond_with('highscores')
        self.client.highscores('Antica', 'fishing', 'all', 3)
        self.session.get.assert_called_once_with(
            f'{self.client.base_url}/highscores/Antica/fishing/all/3', timeout=(3.05, 20)
        )
        self.session.get.reset_mock()
        self.respond_with('newsArchive')
        self.client.newsArchive(7)
        self.session.get.assert_called_once_with(f'{self.client.base_url}/news/archive/7', timeout=(3.05, 20))

    def test_html_error_response_raises_response_error(self):
        """
        Report an upstream HTML error without mistaking it for a JSON response.

        Check that invalid JSON raises a response error with the HTTP status.
        """
        
        response = self.session.get.return_value
        response.status_code = 503
        response.text = '<HTML>Service unavailable</HTML>'
        response.json.side_effect = ValueError('invalid JSON')
        with self.assertRaises(TibiaDataResponseError) as raised:
            self.client.worlds()
        self.assertEqual(raised.exception.status_code, 503)
        self.assertIsInstance(raised.exception.__cause__, ValueError)

    def test_connection_error_is_propagated(self):
        """
        Make sure callers can detect a failed connection.

        Check that a requests ConnectionError is wrapped in the client error
        and remains available as the underlying cause.
        """
        
        self.session.get.side_effect = requests.ConnectionError('connection failed')
        with self.assertRaises(TibiaDataRequestError) as raised:
            self.client.worlds()
        self.assertIsInstance(raised.exception, TibiaDataApiException)
        self.assertIsInstance(raised.exception.__cause__, requests.ConnectionError)

    def test_invalid_json_and_invalid_model_are_propagated(self):
        """
        Make malformed responses visible to the caller.

        Check that JSON parsing errors and invalid model data raise a
        TibiaDataResponseError instead of returning a response model.
        """
        
        response = self.session.get.return_value
        response.status_code = 200
        response.text = '{}'
        response.json.side_effect = ValueError('invalid JSON')
        with self.assertRaises(TibiaDataResponseError) as raised:
            self.client.worlds()
        self.assertIsInstance(raised.exception.__cause__, ValueError)

        response.json.side_effect = None
        response.json.return_value = {'worlds': {'regular_worlds': 'not a list'}}
        with self.assertRaises(TibiaDataResponseError) as raised:
            self.client.worlds()
        self.assertEqual(raised.exception.status_code, 200)

    def test_json_text_containing_html_is_not_rejected(self):
        """
        Keep valid JSON data even when a field contains HTML-like text.

        Check that a character comment containing ``<html`` is parsed normally.
        """
        response = self.session.get.return_value
        response.status_code = 200
        response.json.return_value = {'character': {'character': {'comment': '<html example'}}}
        response.text = json.dumps(response.json.return_value)
        result = self.client.character('Example')
        self.assertEqual(result.character.character.comment, '<html example')

    def test_timeout_is_configurable_and_reported(self):
        """Allow callers to control request timing and detect a timeout.

        Check that a custom timeout is forwarded and the underlying timeout
        is preserved as the cause of a TibiaDataTimeoutError.
        """
        client = Client(timeout=(5, 30), stale_if_error=False)
        self.session.get.side_effect = requests.Timeout('timed out')
        with self.assertRaises(TibiaDataTimeoutError) as raised:
            client.worlds()
        self.assertIsInstance(raised.exception, TibiaDataRequestError)
        self.assertIsInstance(raised.exception.__cause__, requests.Timeout)
        self.assertFalse(self.session_class.call_args.kwargs['stale_if_error'])
        self.session.get.assert_called_once_with(f'{client.base_url}/worlds', timeout=(5, 30))


class ClientCacheTests(unittest.TestCase):
    def test_repeated_request_uses_cached_response(self):
        """
        Ensure repeated requests can reuse cached data.

        Check that two world-list calls return parsed data while the in-memory
        cached session sends only one request through the fixture adapter.
        """
        
        class FixtureAdapter(BaseAdapter):
            def __init__(self):
                self.calls = 0

            def send(self, request, **kwargs):
                self.calls += 1
                body = (FIXTURES / 'worlds.json').read_bytes()
                response = requests.Response()
                response.status_code = 200
                response.url = request.url
                response.request = request
                response.headers['Content-Type'] = 'application/json'
                response.raw = HTTPResponse(
                    body=io.BytesIO(body),
                    headers=dict(response.headers),
                    status=200,
                    preload_content=False,
                )
                return response

            def close(self):
                pass

        def memory_session(**kwargs):
            return CachedSession(backend='memory', **kwargs)

        with patch('tibia_data_api.client.CachedSession', side_effect=memory_session):
            client = Client()
        self.addCleanup(client.session.close)
        adapter = FixtureAdapter()
        client.session.mount('https://', adapter)

        first = client.worlds()
        second = client.worlds()

        self.assertEqual(first.worlds.regular_worlds[0].name, 'Antica')
        self.assertEqual(second.worlds.regular_worlds[0].name, 'Antica')
        self.assertEqual(adapter.calls, 1)

    def test_stale_cache_fallback_can_be_disabled(self):
        """
        Keep stale responses available only when the caller allows them.

        Check actual cache behavior after HTTP errors and timeouts, with stale
        fallback enabled and disabled, and after the five-minute limit.
        """
        class FixtureAdapter(BaseAdapter):
            def __init__(self):
                self.calls = 0
                self.failure = None

            def send(self, request, **kwargs):
                self.calls += 1
                if self.failure == 'timeout':
                    raise requests.Timeout('timed out')
                status = 404 if self.failure == 'http' else 200
                if status == 404:
                    body = json.dumps({'information': {'status': {'error': 11002, 'message': 'not found'}}}).encode()
                else:
                    body = (FIXTURES / 'worlds.json').read_bytes()
                response = requests.Response()
                response.status_code = status
                response.url = request.url
                response.request = request
                response.headers['Content-Type'] = 'application/json'
                response.raw = HTTPResponse(
                    body=io.BytesIO(body), headers=dict(response.headers),
                    status=status, preload_content=False,
                )
                return response

            def close(self):
                pass

        cases = [
            (True, 'http', 1, None),
            (True, 'timeout', 1, None),
            (False, 'http', 1, TibiaDataResponseError),
            (False, 'timeout', 1, TibiaDataTimeoutError),
            (True, 'http', 301, TibiaDataResponseError),
            (True, 'timeout', 301, TibiaDataTimeoutError),
        ]
        for enabled, failure, expired_seconds, expected_error in cases:
            with self.subTest(enabled=enabled, failure=failure, expired_seconds=expired_seconds):
                with patch('tibia_data_api.client.CachedSession', side_effect=lambda **kwargs: CachedSession(backend='memory', **kwargs)):
                    client = Client(stale_if_error=enabled)
                self.addCleanup(client.session.close)
                adapter = FixtureAdapter()
                client.session.mount('https://', adapter)
                client.worlds()
                key = next(iter(client.session.cache.responses))
                cached = client.session.cache.responses[key]
                cached.expires = datetime.now(timezone.utc) - timedelta(seconds=expired_seconds)
                client.session.cache.responses[key] = cached
                adapter.failure = failure

                if expected_error is None:
                    with self.assertLogs('requests_cache', level='WARNING'):
                        result = client.worlds()
                    self.assertEqual(result.worlds.regular_worlds[0].name, 'Antica')
                else:
                    with self.assertRaises(expected_error):
                        client.worlds()
                self.assertEqual(adapter.calls, 2)


if __name__ == '__main__':
    unittest.main()

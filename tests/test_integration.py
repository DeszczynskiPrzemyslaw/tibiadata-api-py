import unittest
from unittest.mock import patch

from requests_cache import CachedSession

from tibia_data_api import Client


class TibiaDataIntegrationTests(unittest.TestCase):
    def setUp(self):
        def memory_session(**kwargs):
            return CachedSession(backend='memory', **kwargs)

        with patch('tibia_data_api.client.CachedSession', side_effect=memory_session):
            self.client = Client()
        self.addCleanup(self.client.session.close)

    def test_worlds_returns_live_worlds(self):
        """
        Detect problems when parsing a real TibiaData world-list response.

        Check its status, regular-world list and the presence of Antica.
        """
        
        response = self.client.worlds()
        self.assertIsNotNone(response)
        self.assertEqual(response.information.status.http_code, 200)
        self.assertTrue(response.worlds.regular_worlds)
        self.assertIn('Antica', [world.name for world in response.worlds.regular_worlds])

    def test_spell_id_and_formula_return_the_same_spell(self):
        """
        Verify both spell lookup forms work with the live API.

        Check successful responses, matching spell IDs and the returned formula.
        """
        
        by_id = self.client.spell('woundcleansing')
        by_formula = self.client.spell('exura ico')
        self.assertEqual(by_id.information.status.http_code, 200)
        self.assertEqual(by_formula.information.status.http_code, 200)
        self.assertEqual(by_id.spell.spell_id, 'woundcleansing')
        self.assertEqual(by_formula.spell.spell_id, by_id.spell.spell_id)
        self.assertEqual(by_formula.spell.spell_information.formula, 'exura ico')


if __name__ == '__main__':
    unittest.main()

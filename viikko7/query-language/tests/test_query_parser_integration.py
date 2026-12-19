import sys
import unittest
from pathlib import Path


SRC_PATH = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_PATH))

from player_reader import PlayerReader
from query_parser import parse
from statistics import Statistics


PLAYERS_URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"


class TestQueryParserIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.statistics = Statistics(PlayerReader(PLAYERS_URL))

    def assert_matching_names(self, query, expected_names):
        players = self.statistics.matches(parse(query))
        actual_names = {player.name for player in players}

        self.assertEqual(len(players), len(expected_names))
        self.assertSetEqual(actual_names, set(expected_names))

    def test_new_york_rangers_query(self):
        self.assert_matching_names(
            "team = NYR and goals >= 10 and goals < 20",
            {
                "Adam Fox",
                "Alexis Lafrenière",
                "Jonny Brodzinski",
            },
        )

    def test_philadelphia_or_edmonton_query(self):
        self.assert_matching_names(
            "team = PHI and assists >= 10 and goals < 10 or "
            "team = EDM and points >= 50",
            {
                "Nick Seeler",
                "Jamie Drysdale",
                "Egor Zamula",
                "Leon Draisaitl",
                "Rasmus Ristolainen",
                "Evan Bouchard",
                "Travis Sanheim",
                "Connor McDavid",
                "Cam York",
            },
        )


if __name__ == "__main__":
    unittest.main()

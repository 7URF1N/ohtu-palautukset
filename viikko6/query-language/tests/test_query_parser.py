import sys
import unittest
from pathlib import Path


SRC_PATH = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_PATH))

from player import Player
from query_parser import parse, tokenize


class TestTokenize(unittest.TestCase):
    def test_tokenizes_greater_than_or_equal_as_one_operator(self):
        self.assertEqual(tokenize("goals >= 10"), ["goals", ">=", "10"])

    def test_ignores_extra_whitespace(self):
        self.assertEqual(
            tokenize("  team   = NYR  and\tgoals >= 10  "),
            ["team", "=", "NYR", "and", "goals", ">=", "10"],
        )

    def test_tokenizes_less_than_and_equals_operators(self):
        self.assertEqual(
            tokenize("goals < 20 or team = EDM"),
            ["goals", "<", "20", "or", "team", "=", "EDM"],
        )

    def test_rejects_empty_query(self):
        with self.assertRaisesRegex(ValueError, "tyhjä"):
            tokenize("  \t ")

    def test_rejects_invalid_character_with_position(self):
        with self.assertRaisesRegex(ValueError, "kohdassa 6"):
            tokenize("goals > 10")

    def test_rejects_non_string_input(self):
        with self.assertRaisesRegex(ValueError, "merkkijono"):
            tokenize(None)


class TestParseSingleCondition(unittest.TestCase):
    def test_parses_team_condition(self):
        matcher = parse("team = NYR")
        self.assertTrue(matcher.test(Player("Player", "NYR", 0, 0)))
        self.assertFalse(matcher.test(Player("Player", "EDM", 0, 0)))

    def test_parses_goals_at_least_condition_at_boundary(self):
        matcher = parse("goals >= 10")
        self.assertTrue(matcher.test(Player("Player", "NYR", 10, 0)))
        self.assertFalse(matcher.test(Player("Player", "NYR", 9, 0)))

    def test_parses_goals_fewer_than_condition_at_boundary(self):
        matcher = parse("goals < 20")
        self.assertTrue(matcher.test(Player("Player", "NYR", 19, 0)))
        self.assertFalse(matcher.test(Player("Player", "NYR", 20, 0)))

    def test_parses_assists_at_least_condition(self):
        matcher = parse("assists >= 10")
        self.assertTrue(matcher.test(Player("Player", "NYR", 0, 10)))
        self.assertFalse(matcher.test(Player("Player", "NYR", 0, 9)))

    def test_parses_points_fewer_than_condition_at_boundary(self):
        matcher = parse("points < 50")
        self.assertTrue(matcher.test(Player("Player", "NYR", 25, 24)))
        self.assertFalse(matcher.test(Player("Player", "NYR", 25, 25)))

    def test_rejects_unknown_field(self):
        with self.assertRaisesRegex(ValueError, "Tuntematon kenttä"):
            parse("penalty_minutes >= 10")

    def test_rejects_unsupported_operator(self):
        with self.assertRaisesRegex(ValueError, "operaattoreita"):
            parse("goals = 10")

    def test_rejects_invalid_team_operator(self):
        with self.assertRaisesRegex(ValueError, "team.*vain"):
            parse("team >= NYR")

    def test_rejects_invalid_numeric_value(self):
        with self.assertRaisesRegex(ValueError, "kokonaisluku"):
            parse("goals >= NYR")

    def test_rejects_incomplete_condition(self):
        with self.assertRaisesRegex(ValueError, "kenttä, operaattori ja arvo"):
            parse("goals >=")

    def test_parses_two_and_connected_conditions(self):
        matcher = parse("team = NYR and goals >= 10")
        self.assertTrue(matcher.test(Player("Player", "NYR", 10, 0)))
        self.assertFalse(matcher.test(Player("Player", "EDM", 10, 0)))
        self.assertFalse(matcher.test(Player("Player", "NYR", 9, 0)))

    def test_parses_three_and_connected_conditions(self):
        matcher = parse("team = NYR and goals >= 10 and goals < 20")
        self.assertTrue(matcher.test(Player("Player", "NYR", 15, 0)))

    def test_three_condition_and_rejects_wrong_team(self):
        matcher = parse("team = NYR and goals >= 10 and goals < 20")
        self.assertFalse(matcher.test(Player("Player", "EDM", 15, 0)))

    def test_three_condition_and_rejects_too_few_goals(self):
        matcher = parse("team = NYR and goals >= 10 and goals < 20")
        self.assertFalse(matcher.test(Player("Player", "NYR", 9, 0)))

    def test_three_condition_and_rejects_goals_at_upper_bound(self):
        matcher = parse("team = NYR and goals >= 10 and goals < 20")
        self.assertFalse(matcher.test(Player("Player", "NYR", 20, 0)))

    def test_rejects_and_without_preceding_condition(self):
        with self.assertRaisesRegex(ValueError, "Odotettiin ehtoa"):
            parse("and goals >= 10")

    def test_rejects_trailing_and(self):
        with self.assertRaisesRegex(ValueError, "and.*jälkeen odotettiin ehtoa"):
            parse("goals >= 10 and")

    def test_rejects_repeated_and(self):
        with self.assertRaisesRegex(ValueError, "and.*jälkeen odotettiin ehtoa"):
            parse("goals >= 10 and and goals < 20")

    def test_parses_two_or_groups(self):
        matcher = parse("team = NYR or team = EDM")
        self.assertTrue(matcher.test(Player("Player", "NYR", 0, 0)))
        self.assertTrue(matcher.test(Player("Player", "EDM", 0, 0)))
        self.assertFalse(matcher.test(Player("Player", "PHI", 0, 0)))

    def test_parses_three_or_groups(self):
        matcher = parse(
            "team = NYR or goals >= 10 or assists >= 20"
        )
        self.assertTrue(matcher.test(Player("Player", "NYR", 0, 0)))
        self.assertTrue(matcher.test(Player("Player", "PHI", 10, 0)))
        self.assertTrue(matcher.test(Player("Player", "PHI", 0, 20)))
        self.assertFalse(matcher.test(Player("Player", "PHI", 0, 0)))

    def test_and_binds_more_strongly_than_or(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 or "
            "team = EDM and points >= 50"
        )
        self.assertTrue(matcher.test(Player("Player", "PHI", 0, 10)))
        self.assertTrue(matcher.test(Player("Player", "EDM", 25, 25)))
        self.assertFalse(matcher.test(Player("Player", "EDM", 24, 25)))
        self.assertFalse(matcher.test(Player("Player", "PHI", 10, 10)))

    def test_rejects_or_without_preceding_condition(self):
        with self.assertRaisesRegex(ValueError, "or.*jälkeen odotettiin ehtoa"):
            parse("or team = NYR")

    def test_rejects_trailing_or(self):
        with self.assertRaisesRegex(ValueError, "or.*jälkeen odotettiin ehtoa"):
            parse("goals >= 10 or")

    def test_rejects_repeated_or(self):
        with self.assertRaisesRegex(ValueError, "toista loogista operaattoria"):
            parse("goals >= 10 or or goals < 20")

    def test_rejects_or_after_and(self):
        with self.assertRaisesRegex(ValueError, "and.*jälkeen odotettiin ehtoa"):
            parse("goals >= 10 and or team = NYR")

    def test_rejects_empty_query(self):
        with self.assertRaisesRegex(ValueError, "tyhjä"):
            parse("")


if __name__ == "__main__":
    unittest.main()

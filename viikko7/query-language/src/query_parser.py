import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r">=|<|=|[A-Za-z_][A-Za-z0-9_]*|\d+")


def tokenize(query_string):
    """Split a query into identifiers, comparison operators, and integer values."""
    if not isinstance(query_string, str):
        raise ValueError("Kyselyn täytyy olla merkkijono.")

    if not query_string.strip():
        raise ValueError("Kysely ei voi olla tyhjä.")

    tokens = []
    position = 0

    while position < len(query_string):
        while position < len(query_string) and query_string[position].isspace():
            position += 1

        if position == len(query_string):
            break

        match = _TOKEN_PATTERN.match(query_string, position)
        if match is None:
            character = query_string[position]
            raise ValueError(
                f"Virheellinen merkki kyselyssä kohdassa {position}: {character!r}."
            )

        tokens.append(match.group(0))
        position = match.end()

    return tokens


def _add_condition(builder, field, operator, value):
    if field == "team":
        if operator != "=":
            raise ValueError("Kenttä 'team' tukee vain '='-operaattoria.")
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", value):
            raise ValueError("Joukkueen arvon täytyy olla tunniste.")
        return builder.plays_in(value)

    if field not in {"goals", "assists", "points"}:
        raise ValueError(f"Tuntematon kenttä: {field!r}.")

    if operator not in {">=", "<"}:
        raise ValueError(
            f"Kenttä '{field}' tukee vain '>='- ja '<'-operaattoreita."
        )

    if not value.isdecimal():
        raise ValueError(f"Kentän '{field}' arvon täytyy olla kokonaisluku.")

    numeric_value = int(value)
    if operator == ">=":
        return builder.has_at_least(numeric_value, field)

    return builder.has_fewer_than(numeric_value, field)


def _parse_and_group(tokens, position):
    builder = QueryBuilder()

    while position < len(tokens):
        if tokens[position] in {"and", "or"} or len(tokens) - position < 3:
            raise ValueError(
                "Odotettiin ehtoa muodossa kenttä, operaattori ja arvo "
                "loogisen operaattorin jälkeen."
            )

        builder = _add_condition(
            builder,
            tokens[position],
            tokens[position + 1],
            tokens[position + 2],
        )
        position += 3

        if position == len(tokens):
            return builder, position

        if tokens[position] == "or":
            if position + 1 == len(tokens):
                raise ValueError("'or'-operaattorin jälkeen odotettiin ehtoa.")
            if tokens[position + 1] in {"and", "or"}:
                raise ValueError(
                    "'or'-operaattorin jälkeen odotettiin ehtoa, "
                    "ei toista loogista operaattoria."
                )
            return builder, position + 1

        if tokens[position] != "and":
            raise ValueError(
                "Ehtoryhmän välissä odotettiin 'and'- tai 'or'-operaattoria."
            )

        position += 1
        if position == len(tokens) or tokens[position] in {"and", "or"}:
            raise ValueError("'and'-operaattorin jälkeen odotettiin ehtoa.")


def parse(query_string):
    """Parse a query, giving AND higher precedence than OR."""
    tokens = tokenize(query_string)
    builders = []
    position = 0

    while position < len(tokens):
        if tokens[position] == "or":
            raise ValueError("'or'-operaattorin jälkeen odotettiin ehtoa.")

        builder, position = _parse_and_group(tokens, position)
        builders.append(builder)

    if len(builders) == 1:
        return builders[0].build()

    return QueryBuilder().one_of(*builders).build()

from pathlib import Path
from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))
mcp = MCPServer("NHL-tilastot")

LOG_FILE = Path(__file__).parent.parent / "mcp.log"

def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)

@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    log(f"top_scorers(how_many={how_many})")
    return [str(player) for player in stats.top_scorers(how_many)]

@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all NHL 2024-25 players from the given team.

    Args:
        team: Three-letter team code, for example EDM or BOS.
    """
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team.upper())]

@mcp.tool()
def query_players(query: str) -> list[str]:
    """Search NHL 2024-25 players using multiple filtering conditions.

    Use this tool when the user asks for goals, assists or points
    thresholds, or combines a team with statistical conditions.

    Supported fields: team, goals, assists, points.
    Operators: = for team, >= and < for numerical fields.
    Combine conditions using 'and' or 'or'.

    Examples:
        team = EDM and goals >= 20
        goals >= 20 and assists >= 20
        team = BOS and points >= 30
    """
    log(f"query_players(query={query!r})")
    matcher = parse(query)
    return [str(player) for player in stats.matches(matcher)]

if __name__ == "__main__":
    mcp.run()

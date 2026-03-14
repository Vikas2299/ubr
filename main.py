import argparse
from typing import Any, Dict, List

from ubr.ncaa_client import NcaaApiClient


def print_schedule_summary(games: List[Dict[str, Any]]) -> None:
    """
    Print a very lightweight summary of the schedule to quickly
    confirm the API call is working.
    """
    print(f"Fetched {len(games)} games.")
    preview = games[:10]
    for g in preview:
        date = g.get("start_date", "unknown_date")
        home = g.get("home", {}).get("name") or g.get("home_team_name") or "HOME"
        away = g.get("away", {}).get("name") or g.get("away_team_name") or "AWAY"
        game_id = g.get("game_id") or g.get("id") or "?"
        print(f"- {date}: {away} at {home} (game_id={game_id})")


def cmd_schedule(args: argparse.Namespace) -> None:
    client = NcaaApiClient()
    games = client.get_schedule(year=args.year, month=args.month)
    print_schedule_summary(games)

    if args.show_json:
        import json

        print("\n=== Raw JSON (first game) ===")
        if games:
            print(json.dumps(games[0], indent=2))
        else:
            print("No games returned.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="UBR NCAA CLI – simple API tool."
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # schedule command
    schedule_parser = subparsers.add_parser(
        "schedule",
        help="Fetch monthly NCAA D1 men's basketball schedule.",
    )
    schedule_parser.add_argument(
        "--year",
        type=int,
        required=True,
        help="Year for the schedule (e.g., 2024).",
    )
    schedule_parser.add_argument(
        "--month",
        type=int,
        required=True,
        help="Month for the schedule (1-12).",
    )
    schedule_parser.add_argument(
        "--show-json",
        action="store_true",
        help="Print raw JSON for the first game.",
    )
    schedule_parser.set_defaults(func=cmd_schedule)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()


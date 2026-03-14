from __future__ import annotations

from typing import Any, Dict, List, Optional

import os

import requests


class NcaaApiError(Exception):
    """Raised when the HenryGD NCAA API returns an error response."""


class NcaaApiClient:
    """
    Very small wrapper around the HenryGD NCAA API.

    Base URL: https://ncaa-api.henrygd.me

    Implemented endpoints (for now):
    - GET /schedule/basketball-men/d1/{YYYY}/{MM}
    - GET /standings/basketball-men/d1
    - GET /game/{gameId}
    - GET /game/{gameId}/boxscore
    - GET /game/{gameId}/team-stats
    - GET /schools-index

    All methods return parsed JSON (Python dicts/lists). You can
    later add data models, validation, and richer error handling.
    """

    def __init__(
        self,
        base_url: Optional[str] = None,
        timeout_seconds: float = 10.0,
    ) -> None:
        self.base_url = base_url or os.getenv(
            "NCAA_API_BASE_URL", "https://ncaa-api.henrygd.me"
        ).rstrip("/")
        self.timeout_seconds = timeout_seconds

    def _get(self, path: str, **params: Any) -> Any:
        url = f"{self.base_url}{path}"
        try:
            resp = requests.get(url, params=params or None, timeout=self.timeout_seconds)
        except requests.RequestException as exc:
            raise NcaaApiError(f"Request failed for {url}: {exc}") from exc

        if not resp.ok:
            raise NcaaApiError(
                f"API error {resp.status_code} for {url}: {resp.text[:500]}"
            )

        return resp.json()

    # --- Public methods you can expand and experiment with ---

    def get_schedule(self, year: int, month: int) -> List[Dict[str, Any]]:
        """
        Fetch monthly schedule for NCAA Division I men's basketball.
        Maps to:
          GET /schedule/basketball-men/d1/{YYYY}/{MM}
        """
        if not (1 <= month <= 12):
            raise ValueError("month must be in 1..12")

        path = f"/schedule/basketball-men/d1/{year}/{month:02d}"
        data = self._get(path)

        # The API may return a dict keyed by dates or a flat list.
        # For now, normalize to a flat list of games if needed.
        if isinstance(data, dict):
            games: List[Dict[str, Any]] = []
            for _date, games_on_date in data.items():
                if isinstance(games_on_date, list):
                    games.extend(games_on_date)
            return games

        if isinstance(data, list):
            return data

        # Fallback: unexpected shape
        return []

    def get_standings(self) -> Any:
        """
        Fetch NCAA D1 men's basketball standings.
        GET /standings/basketball-men/d1
        """
        return self._get("/standings/basketball-men/d1")

    def get_game(self, game_id: str) -> Dict[str, Any]:
        """
        Fetch basic game information.
        GET /game/{gameId}
        """
        return self._get(f"/game/{game_id}")

    def get_game_boxscore(self, game_id: str) -> Dict[str, Any]:
        """
        Fetch player boxscore statistics for a game.
        GET /game/{gameId}/boxscore
        """
        return self._get(f"/game/{game_id}/boxscore")

    def get_game_team_stats(self, game_id: str) -> Dict[str, Any]:
        """
        Fetch team-level statistics for a game.
        GET /game/{gameId}/team-stats
        """
        return self._get(f"/game/{game_id}/team-stats")

    def get_schools_index(self) -> Any:
        """
        Fetch the schools/team reference list.
        GET /schools-index
        """
        return self._get("/schools-index")


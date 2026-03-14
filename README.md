## UBR — Universal Basketball Ranking

**UBR** is a universal basketball ranking system that ingests game data, computes team and player metrics, and runs a custom rating formula to produce leaderboards and player profiles.

The primary data source is the free **HenryGD NCAA API** (`https://ncaa-api.henrygd.me`), covering **NCAA Division I men's basketball**. The pipeline:

1. **Pull schedules** from the API (monthly game schedule)
2. **Fetch game IDs** and game metadata
3. **Pull box scores** for each game (player and team stats)
4. **Store** teams, players, and stats in a database
5. **Compute team metrics** from game and season data
6. **Compute player production metrics**
7. **Run the UBR rating formula** to produce rankings
8. **Update leaderboards and player profiles**

### Data source (HenryGD NCAA API)

- `GET /schedule/basketball-men/d1/{YYYY}/{MM}` — Monthly game schedule
- `GET /standings/basketball-men/d1` — Team standings (wins/losses)
- `GET /game/{gameId}` — Game information
- `GET /game/{gameId}/boxscore` — Player box score statistics
- `GET /game/{gameId}/team-stats` — Team game statistics
- `GET /schools-index` — School/team reference list

### Quick start

1. **Create a virtual environment** (optional but recommended):

```bash
cd ubr
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

3. **Fetch a schedule** (example):

```bash
python main.py schedule --year 2024 --month 11
```

Use `--show-json` to inspect raw API responses.

### Project structure

- `ubr/ncaa_client.py` — Client for the HenryGD NCAA API
- `main.py` — CLI entrypoint (schedule fetch, and more as the pipeline grows)
- Database models, metrics, and UBR rating logic will live in the `ubr` package as the project is built out.

# luna0-opendata

Zero-dependency Python helper package and installable **stdio MCP server** (`luna0-mcp`) for querying LUNA0's **CC-BY-4.0** HTML5 game mechanics RTP/volatility CSV dataset (20 studios, 2,633 titles; 2,548+ verified baseline) and computing pure bivariate independent **Poisson expected-goals (xG)** scoreline probabilities.

Strictly for software engineering, game math research, and sports analytics. Zero real-money wagering or account requirements.

- Demo Lab: <https://c.luna0.com/en/provider/pg>
- Open Football xG Hub: <https://s.luna0.com/xg>
- Remote MCP Server: <https://c.luna0.com/mcp>
- Official MCP Registry: `com.luna0.c/simulators-and-sports`

## Install & Run stdio MCP Server

```bash
pip install ./pypi_pkg
luna0-mcp
```

Optional environment variables:
- `LUNA0_MCP_URL` (default `https://c.luna0.com/mcp`)
- `LUNA0_CATALOG_CSV` (optional path to `../data/games_rtp_volatility_full.csv` for offline `get_game_rtp_and_mechanics` fallback)

## Example

```python
from luna0_opendata import lookup_rtp, poisson_match_probs

# Load studio-reported RTP (returns None when unpublished)
row = lookup_rtp("5991", csv_path="../data/games_rtp_volatility_full.csv")
print(row["name_en"], row["rtp_pct"])

# Pure Poisson xG scoreline distribution (0..6 goals each side)
res = poisson_match_probs(home_xg=1.8, away_xg=1.2)
print(res["home_win"], res["draw"], res["away_win"])
```

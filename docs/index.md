# HTML5 Game Mechanics, RTP & Volatility Open Dataset

Open **CC-BY-4.0** dataset covering **20 studios and 2,540 browser-native HTML5 simulators** (100% free virtual credits, zero sign-up, zero real-money transactions).

- **Live Demo Lab (EN)**: <https://c.luna0.com/en/provider/pg>
- **Live Demo Lab (ZH)**: <https://c.luna0.com/provider/pg>
- **Remote MCP Server**: <https://c.luna0.com/mcp> (`com.luna0.c/simulators-and-sports`)
- **MCP Server Card**: <https://c.luna0.com/server.json>
- **Mechanics Wiki**: <https://wiki.luna0.com/>
- **Open Football xG Hub**: <https://s.luna0.com/xg>

## Dataset Files

| File | Description |
| :--- | :--- |
| `data/games_rtp_volatility_full.csv` | Complete 2,540-row CSV with 7-language titles, studio-reported RTP (`null` when unpublished), peak multiplier, and volatility |
| `data/studios_summary.csv` | Aggregated counts, verified RTP coverage, and peak multipliers across 20 studios |
| `data/featured_games_7lang.json` | Machine-readable JSON feed of featured titles and studio summaries |
| `data/top30_verified_paytables_5lang.json` | Verified flagship paytable dossiers across `pt`, `id`, `vi`, `es`, `en` |
| `skills/luna0-simulators-and-sports-mcp/SKILL.md` | Agent skill definition for connecting to the remote MCP server |
| `hf_dataset/` | Hugging Face CC-BY-4.0 dataset card and CSV distribution |
| `pypi_pkg/` | Lightweight Python helper package (`luna0-opendata`) for RTP lookups and Poisson xG math |

## Quick Python Usage

```python
from luna0_opendata import lookup_rtp, poisson_match_probs

# Pure mathematical expected-goals scoreline probability matrix (no wagering content)
probs = poisson_match_probs(home_xg=1.85, away_xg=1.10)
print(probs["home_win"], probs["draw"], probs["away_win"])
```

## Compliance & License

Released under **CC-BY-4.0**. Strictly for software engineering, game mechanics research, and free virtual-credit entertainment. Zero real-money wagering, deposit, or account requirements.

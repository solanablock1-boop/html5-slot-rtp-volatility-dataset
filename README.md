# HTML5 Game Mechanics, RTP & Volatility Open Dataset (20 Studios, 2,701 Titles; 2,548+ Verified Baseline)

Open, structured **RTP, maximum multiplier, volatility, and 7-language title dataset** covering **20 studios and 2,701 browser-native HTML5 simulators** (2,548+ verified baseline; 100% free virtual credits, zero sign-up, zero real-money transactions). Games without studio-published RTP are marked `null` / `Unpublished` (zero estimated or hash RTPs).

Maintained by **LUNA0 Demo Lab**. *No matter what happens tomorrow, be happy today.*

- LUNA0 Demo Lab (EN): https://c.luna0.com/en/provider/pg
- LUNA0 Demo Lab (ZH): https://c.luna0.com/provider/pg
- LUNA0 Mechanics Wiki: https://wiki.luna0.com/
- LUNA0 Remote MCP Server: https://c.luna0.com/mcp
- Interactive Explorer (GitHub Pages): https://solanablock1-boop.github.io/html5-slot-rtp-volatility-dataset/

## 1. Verified 5-Language Paytable Dossiers (`53` Titles x `5` Languages = `265` Canonical Pages)

- `data/top30_verified_paytables_5lang.json`: Batch 1 (**30 flagship titles x 5 languages = 150 canonical review pages**)
- `data/batch2_verified_paytables_5lang.json`: Batch 2 (**15 additional titles x 5 languages = 75 canonical review pages**)
- `data/batch3_verified_paytables_5lang.json`: Batch 3 (**8 additional titles x 5 languages = 40 canonical review pages**)
- Includes verified grid specs, studio-reported RTP (`null` when unpublished), max win caps, volatility, 7-language summaries, and localized 4-row feature tables (`rowsByLang`).

## MCP Server & Glama Online Inspector

Official MCP Registry ID: **`com.luna0.c/simulators-and-sports`** (`v1.0.0`)

- **Remote Streamable HTTP Endpoint**: `https://c.luna0.com/mcp`
- **Local Installable stdio Bridge**: `pip install ./pypi_pkg` and run `luna0-mcp` (zero-dependency Python 3 stdlib; optional `LUNA0_CATALOG_CSV` offline fallback for `get_game_rtp_and_mechanics`)
- **Glama MCP Listing**: [html5-slot-rtp-volatility-dataset on Glama](https://glama.ai/mcp/servers/solanablock1-boop/html5-slot-rtp-volatility-dataset)
  - Browse the server's 3 public read-only tools (`search_html5_simulators`, `get_game_rtp_and_mechanics`, `list_verified_upcoming_fixtures`) and check its quality score.
  - Test the server online using [MCP Inspector](https://glama.ai/mcp/inspector).

## 2. Studio Breakdown (20 Studios · 2,701 Titles)

| Studio | Titles | Verified RTP Count | Avg Studio RTP (%) | Peak Multiplier | Canonical Hub URL |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **KA** | 945 | 0 | Unpublished | N/A | https://c.luna0.com/en/provider/ka |
| **PP** | 598 | 74 | 96.43 | 1,000,000x | https://c.luna0.com/en/provider/pp |
| **HB** | 207 | 0 | Unpublished | N/A | https://c.luna0.com/en/provider/hb |
| **PG** | 154 | 81 | 96.7 | 100,000x | https://c.luna0.com/en/provider/pg |
| **BGaming** | 145 | 116 | 96.4 | 250,000x | https://c.luna0.com/en/provider/bgaming |
| **CG** | 143 | 0 | Unpublished | N/A | https://c.luna0.com/en/provider/cg |
| **MG** | 115 | 5 | 96.42 | 15,000x | https://c.luna0.com/en/provider/mg |
| **WG** | 85 | 0 | Unpublished | N/A | https://c.luna0.com/en/provider/wg |
| **CQ9** | 76 | 2 | 96.0 | 1,000x | https://c.luna0.com/en/provider/cq9 |
| **AP** | 57 | 0 | Unpublished | N/A | https://c.luna0.com/en/provider/ap |
| **瓦利** | 48 | 0 | Unpublished | N/A | https://c.luna0.com/en/provider/wl |
| **Turbo** | 34 | 34 | 95.97 | 1,000,000x | https://c.luna0.com/en/provider/turbo |
| **LG** | 32 | 0 | Unpublished | N/A | https://c.luna0.com/en/provider/lg |
| **Hacksaw** | 14 | 14 | 96.42 | 20,000x | https://c.luna0.com/en/provider/hacksaw |
| **Spribe** | 12 | 12 | 97.0 | 1,000,000x | https://c.luna0.com/en/provider/spribe |
| **PlaynGO** | 11 | 11 | 96.38 | 15,000x | https://c.luna0.com/en/provider/playngo |
| **Relax** | 8 | 8 | 96.22 | 150,000x | https://c.luna0.com/en/provider/relax |
| **SmartSoft** | 8 | 8 | 96.85 | 100,000x | https://c.luna0.com/en/provider/smartsoft |
| **LUNA0** | 6 | 6 | 98.92 | 10,000x | https://c.luna0.com/en/provider/luna0 |
| **Betsoft** | 3 | 3 | 95.86 | 2,520x | https://c.luna0.com/en/provider/betsoft |

## 3. Sample Flagship Titles (2026-12-24)

| ID | Studio | Title | RTP | Max Multiplier | Volatility | Canonical URL (EN) |
| :-: | :-: | :--- | :---: | :---: | :---: | :--- |
| `5870` | PG | Mahjong Ways 2 | 96.95% | 100,000x | Medium | https://c.luna0.com/en/game/5870-mahjong-ways-2 |
| `5910` | PG | Fortune Tiger | 96.71% | 2,500x | Medium | https://c.luna0.com/en/game/5910-fortune-tiger |
| `7401` | Relax | Money Train 3 | 96.1% | 100,000x | High | https://c.luna0.com/en/game/7401-money-train-3 |
| `5859` | PG | Captain's Bounty | 96.15% | 30,000x | Medium | https://c.luna0.com/en/game/5859-captain-s-bounty |
| `7202` | Hacksaw | Le Bandit | 96.34% | 10,000x | Medium | https://c.luna0.com/en/game/7202-le-bandit |
| `5880` | PG | Wild Fireworks | 96.75% | 20,000x | Medium | https://c.luna0.com/en/game/5880-wild-fireworks |
| `3132` | PP | Gates of Gatot Kaca 1000 | 96.5% | 15,000x | High | https://c.luna0.com/en/game/3132-gates-of-gatot-kaca-1000 |
| `7206` | Hacksaw | Dork Unit | 96.24% | 10,000x | Medium | https://c.luna0.com/en/game/7206-dork-unit |
| `3375` | PP | Starlight Princess | 96.5% | 5,000x | High | https://c.luna0.com/en/game/3375-starlight-princess |
| `3267` | PP | Gates of Gatot Kaca | 96.5% | 5,000x | High | https://c.luna0.com/en/game/3267-gates-of-gatot-kaca |
| `7205` | Hacksaw | RIP City | 96.22% | 12,500x | Medium | https://c.luna0.com/en/game/7205-rip-city |
| `7203` | Hacksaw | Chaos Crew | 96.3% | 10,000x | High | https://c.luna0.com/en/game/7203-chaos-crew |

## 4. Regional LUNA0 Demo Lab Entry URLs

- English: https://c.luna0.com/en/provider/pg
- Português (BR): https://c.luna0.com/pt/provider/pg
- Bahasa Indonesia: https://c.luna0.com/id/provider/pg
- Tiếng Việt: https://c.luna0.com/vi/provider/pg
- Español: https://c.luna0.com/es/provider/pp
- 简体中文: https://c.luna0.com/provider/pg
- 繁體中文: https://c.luna0.com/zh-tw/provider/pg

## 5. Files in This Repository

- `data/top30_verified_paytables_5lang.json`: Verified Batch 1 Top-30 flagship paytables (`pt`, `id`, `vi`, `es`, `en`, 150 canonical URLs).
- `data/batch2_verified_paytables_5lang.json`: Verified Batch 2 paytables (15 titles x 5 languages, 75 canonical URLs).
- `data/batch3_verified_paytables_5lang.json`: Verified Batch 3 paytables (8 titles x 5 languages, 40 canonical URLs).
- `data/games_rtp_volatility_full.csv`: Complete 2,701-row CSV with 7-language names, studio-reported RTP, max multiplier, volatility, and canonical URLs.
- `data/studios_summary.csv`: Aggregated metrics per studio (20 studios).
- `data/featured_games_7lang.json`: Machine-readable JSON feed for researchers and developers.
- `hf_dataset/`: Hugging Face Dataset packaging (`README.md` + `games_rtp_volatility_full.csv`).
- `skills/luna0-simulators-and-sports-mcp/SKILL.md`: Agent Skill specification for querying `https://c.luna0.com/mcp`.
- `pypi_pkg/`: Installable zero-dependency Python helper package and `luna0-mcp` stdio MCP server (`pip install ./pypi_pkg`).
- `docs/index.html`: Static GitHub Pages explorer with `schema.org/Dataset` JSON-LD metadata.

## 6. License & Compliance Statement

Released under **CC-BY-4.0**. Strictly for **software engineering, HTML5 game mechanics research, and free virtual-credit entertainment**. Contains zero real-money wagering, deposit, or gambling links.

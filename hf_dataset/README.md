---
license: cc-by-4.0
task_categories:
  - tabular-classification
  - tabular-regression
language:
  - en
  - zh
  - pt
  - es
  - id
  - vi
pretty_name: HTML5 Game Mechanics, RTP & Volatility Open Dataset (20 Studios, 2,560 Titles)
tags:
  - html5-games
  - game-mechanics
  - rtp
  - volatility
  - multilingual
  - open-data
size_categories:
  - 1K<n<10K
configs:
  - config_name: default
    data_files:
      - split: train
        path: games_rtp_volatility_full.csv
---

# HTML5 Game Mechanics, RTP & Volatility Open Dataset

Open, structured **7-language metadata dataset** covering **20 studios and 2,560 browser-native HTML5 simulators** (2,548+ verified baseline; 100% free virtual credits, zero sign-up, zero real-money transactions).

- **Canonical Demo Lab**: <https://c.luna0.com/en/provider/pg>
- **Remote MCP Server**: <https://c.luna0.com/mcp>
- **GitHub Source**: <https://github.com/solanablock1-boop/html5-slot-rtp-volatility-dataset>
- **License**: CC-BY-4.0

## Schema (`games_rtp_volatility_full.csv`)

- `game_id`: Unique numeric catalog ID
- `provider` / `provider_slug`: Studio label and URL slug (20 studios)
- `slug`: Canonical slug (`<id>-<title>`)
- `name_en`, `name_zh_cn`, `name_zh_tw`, `name_pt`, `name_es`, `name_id`, `name_vi`: Localized titles
- `rtp_pct`: Studio-published theoretical RTP percentage (`null` / empty when unpublished; zero estimated values)
- `max_win_x`: Studio-published peak multiplier (`null` / empty when unpublished)
- `volatility`: `Low`, `Medium`, `High`, `Extreme`, or `Standard`
- `demo_url_en`, `demo_url_zh`, `short_url`: Canonical free-demo URLs

## Compliance

Strictly for software engineering, probability research, and free virtual-credit HTML5 simulator benchmarking. Contains zero real-money wagering, deposit, or gambling links.

---
name: luna0-simulators-and-sports-mcp
description: Query LUNA0's free virtual-credit HTML5 game mechanics dataset (2,566 titles, 20 studios, 136 verified dossiers) and official ESPN upcoming sports fixtures (NBA, Premier League, NFL, Primeira Liga, EFL Championship, Scottish Premiership) via the remote Streamable HTTP MCP server at https://c.luna0.com/mcp.
---

# LUNA0 Simulators & Sports Analytics MCP

Read-only remote Model Context Protocol (MCP) server for **software engineering, game mechanics math research, and pure sports statistics metadata**. Strictly free virtual-credit demos and official schedule facts — zero real-money wagering or account requirements.

## Connection

- **Transport**: Streamable HTTP
- **Endpoint**: `https://c.luna0.com/mcp`
- **Server Card**: `https://c.luna0.com/server.json`
- **Registry Name**: `com.luna0.c/simulators-and-sports`
- **Auth**: None required (public read-only server)

### Example MCP Client Configuration

```json
{
  "mcpServers": {
    "luna0-simulators-and-sports": {
      "url": "https://c.luna0.com/mcp"
    }
  }
}
```

## Available Tools

- Search and inspect HTML5 game mechanics metadata (studio-reported RTP, peak multiplier, volatility, grid layout, 7-language canonical demo URLs across 2,566+ titles, 20 studios, and 136 verified dossiers; `null` when unpublished).
- `list_verified_upcoming_fixtures`: Retrieve verified official ESPN upcoming fixtures across `nba`, `premier-league`, `nfl`, `primeira-liga`, `championship`, and `scottish-premiership`, `pro-league` (28 upcoming fixtures, 56 canonical bilingual URLs).

## Reference Open Data & Analytics Hubs

- Open Football xG & Poisson Hub (7 languages, 20/20 verified ESPN EPL standings): `https://s.luna0.com/xg`
- NFL Christmas Day Fixtures Hub: `https://s.luna0.com/league/nfl`
- Premier League Fixtures Hub: `https://s.luna0.com/league/premier-league`
- Primeira Liga Fixtures Hub: `https://s.luna0.com/league/primeira-liga`
- EFL Championship Fixtures Hub: `https://s.luna0.com/league/championship`
- Scottish Premiership Fixtures Hub: `https://s.luna0.com/league/scottish-premiership`, `pro-league`
- GitHub Open Dataset: `https://github.com/solanablock1-boop/html5-slot-rtp-volatility-dataset`
- Football xG Tactical Index: `https://github.com/solanablock1-boop/football-xg-tactical-predictions`

## Compliance Note

All data is published under **CC-BY-4.0** for game mechanics research, tactical sports analytics, and educational software engineering. No real-money transactions, sign-ups, or wagering links.

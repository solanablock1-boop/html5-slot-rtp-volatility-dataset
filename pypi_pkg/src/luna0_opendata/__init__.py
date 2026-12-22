"""Zero-dependency helpers for LUNA0 CC-BY-4.0 HTML5 RTP & Poisson xG open data."""

from __future__ import annotations

import csv
import math
import pathlib
from typing import Any, Dict, List, Optional

__all__ = ["load_catalog_csv", "lookup_rtp", "poisson_pmf", "poisson_match_probs"]
__version__ = "0.3.0"


def load_catalog_csv(csv_path: str | pathlib.Path) -> List[Dict[str, str]]:
    """Read `games_rtp_volatility_full.csv` into a list of row dictionaries."""
    with pathlib.Path(csv_path).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def lookup_rtp(
    game_id: str | int,
    csv_path: str | pathlib.Path,
) -> Optional[Dict[str, Any]]:
    """Return normalized game metadata and studio-reported RTP (None if unpublished)."""
    target = str(game_id).strip()
    for row in load_catalog_csv(csv_path):
        if row.get("game_id", "").strip() == target:
            raw_rtp = (row.get("rtp_pct") or "").strip()
            raw_max = (row.get("max_win_x") or "").strip()
            return {
                "game_id": target,
                "provider": row.get("provider", ""),
                "name_en": row.get("name_en", ""),
                "name_zh_cn": row.get("name_zh_cn", ""),
                "rtp_pct": float(raw_rtp) if raw_rtp else None,
                "max_win_x": int(float(raw_max)) if raw_max else None,
                "volatility": row.get("volatility", "Standard"),
                "demo_url_en": row.get("demo_url_en", ""),
            }
    return None


def poisson_pmf(k: int, lam: float) -> float:
    """Compute Poisson probability mass P(X = k | lambda)."""
    if k < 0:
        raise ValueError("k must be non-negative")
    if lam < 0:
        raise ValueError("lam must be non-negative")
    if lam == 0:
        return 1.0 if k == 0 else 0.0
    return math.exp(-lam) * (lam ** k) / math.factorial(k)


def poisson_match_probs(
    home_xg: float,
    away_xg: float,
    max_goals: int = 8,
) -> Dict[str, Any]:
    """Compute normalized home/draw/away probabilities from independent Poisson xG."""
    if home_xg < 0 or away_xg < 0:
        raise ValueError("xG inputs must be non-negative")
    home_win = 0.0
    draw = 0.0
    away_win = 0.0
    top_score = (0, 0)
    top_prob = -1.0
    for h in range(max_goals + 1):
        ph = poisson_pmf(h, home_xg)
        for a in range(max_goals + 1):
            p = ph * poisson_pmf(a, away_xg)
            if p > top_prob:
                top_prob = p
                top_score = (h, a)
            if h > a:
                home_win += p
            elif h == a:
                draw += p
            else:
                away_win += p
    total = home_win + draw + away_win
    if total > 0:
        home_win /= total
        draw /= total
        away_win /= total
    return {
        "home_xg": round(home_xg, 3),
        "away_xg": round(away_xg, 3),
        "home_win": round(home_win, 4),
        "draw": round(draw, 4),
        "away_win": round(away_win, 4),
        "most_likely_score": f"{top_score[0]}-{top_score[1]}",
        "most_likely_prob": round(top_prob / total if total > 0 else 0.0, 4),
    }

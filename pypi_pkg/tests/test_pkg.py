import pathlib
import sys
import unittest

PKG_SRC = pathlib.Path(__file__).resolve().parents[1] / "src"
CSV_PATH = pathlib.Path(__file__).resolve().parents[2] / "data" / "games_rtp_volatility_full.csv"
sys.path.insert(0, str(PKG_SRC))

from luna0_opendata import lookup_rtp, poisson_match_probs, poisson_pmf
from luna0_opendata.mcp_server import handle_request


class TestLuna0OpenData(unittest.TestCase):
    def test_lookup_rtp_existing(self):
        rec = lookup_rtp("5991", CSV_PATH)
        self.assertIsNotNone(rec)
        self.assertEqual(rec["provider"], "PG")
        self.assertEqual(rec["game_id"], "5991")

    def test_lookup_rtp_missing(self):
        self.assertIsNone(lookup_rtp("999999999", CSV_PATH))

    def test_poisson_pmf_zero(self):
        self.assertEqual(poisson_pmf(0, 0.0), 1.0)
        self.assertEqual(poisson_pmf(1, 0.0), 0.0)

    def test_poisson_match_probs_sum(self):
        res = poisson_match_probs(1.85, 1.15)
        total = res["home_win"] + res["draw"] + res["away_win"]
        self.assertAlmostEqual(total, 1.0, places=3)
        self.assertGreater(res["home_win"], res["away_win"])

    def test_poisson_symmetric(self):
        res = poisson_match_probs(1.3, 1.3)
        self.assertAlmostEqual(res["home_win"], res["away_win"], places=4)

    def test_mcp_initialize_and_tools_list(self):
        init = handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init["id"], 1)
        self.assertIn("serverInfo", init["result"])
        self.assertIsNone(handle_request({"jsonrpc": "2.0", "method": "notifications/initialized"}))
        tools_resp = handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        names = [t["name"] for t in tools_resp["result"]["tools"]]
        self.assertEqual(
            names,
            [
                "search_html5_simulators",
                "get_game_rtp_and_mechanics",
                "list_verified_upcoming_fixtures",
            ],
        )

    def test_mcp_invalid_game_id_and_local_fallback(self):
        bad = handle_request(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "get_game_rtp_and_mechanics", "arguments": {"game_id": "abc-invalid"}},
            }
        )
        self.assertTrue(bad["result"]["isError"])
        ok = handle_request(
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "get_game_rtp_and_mechanics", "arguments": {"game_id": "5991"}},
            },
            remote_url="http://127.0.0.1:1/unreachable",
            csv_path=str(CSV_PATH),
        )
        self.assertFalse(ok["result"]["isError"])
        self.assertIn("5991", ok["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()

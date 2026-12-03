import unittest

from workflow import covenant_graph


def fake_extract_limits(letter_text):
    return {
        "DSCR": 1.30,
        "Debt-to-Equity": 2.00,
        "Current Ratio": 1.20,
    }


def fake_extract_cure_clause(letter_text):
    return "Submit a cure plan within 30 days."


def fake_calculate_ratios(financial):
    return financial


class TestCovenantWorkflow(unittest.TestCase):

    def run_workflow(self, ratios):
        return covenant_graph.invoke(
            {
                "letter_text": "Mock sanction letter",
                "financial": ratios,
                "extract_limits_fn": fake_extract_limits,
                "extract_cure_clause_fn": fake_extract_cure_clause,
                "calculate_ratios_fn": fake_calculate_ratios,
            }
        )

    def test_all_covenants_compliant(self):
        result = self.run_workflow({
            "DSCR": 1.50,
            "Debt-to-Equity": 1.60,
            "Current Ratio": 1.20,
        })

        self.assertEqual(len(result["breaches"]), 0)
        self.assertTrue(
            all(row["Status"] == "Compliant" for row in result["scorecard"])
        )

    def test_dscr_breach_detected(self):
        result = self.run_workflow({
            "DSCR": 1.12,
            "Debt-to-Equity": 1.60,
            "Current Ratio": 1.20,
        })

        self.assertEqual(len(result["breaches"]), 1)
        self.assertEqual(result["breaches"][0]["Covenant"], "DSCR")
        self.assertEqual(result["breaches"][0]["Status"], "Breach")


if __name__ == "__main__":
    unittest.main()

# Quarterly Financial Covenant Monitoring Agent

An AI-assisted prototype that monitors quarterly financial covenants for corporate borrowers using sanction-letter requirements and financial statement data.

## Features

- Extracts covenant thresholds and cure-clause information from a sanction letter
- Calculates DSCR, Debt-to-Equity, and Current Ratio
- Checks financial ratios against configured covenant limits
- Produces a compliance scorecard and identifies breaches
- Uses LangGraph to orchestrate extraction, calculation, and compliance steps
- Drafts a breach cure notice for human review
- Includes unit tests for compliant and breach scenarios

## Project Structure

- `app.py` — application interface and agent invocation
- `workflow.py` — LangGraph workflow
- `test_workflow.py` — workflow unit tests
- `financial.json` — sample quarterly financial data
- `financial_compliant_test.json` — compliant test data
- `financial_missing_equity.json` — missing-field test data
- `sanction.txt` — sample sanction-letter text

## Safety Note

This is a demonstration prototype, not a production credit-monitoring system. Outputs and drafted notices require review by qualified personnel. Do not use real borrower data or confidential sanction letters in this demo.

## Tests

Run the workflow tests with:

```bash
python -m unittest test_workflow.py
```
## Demo files

Use these sample files to test the deployed app:

- `sanction.txt` — sample sanction letter and covenant limits
- `financial_compliant_test.json` — sample data with compliant covenants
- `financial_breach_test.json` — sample data that triggers a DSCR breach
- `financial_missing_equity.json` — sample data to test missing-field handling

Download the files from this repository, then upload the sanction letter and one financial JSON file to the app and click **Review Covenants**.

The sample data is fictional and for demonstration only.

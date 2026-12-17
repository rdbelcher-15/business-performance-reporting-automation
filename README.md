# Business Performance Reporting Automation

A Python pipeline that turns raw sales transactions into a management report. It calculates key business metrics with pandas, then generates a written report, either with Claude or from a built-in template.

## How it works

1. **Load data**: reads sales transactions from `data/sales.csv`
2. **Calculate metrics**: total revenue, units, average transaction value, and revenue by month, region, category, and product
3. **Generate report**: if an `ANTHROPIC_API_KEY` is set, Claude writes the report (summary, findings, risks, recommendations). Otherwise a template report is used, so the project runs with no setup.
4. **Save output**: prints the report and writes it to `report.md`

## Project structure

```
├── data/
│   └── sales.csv        # sample sales transactions
├── src/
│   ├── metrics.py       # revenue and KPI calculations
│   ├── report.py        # AI-generated management report
│   └── main.py          # pipeline entry point
├── requirements.txt
└── README.md
```

## Quick start

```bash
pip install -r requirements.txt
python src/main.py
```

No API key is needed. The pipeline falls back to a template report.

## Enable AI-written reports

Set your API key as an environment variable (or a Codespaces secret):

```bash
export ANTHROPIC_API_KEY="your-key-here"
python src/main.py
```

The report is then written by Claude from the calculated metrics.

## Sample output

See `report.md` for an example report generated from the sample data.

## Tech stack

Python, pandas, Anthropic API (optional)

## Possible next steps

- Load data from a database or live source instead of CSV
- Add charts for revenue trends
- Schedule the pipeline to run automatically each month

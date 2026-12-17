import os
from metrics import load_sales, calculate_metrics


def template_report(m):
    top = max(m["revenue_by_region"], key=m["revenue_by_region"].get)
    best_product = next(iter(m["top_products"]))
    months = list(m["revenue_by_month"].items())
    first, last = months[0], months[-1]
    trend = "grew" if last[1] > first[1] else "declined"
    categories = "\n".join(
        f"- {k}: ${v:,.2f}" for k, v in m["revenue_by_category"].items()
    )
    return f"""# Management Report

## Summary
Total revenue was ${m['total_revenue']:,.2f} across {m['transaction_count']} transactions
({m['total_units']} units), averaging ${m['avg_transaction_value']:,.2f} per transaction.

## Key Findings
- Top region: {top} (${m['revenue_by_region'][top]:,.2f})
- Top product: {best_product} (${m['top_products'][best_product]:,.2f})
- Monthly revenue {trend} from ${first[1]:,.2f} in {first[0]} to ${last[1]:,.2f} in {last[0]}

## Revenue by Category
{categories}
"""


def main():
    metrics = calculate_metrics(load_sales())

    if os.getenv("ANTHROPIC_API_KEY"):
        from report import generate_report
        report = generate_report(metrics)
        print("Using AI-generated report.\n")
    else:
        report = template_report(metrics)
        print("No API key found, using template report.\n")

    print(report)
    with open("report.md", "w") as f:
        f.write(report)


if __name__ == "__main__":
    main()
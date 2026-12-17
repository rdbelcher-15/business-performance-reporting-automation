import json
import anthropic
# pip install anthropic


def generate_report(metrics):
    client = anthropic.Anthropic()
    prompt = (
        "You are a business analyst. Using the metrics below, write a short "
        "management report with these sections: Summary, Key Findings, "
        "Risks or Concerns, and Recommendations. Use plain language and "
        "reference specific numbers.\n\n"
        f"Metrics:\n{json.dumps(metrics, indent=2)}"
    )
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text
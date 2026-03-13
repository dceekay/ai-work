from datetime import datetime


def build_briefing_report(briefing):
    """
    Convert a briefing database object into a report payload
    suitable for HTML rendering.
    """

    report = {
        "title": f"{briefing.company_name} ({briefing.ticker}) Briefing",
        "company": briefing.company_name,
        "ticker": briefing.ticker,
        "sector": briefing.sector,
        "analyst": briefing.analyst_name,
        "summary": briefing.summary,
        "recommendation": briefing.recommendation,
        "key_points": [p.content for p in briefing.key_points],
        "risks": [r.content for r in briefing.risks],
        "metrics": [
            {
                "name": m.name,
                "value": m.value
            }
            for m in briefing.metrics
        ],
        "generated_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    }

    return report
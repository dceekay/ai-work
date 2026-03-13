from sqlalchemy.orm import Session
from app.models.briefing import (
    Briefing,
    BriefingPoint,
    BriefingRisk,
    BriefingMetric,
)


def create_briefing(db: Session, data):

    briefing = Briefing(
        company_name=data.companyName,
        ticker=data.ticker.upper(),
        sector=data.sector,
        analyst_name=data.analystName,
        summary=data.summary,
        recommendation=data.recommendation,
    )

    db.add(briefing)
    db.flush()

    for point in data.keyPoints:
        db.add(
            BriefingPoint(
                briefing_id=briefing.id,
                content=point,
            )
        )

    for risk in data.risks:
        db.add(
            BriefingRisk(
                briefing_id=briefing.id,
                content=risk,
            )
        )

    if data.metrics:
        for m in data.metrics:
            db.add(
                BriefingMetric(
                    briefing_id=briefing.id,
                    name=m.name,
                    value=m.value,
                )
            )

    db.commit()

    return briefing
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.briefing import Briefing, BriefingPoint, BriefingRisk, BriefingMetric
from app.schemas.briefing import BriefingCreate

router = APIRouter()


@router.post("/briefings")
def create_briefing(data: BriefingCreate, db: Session = Depends(get_db)):

    briefing = Briefing(
        company_name=data.companyName,
        ticker=data.ticker.upper(),
        sector=data.sector,
        analyst_name=data.analystName,
        summary=data.summary,
        recommendation=data.recommendation
    )

    db.add(briefing)
    db.commit()
    db.refresh(briefing)

    for point in data.keyPoints:
        db.add(BriefingPoint(briefing_id=briefing.id, content=point))

    for risk in data.risks:
        db.add(BriefingRisk(briefing_id=briefing.id, content=risk))

    if data.metrics:
        for metric in data.metrics:
            db.add(
                BriefingMetric(
                    briefing_id=briefing.id,
                    name=metric.name,
                    value=metric.value
                )
            )

    db.commit()

    return {"id": briefing.id}


@router.get("/briefings/{id}")
def get_briefing(id: int, db: Session = Depends(get_db)):

    briefing = db.query(Briefing).filter(Briefing.id == id).first()

    if not briefing:
        raise HTTPException(status_code=404)

    return briefing
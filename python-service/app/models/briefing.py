from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base


class Briefing(Base):
    __tablename__ = "briefings"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    ticker = Column(String, nullable=False)
    sector = Column(String)
    analyst_name = Column(String)
    summary = Column(Text, nullable=False)
    recommendation = Column(Text, nullable=False)

    key_points = relationship("BriefingPoint", back_populates="briefing")
    risks = relationship("BriefingRisk", back_populates="briefing")
    metrics = relationship("BriefingMetric", back_populates="briefing")


class BriefingPoint(Base):
    __tablename__ = "briefing_points"

    id = Column(Integer, primary_key=True)
    briefing_id = Column(Integer, ForeignKey("briefings.id"))
    content = Column(Text)

    briefing = relationship("Briefing", back_populates="key_points")


class BriefingRisk(Base):
    __tablename__ = "briefing_risks"

    id = Column(Integer, primary_key=True)
    briefing_id = Column(Integer, ForeignKey("briefings.id"))
    content = Column(Text)

    briefing = relationship("Briefing", back_populates="risks")


class BriefingMetric(Base):
    __tablename__ = "briefing_metrics"

    id = Column(Integer, primary_key=True)
    briefing_id = Column(Integer, ForeignKey("briefings.id"))
    name = Column(String)
    value = Column(String)

    briefing = relationship("Briefing", back_populates="metrics")
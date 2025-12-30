from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text, JSON
from sqlalchemy.orm import sessionmaker, declarative_base
import datetime

SQLALCHEMY_DATABASE_URL = "sqlite:///./market_mastermind.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class TradeRecord(Base):
    __tablename__ = "trades"
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, index=True)
    action = Column(String)
    shares = Column(Integer)
    price = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    reason = Column(Text)
    risk_score = Column(Float)
    decision_grade = Column(String)
    patterns = Column(Text)
    learning_point = Column(Text)
    recommendation = Column(Text)
    portfolio_value_before = Column(Float)
    portfolio_value_after = Column(Float)
    available_cash_before = Column(Float)
    available_cash_after = Column(Float)

class PortfolioSnapshot(Base):
    __tablename__ = "portfolio_snapshots"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    total_value = Column(Float)
    available_cash = Column(Float)
    invested_amount = Column(Float)
    pnl = Column(Float)
    pnl_percentage = Column(Float)
    positions = Column(Text)

Base.metadata.create_all(bind=engine)

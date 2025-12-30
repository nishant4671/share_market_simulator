# backend/models.py - Pydantic models for request/response
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict
import datetime
from enum import Enum

class TradeAction(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class TradeCreate(BaseModel):
    """Request model for creating a trade"""
    symbol: str = Field(..., min_length=1, max_length=10, example="AAPL")
    action: TradeAction = Field(..., example="BUY")
    shares: int = Field(..., gt=0, example=10)
    reason: str = Field(..., max_length=500, example="Price breakout observed")
    
    @validator('shares')
    def validate_shares(cls, v):
        if v > 10000:
            raise ValueError('Share size too large for simulation')
        return v

class TradeResponse(BaseModel):
    """Response model for trade execution"""
    success: bool
    trade_id: Optional[int] = None
    symbol: str
    action: str
    shares: int
    price: float
    timestamp: str
    reason: str
    
    # Risk analysis
    risk_score: float
    decision_grade: str
    patterns: List[str]
    learning_point: str
    recommendation: str
    
    # Portfolio update
    portfolio_value: float
    available_cash: float
    pnl: float
    pnl_percentage: float
    
    # Metadata
    execution_time: str

class Position(BaseModel):
    """Portfolio position"""
    symbol: str
    shares: int
    avg_price: float
    current_price: float
    value: float
    pnl: float
    pnl_percentage: float

class PortfolioResponse(BaseModel):
    """Portfolio response"""
    total_value: float
    available_cash: float
    invested_amount: float
    pnl: float
    pnl_percentage: float
    positions: List[Position]
    last_updated: str

class MarketDataResponse(BaseModel):
    """Market data response"""
    symbol: str
    current_price: float
    change: float
    change_percent: float
    volume: int
    high: float
    low: float
    open: float
    previous_close: float
    last_updated: str

class RiskInsight(BaseModel):
    """Risk insight for dashboard"""
    category: str
    score: float
    trend: str  # IMPROVING, DETERIORATING, STABLE
    recommendation: str
    examples: List[str]

class RiskInsightsResponse(BaseModel):
    """Collection of risk insights"""
    overall_risk_score: float
    insights: List[RiskInsight]
    generated_at: str

class ErrorResponse(BaseModel):
    """Error response model"""
    error: str
    detail: Optional[str] = None
    timestamp: str

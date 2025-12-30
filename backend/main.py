"""
Market Mastermind Backend - FastAPI Application
Main entry point with CORS middleware added
"""

from fastapi import FastAPI, WebSocket, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # NEW: Add CORS import
import uvicorn
from datetime import datetime
import json

# Import our modules
from core import schemas, risk_engine
from backend import services
from backend.database import SessionLocal, engine, Base
from backend.models import TradeCreate

# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Market Mastermind API",
    description="Financial Market Simulation & Intelligence Platform",
    version="1.0.0"
)

# NEW: Add CORS middleware to allow frontend (port 5173) to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Frontend runs on this port
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Health check endpoint
@app.get("/api/health")
async def health_check():
    """Check if backend is running"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Market Mastermind Backend"
    }

# Market data endpoint
@app.get("/api/market/{symbol}")
async def get_market_data(symbol: str):
    """Get market data for a symbol (like AAPL)"""
    try:
        data = await services.get_market_data(symbol)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Trade execution endpoint
@app.post("/api/trades")
async def execute_trade(trade: TradeCreate):
    """Execute a simulated trade"""
    try:
        # Get market context for the symbol
        market_context = await services.get_market_context(trade.symbol)
        
        # Get risk analysis
        risk_analysis = risk_engine.analyze_trade_risk(trade, market_context)
        
        # Execute the trade
        trade_result = await services.execute_simulated_trade(trade, market_context)
        
        # Combine trade result with risk analysis
        response = {
            **trade_result.dict(),
            "risk_analysis": risk_analysis
        }
        
        return response
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Portfolio endpoint
@app.get("/api/portfolio")
async def get_portfolio():
    """Get current portfolio state"""
    try:
        portfolio = await services.get_current_portfolio()
        return portfolio
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Trade history endpoint
@app.get("/api/trades/history")
async def get_trade_history(limit: int = 50):
    """Get recent trade history"""
    try:
        history = await services.get_trade_history(limit)
        return history
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Risk insights endpoint
@app.get("/api/insights/risk")
async def get_risk_insights():
    """Get overall risk insights for the portfolio"""
    try:
        insights = await services.get_risk_insights()
        return insights
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# WebSocket endpoint for real-time updates
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket connection for real-time updates"""
    await websocket.accept()
    try:
        while True:
            # For now, just keep connection alive
            # In future, push real-time updates here
            await websocket.receive_text()
    except Exception:
        # Client disconnected
        pass

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API info"""
    return {
        "message": "Market Mastermind API",
        "docs": "/docs",
        "health": "/api/health"
    }

# Run the app if this file is executed directly
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

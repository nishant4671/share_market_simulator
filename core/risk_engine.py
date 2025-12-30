"""
RISK INTELLIGENCE ENGINE - Market Mastermind
Complete risk analysis and pattern recognition system
"""

from typing import Dict, Any, List
import datetime

class RiskEngine:
    """
    Core risk analysis engine that evaluates trades for risk and patterns
    """
    
    def __init__(self):
        """Initialize the risk engine with default settings"""
        self.risk_thresholds = {
            'LOW': 30,
            'MEDIUM': 60, 
            'HIGH': 80
        }
        self.patterns_db = {
            'BREAKOUT': {'volatility': 0.02, 'trend': 'UP'},
            'MOMENTUM': {'volume': 1000000, 'trend': 'UP'},
            'MEAN_REVERSION': {'volatility': 0.015, 'trend': 'NEUTRAL'},
            'REVERSAL': {'volatility': 0.03, 'trend_change': True}
        }
        print("🧠 Risk Intelligence Engine Initialized")
    
    def assess_risk(self, trade, market_context) -> Dict[str, Any]:
        """
        Assess the risk level of a trade
        
        Args:
            trade: Trade object containing trade details
            market_context: MarketContext object with market conditions
            
        Returns:
            Dictionary with risk assessment results
        """
        risk_score = 0
        
        # 1. Position Size Risk (30% weight)
        position_size_score = min(100, trade.shares * 2)  # Simplified calculation
        risk_score += position_size_score * 0.3
        
        # 2. Market Volatility Risk (30% weight)
        volatility_score = 0
        if market_context.volatility > 0.03:
            volatility_score = 80
        elif market_context.volatility > 0.02:
            volatility_score = 50
        elif market_context.volatility > 0.01:
            volatility_score = 20
        
        risk_score += volatility_score * 0.3
        
        # 3. Trend Alignment Risk (20% weight)
        trend_score = 0
        if market_context.trend == 'DOWN' and trade.action == 'BUY':
            trend_score = 70  # Buying in downtrend = risky
        elif market_context.trend == 'UP' and trade.action == 'SELL':
            trend_score = 40  # Selling in uptrend = moderately risky
        elif market_context.trend == 'UP' and trade.action == 'BUY':
            trend_score = 10  # Buying in uptrend = low risk
        elif market_context.trend == 'DOWN' and trade.action == 'SELL':
            trend_score = 20  # Selling in downtrend = low-medium risk
        
        risk_score += trend_score * 0.2
        
        # 4. Market Condition Risk (20% weight)
        condition_score = 0
        if market_context.market_condition == 'HIGH_VOLATILITY':
            condition_score = 60
        elif market_context.market_condition == 'CRASH':
            condition_score = 90
        elif market_context.market_condition == 'BEAR':
            condition_score = 70
        
        risk_score += condition_score * 0.2
        
        # Cap the score between 0 and 100
        risk_score = min(100, max(0, risk_score))
        
        # Determine risk category and grade
        if risk_score < 30:
            risk_category = 'LOW'
            decision_grade = 'A'
            learning_point = 'Excellent low-risk trade with good timing'
            recommendation = 'Proceed with confidence'
        elif risk_score < 60:
            risk_category = 'MEDIUM'
            decision_grade = 'B'
            learning_point = 'Moderate risk trade. Consider position sizing and timing'
            recommendation = 'Proceed with caution, consider smaller position'
        elif risk_score < 80:
            risk_category = 'HIGH'
            decision_grade = 'C'
            learning_point = 'High risk trade. Poor timing or excessive position size'
            recommendation = 'Wait for better entry or reduce position significantly'
        else:
            risk_category = 'EXTREME'
            decision_grade = 'D'
            learning_point = 'Extreme risk! Multiple risk factors present'
            recommendation = 'Avoid this trade or use minimal position size'
        
        # Position size risk category
        if trade.shares <= 10:
            position_size_risk = 'LOW'
        elif trade.shares <= 50:
            position_size_risk = 'MEDIUM'
        else:
            position_size_risk = 'HIGH'
        
        # Trading behavior insight
        behavior_insight = self._analyze_behavior(trade, market_context)
        
        return {
            'risk_score': round(risk_score, 1),
            'risk_category': risk_category,
            'position_size_risk': position_size_risk,
            'decision_grade': decision_grade,
            'learning_point': learning_point,
            'recommendation': recommendation,
            'behavior_insight': behavior_insight
        }
    
    def analyze_patterns(self, trade, market_context) -> Dict[str, Any]:
        """
        Analyze trading patterns in the current trade
        
        Args:
            trade: Trade object
            market_context: MarketContext object
            
        Returns:
            Dictionary with pattern analysis
        """
        patterns_found = []
        
        # Check for breakout pattern
        if (market_context.volatility > 0.02 and 
            market_context.trend == 'UP' and 
            trade.action == 'BUY'):
            patterns_found.append('BREAKOUT')
        
        # Check for momentum pattern
        if (market_context.volume > 500000 and 
            market_context.trend == 'UP' and
            abs(market_context.price - trade.price) / trade.price < 0.01):
            patterns_found.append('MOMENTUM')
        
        # Check for mean reversion pattern
        if (market_context.volatility < 0.015 and
            market_context.trend == 'NEUTRAL' and
            trade.action in ['BUY', 'SELL']):
            patterns_found.append('MEAN_REVERSION')
        
        # Check for reversal pattern
        if market_context.volatility > 0.03:
            patterns_found.append('REVERSAL')
        
        # Determine primary pattern
        primary_pattern = patterns_found[0] if patterns_found else 'NONE'
        
        return {
            'patterns': patterns_found,
            'primary_pattern': primary_pattern,
            'pattern_count': len(patterns_found)
        }
    
    def _analyze_behavior(self, trade, market_context) -> str:
        """
        Analyze trading behavior insights
        
        Args:
            trade: Trade object
            market_context: MarketContext object
            
        Returns:
            String with behavior insight
        """
        if trade.shares > 100:
            return "Large position size detected - consider scaling in smaller amounts"
        elif market_context.volatility > 0.025 and trade.action == 'BUY':
            return "Buying during high volatility - aggressive behavior"
        elif market_context.trend == 'DOWN' and trade.action == 'BUY':
            return "Contrarian buying in downtrend - high conviction required"
        elif market_context.trend == 'UP' and trade.action == 'SELL':
            return "Taking profits in uptrend - conservative approach"
        else:
            return "Normal trading behavior observed"

def analyze_trade(trade, market_context) -> Dict[str, Any]:
    """
    Main entry point for trade analysis - combines risk assessment and pattern analysis
    
    Args:
        trade: Trade object from schemas
        market_context: MarketContext object from schemas
    
    Returns:
        dict: Combined analysis with risk score, grade, learning points, etc.
    """
    engine = RiskEngine()
    
    # Get risk assessment
    risk_result = engine.assess_risk(trade, market_context)
    
    # Get pattern analysis
    pattern_result = engine.analyze_patterns(trade, market_context)
    
    # Combine results into comprehensive analysis
    combined_result = {
        'risk_score': risk_result.get('risk_score', 0),
        'risk_category': risk_result.get('risk_category', 'UNKNOWN'),
        'position_size_risk': risk_result.get('position_size_risk', 'UNKNOWN'),
        'patterns': pattern_result.get('patterns', []),
        'primary_pattern': pattern_result.get('primary_pattern', 'NONE'),
        'pattern_count': pattern_result.get('pattern_count', 0),
        'decision_grade': risk_result.get('decision_grade', 'N/A'),
        'learning_point': risk_result.get('learning_point', 'No insights'),
        'recommendation': risk_result.get('recommendation', 'No recommendation'),
        'behavior_insight': risk_result.get('behavior_insight', ''),
        'timestamp': datetime.datetime.now().isoformat()
    }
    
    return combined_result

# Quick self-test when module is run directly
if __name__ == "__main__":
    print("🧪 Running risk engine self-test...")
    
    # Import needed classes
    from schemas import Trade, MarketContext
    
    # Create test data
    test_trade = Trade(
        symbol='TEST',
        action='BUY',
        shares=25,
        price=100.0,
        timestamp=datetime.datetime.now().isoformat(),
        reason='Self-test'
    )
    
    test_context = MarketContext(
        symbol='TEST',
        price=100.0,
        volatility=0.02,
        trend='UP',
        volume=750000,
        market_condition='NORMAL'
    )
    
    # Run analysis
    result = analyze_trade(test_trade, test_context)
    
    print(f"✅ Self-test passed!")
    print(f"   Risk Score: {result['risk_score']}")
    print(f"   Grade: {result['decision_grade']}")
    print(f"   Patterns: {result['patterns']}")

"""
RISK INTELLIGENCE ENGINE
The brain that understands WHY trades work or fail
"""
import pandas as pd
# Numerical helpers used in statistics and scoring
import numpy as np
# Datetime utilities for parsing and time-based rules
from datetime import datetime, timedelta
# yfinance is available in this repo for optional market lookups (not used heavily here)
import yfinance as yf
# Typing hints to make function signatures clear to readers and linters
from typing import Dict, List, Tuple, Any
# JSON for optional persistence of reports
import json
# Quiet down noisy library warnings to keep output readable in demos
import warnings
warnings.filterwarnings('ignore')

# Import our schemas
try:
    from schemas import Trade, MarketContext
    print("✅ Schemas imported successfully")
except ImportError:
    print("⚠️  schemas.py not found - creating basic schemas")
    
    # Fallback schemas
    from dataclasses import dataclass
    from typing import Dict, Optional
    
    @dataclass
    class Trade:
        symbol: str
        shares: int
        price: float
        action: str = 'BUY'
        reason: str = 'Manual entry'
        timestamp: str = None
        metrics: Optional[Dict] = None
        
        def __post_init__(self):
            if self.timestamp is None:
                self.timestamp = datetime.now().isoformat()
        
        @classmethod
        def from_dict(cls, data: dict):
            # Handle 'quantity' field alias
            if 'quantity' in data and 'shares' not in data:
                data['shares'] = data.pop('quantity')
            
            # Extract only the fields that Trade expects
            allowed_fields = {'symbol', 'shares', 'price', 'action', 'reason', 'timestamp', 'metrics'}
            filtered_data = {k: v for k, v in data.items() if k in allowed_fields}
            
            return cls(**filtered_data)
    
    @dataclass
    class MarketContext:
        market_trend: str = 'NEUTRAL'
        vix_level: float = 20.0
        sector_performance: Dict = None

class RiskIntelligenceEngine:
    # Purpose: A compact engine to analyze the risk and quality of trade decisions.
    # Motivation: Provide explainable, testable heuristics that can be extended.
    # Technique: Rule-based scoring, pattern matching, and simple aggregate metrics.
    # Requirements: Trades should be passed as dicts containing at least `symbol`,
    #               `action`, `quantity`, `price`, `reason`, `timestamp`, and optional `metrics`.
    def __init__(self):
        # Load default risk rules and pattern library; these are easily replaced.
        self.risk_rules = self._load_risk_rules()
        self.patterns = self._load_pattern_library()
        print("🧠 Risk Intelligence Engine Initialized")

    def _load_risk_rules(self) -> Dict:
        # Purpose: Centralize tuning parameters in one place for clarity and testing.
        # Technique: Return a nested dict of conservative defaults; users can replace it.
        return {
            'position_sizing': {
                'max_single_position': 0.25,  # 25% of portfolio as a cap guideline
                'max_sector_exposure': 0.40,  # 40% max in a single sector
                'max_daily_loss': 0.02,  # 2% daily loss threshold
            },
            'entry_rules': {
                'volatility_threshold': 40,  # Avoid entering into extremely volatile trades
                'volume_minimum': 1000000,  # Filter out low-liquidity names
                'trend_confirmation': True,  # Require trend confirmation for entries
            },
            'exit_rules': {
                'profit_target': 0.15,  # Target 15% profit
                'stop_loss': 0.08,  # Stop at 8% loss
                'trailing_stop': 0.05,  # Use 5% trailing stops where appropriate
            }
        }

    def _load_pattern_library(self) -> Dict:
        # Purpose: Provide human-readable pattern definitions and baseline success rates.
        # Technique: Simple dict that maps pattern names to descriptors and expected success.
        return {
            'momentum_continuation': {
                'description': 'Strong trend continuing',
                'indicators': ['rising_volume', 'higher_highs', 'MA_alignment'],
                'success_rate': 0.68
            },
            'mean_reversion': {
                'description': 'Price returning to average',
                'indicators': ['oversold_rsi', 'price_extreme', 'volume_spike'],
                'success_rate': 0.72
            },
            'breakout': {
                'description': 'Price breaking key level',
                'indicators': ['consolidation', 'volume_expansion', 'volatility_compression'],
                'success_rate': 0.61
            },
            'reversal': {
                'description': 'Trend changing direction',
                'indicators': ['divergence', 'exhaustion_gaps', 'sentiment_extreme'],
                'success_rate': 0.55
            }
        }

    def analyze_trade_decision(self, trade_data, market_context_data=None):
        """
        Analyze a trade decision - accepts both Trade objects and dicts for compatibility
        
        Args:
            trade_data: Either Trade object or dict following Trade schema
            market_context_data: Either MarketContext object or dict
        
        Returns:
            Dict with analysis
        """
        # Convert to Trade object if dict
        if not isinstance(trade_data, Trade):
            trade = Trade.from_dict(trade_data)
        else:
            trade = trade_data
        
        # Convert to MarketContext if dict
        if market_context_data and not isinstance(market_context_data, MarketContext):
            market_context = MarketContext(**market_context_data)
        else:
            market_context = market_context_data or MarketContext()
        
        # Convert trade object back to dict for now to maintain compatibility with rest of method
        trade_data = {
            'symbol': trade.symbol,
            'action': trade.action,
            'shares': trade.shares,
            'price': trade.price,
            'reason': trade.reason,
            'timestamp': trade.timestamp,
            'metrics': trade.metrics or {}
        }
        
        analysis = {
            'trade_summary': trade_data,
            'market_context': {
                'market_trend': market_context.market_trend,
                'vix_level': market_context.vix_level,
                'sector_performance': market_context.sector_performance or {}
            },
            'risk_assessment': {},
            'pattern_recognition': {},
            'decision_quality': {},
            'learning_points': []
        }

        # 1. Assess trade-level risks and build `risk_assessment` structure.
        analysis['risk_assessment'] = self._assess_trade_risk(trade_data)

        # 2. Detect patterns suggested by the trade reason and market context.
        market_context_dict = {
            'market_trend': market_context.market_trend,
            'vix_level': market_context.vix_level,
            'sector_performance': market_context.sector_performance or {},
            'economic_calendar': market_context.economic_calendar if hasattr(market_context, 'economic_calendar') else 'Normal'
        }
        analysis['pattern_recognition'] = self._identify_patterns(trade_data, market_context_dict)

        # 3. Score the decision quality using the risk assessment and pattern recognition.
        analysis['decision_quality'] = self._score_decision_quality(trade_data, analysis)

        # 4. Convert analysis into actionable learning points and recommendations.
        analysis['learning_points'] = self._generate_learning_points(analysis)

        return analysis

    def _assess_trade_risk(self, trade: Dict) -> Dict:
        # Purpose: Derive multiple risk sub-scores (position, volatility, timing, concentration).
        # Technique: Combine simple heuristics into a compact risk_metrics dict.
        risk_metrics = {}

        # Position size risk: basic thresholding on dollar exposure.
        # Support both 'quantity' and 'shares' for compatibility with different data sources/tests
        quantity = trade.get('quantity', trade.get('shares', 0))
        position_value = quantity * trade['price']
        risk_metrics['position_size_risk'] = self._calculate_position_risk(position_value)

        # Volatility risk: use provided metric if available; otherwise set UNKNOWN.
        if 'metrics' in trade and 'volatility' in trade['metrics']:
            vol = trade['metrics']['volatility']
            risk_metrics['volatility_risk'] = 'HIGH' if vol > 40 else ('MEDIUM' if vol > 20 else 'LOW')
            # Volatility score is a monotonically decreasing function of vol (higher vol -> lower score)
            risk_metrics['volatility_score'] = max(0, 100 - vol * 2)  # 100 at 0%, ~0 at 50%+
        else:
            risk_metrics['volatility_risk'] = 'UNKNOWN'
            risk_metrics['volatility_score'] = 50

        # Timing risk: crude rule-based assessment based on hour of timestamp.
        # Handle both timestamp formats
        timestamp_str = trade['timestamp']
        if 'T' in timestamp_str:
            # ISO format: 2025-12-27T17:40:39.104584
            timestamp_str = timestamp_str.split('.')[0]  # Remove microseconds
            trade_time = datetime.strptime(timestamp_str, '%Y-%m-%dT%H:%M:%S')
        else:
            # Standard format: 2025-12-27 17:40:39
            trade_time = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
        hour = trade_time.hour
        if 9 <= hour <= 11:  # Morning market hours often liquid and directional
            risk_metrics['timing_risk'] = 'LOW'
        elif 13 <= hour <= 15:  # Afternoon can be choppier
            risk_metrics['timing_risk'] = 'MEDIUM'
        else:
            # Pre-market, late session or overnight decisions considered higher risk here
            risk_metrics['timing_risk'] = 'HIGH'

        # Concentration risk: simple per-trade proxy; full system should check portfolio state.
        risk_metrics['concentration_risk'] = self._calculate_concentration_risk(trade)

        # Combine the submetrics into an overall risk score (0-100): higher is safer.
        risk_metrics['overall_risk_score'] = self._calculate_overall_risk_score(risk_metrics)

        return risk_metrics

    def _calculate_position_risk(self, position_value: float) -> str:
        # Purpose: Bucket dollar exposure into human-readable risk classes.
        if position_value > 5000:
            return 'VERY_HIGH'
        elif position_value > 2000:
            return 'HIGH'
        elif position_value > 500:
            return 'MEDIUM'
        else:
            return 'LOW'

    def _calculate_concentration_risk(self, trade: Dict) -> str:
        # Purpose: Quick heuristic to flag large single-position concentration.
        # Note: In a portfolio-aware system, this would examine other holdings.
        quantity = trade.get('quantity', trade.get('shares', 0))
        if quantity * trade['price'] > 3000:
            return 'HIGH_CONCENTRATION'
        else:
            return 'ACCEPTABLE'

    def _calculate_overall_risk_score(self, risk_metrics: Dict) -> int:
        # Purpose: Combine sub-risks into a single interpretable score (0-100).
        score = 100

        # Penalize based on position size
        if risk_metrics['position_size_risk'] == 'VERY_HIGH':
            score -= 40
        elif risk_metrics['position_size_risk'] == 'HIGH':
            score -= 25
        elif risk_metrics['position_size_risk'] == 'MEDIUM':
            score -= 10

        # Penalize based on volatility exposure
        if risk_metrics['volatility_risk'] == 'HIGH':
            score -= 30
        elif risk_metrics['volatility_risk'] == 'MEDIUM':
            score -= 15

        # Penalize based on timing
        if risk_metrics['timing_risk'] == 'HIGH':
            score -= 20
        elif risk_metrics['timing_risk'] == 'MEDIUM':
            score -= 10

        # Clamp to [0,100] to avoid surprising results
        return max(0, min(100, score))

    def _identify_patterns(self, trade: Dict, market_context: Dict) -> Dict:
        # Purpose: Detect which high-level market pattern (if any) the trade aligns with.
        patterns_found = []

        # Use the human-entered `reason` text to match common pattern keywords.
        reason_lower = trade['reason'].lower()

        if any(word in reason_lower for word in ['breakout', 'resistance', 'support']):
            patterns_found.append({
                'pattern': 'breakout',
                'confidence': 0.75,
                'description': self.patterns['breakout']['description'],
                'success_rate': self.patterns['breakout']['success_rate']
            })

        if any(word in reason_lower for word in ['momentum', 'trend', 'continuing']):
            patterns_found.append({
                'pattern': 'momentum_continuation',
                'confidence': 0.80,
                'description': self.patterns['momentum_continuation']['description'],
                'success_rate': self.patterns['momentum_continuation']['success_rate']
            })

        if any(word in reason_lower for word in ['oversold', 'overbought', 'revert', 'average']):
            patterns_found.append({
                'pattern': 'mean_reversion',
                'confidence': 0.70,
                'description': self.patterns['mean_reversion']['description'],
                'success_rate': self.patterns['mean_reversion']['success_rate']
            })

        # Use simple market context signals to add pattern confirmations.
        if market_context.get('trend') == 'UP' and trade['action'] == 'BUY':
            patterns_found.append({
                'pattern': 'trend_following',
                'confidence': 0.65,
                'description': 'Following established uptrend',
                'success_rate': 0.67
            })

        return {
            'patterns_identified': patterns_found,
            'primary_pattern': patterns_found[0] if patterns_found else None,
            'pattern_count': len(patterns_found)
        }

    def _score_decision_quality(self, trade: Dict, analysis: Dict) -> Dict:
        # Purpose: Produce a human-friendly score, grade, feedback and component breakdown.
        score = 100

        # Reward basic good practices: a substantive reason and pattern alignment.
        if len(trade['reason']) > 10:  # Has a substantive reason
            score += 10

        if analysis['pattern_recognition']['patterns_identified']:
            score += 15

        if analysis['risk_assessment']['overall_risk_score'] > 70:
            score += 20
        elif analysis['risk_assessment']['overall_risk_score'] > 50:
            score += 10

        # Penalize for large position sizing or poor timing
        if analysis['risk_assessment']['position_size_risk'] in ['HIGH', 'VERY_HIGH']:
            score -= 25

        if analysis['risk_assessment']['timing_risk'] == 'HIGH':
            score -= 15

        # Normalize and grade
        score = max(0, min(100, score))

        if score >= 90:
            grade = 'A+'
            feedback = 'Exceptional decision-making'
        elif score >= 80:
            grade = 'A'
            feedback = 'Excellent decision'
        elif score >= 70:
            grade = 'B+'
            feedback = 'Good decision with minor improvements possible'
        elif score >= 60:
            grade = 'B'
            feedback = 'Average decision - room for improvement'
        elif score >= 50:
            grade = 'C'
            feedback = 'Below average - significant improvements needed'
        else:
            grade = 'D'
            feedback = 'Poor decision - review fundamentals'

        return {
            'score': score,
            'grade': grade,
            'feedback': feedback,
            'components': {
                'reasoning_quality': 10 if len(trade['reason']) > 10 else 5,
                'pattern_alignment': 15 if analysis['pattern_recognition']['patterns_identified'] else 0,
                'risk_management': analysis['risk_assessment']['overall_risk_score'] // 2,
                'position_sizing': 25 if analysis['risk_assessment']['position_size_risk'] in ['LOW', 'MEDIUM'] else 0,
                'timing': 20 if analysis['risk_assessment']['timing_risk'] == 'LOW' else 10
            }
        }

    def _generate_learning_points(self, analysis: Dict) -> List[str]:
        # Purpose: Turn analysis outputs into human-readable takeaways and actions.
        learning_points = []

        # Highlight risk management if overall score is low
        risk_score = analysis['risk_assessment']['overall_risk_score']
        if risk_score < 60:
            learning_points.append(f"⚠️ Risk management needs improvement (score: {risk_score}/100)")

        # If patterns were recognized, include the primary pattern and its baseline success rate
        if analysis['pattern_recognition']['patterns_identified']:
            primary = analysis['pattern_recognition']['primary_pattern']
            learning_points.append(f"📊 Pattern identified: {primary['pattern']} (success rate: {primary['success_rate']*100:.0f}%)")

        # Include decision quality summary and feedback
        quality = analysis['decision_quality']
        learning_points.append(f"🎯 Decision Quality: {quality['grade']} ({quality['score']}/100)")
        learning_points.append(f"💡 {quality['feedback']}")

        # Specific tactical recommendations from the risk assessment
        if analysis['risk_assessment']['position_size_risk'] in ['HIGH', 'VERY_HIGH']:
            learning_points.append("🔍 Recommendation: Reduce position size for better risk management")

        if analysis['risk_assessment']['timing_risk'] == 'HIGH':
            learning_points.append("⏰ Recommendation: Trade during core market hours (9:30-11:30 AM ET)")

        return learning_points

    def generate_trading_report(self, trades: List[Dict]) -> Dict:
        # Purpose: Aggregate many trades into a concise report with metrics and recommendations.
        if not trades:
            return {"error": "No trades to analyze"}

        report = {
            'summary': {},
            'performance_metrics': {},
            'risk_analysis': {},
            'behavior_patterns': {},
            'recommendations': []
        }

        # Basic summary statistics
        report['summary'] = {
            'total_trades': len(trades),
            'buy_trades': sum(1 for t in trades if t['action'] == 'BUY'),
            'sell_trades': sum(1 for t in trades if t['action'] == 'SELL'),
            'unique_symbols': len(set(t['symbol'] for t in trades)),
            'time_period': {
                'first_trade': min(t['timestamp'] for t in trades),
                'last_trade': max(t['timestamp'] for t in trades)
            }
        }

        # Performance metrics are simplified placeholders here but show structure
        report['performance_metrics'] = {
            'win_rate': self._calculate_win_rate(trades),
            'avg_position_size': np.mean([t['quantity'] * t['price'] for t in trades]),
            'risk_reward_ratio': self._estimate_risk_reward(trades),
            'consistency_score': self._calculate_consistency(trades)
        }

        # Risk analysis aggregates
        report['risk_analysis'] = {
            'max_drawdown_risk': self._calculate_drawdown_risk(trades),
            'concentration_risk': self._calculate_portfolio_concentration(trades),
            'volatility_exposure': self._calculate_volatility_exposure(trades)
        }

        # Behavioral patterns derived from the trader's history
        report['behavior_patterns'] = {
            'preferred_patterns': self._identify_behavior_patterns(trades),
            'timing_habits': self._analyze_timing_patterns(trades),
            'reasoning_patterns': self._analyze_reasoning_patterns(trades)
        }

        # Generate final recommendations based on the report
        report['recommendations'] = self._generate_recommendations(report)

        return report

    def _calculate_win_rate(self, trades: List[Dict]) -> float:
        # Purpose: Provide a rough estimate of expected win rate using reason keywords.
        # Note: In a production system, this would use true entry/exit performance data.
        total_success = 0
        for trade in trades:
            reason = trade['reason'].lower()
            if 'breakout' in reason:
                total_success += 0.61
            elif any(word in reason for word in ['momentum', 'trend']):
                total_success += 0.68
            elif any(word in reason for word in ['oversold', 'revert']):
                total_success += 0.72
            else:
                total_success += 0.55

        return total_success / len(trades) if trades else 0

    def _estimate_risk_reward(self, trades: List[Dict]) -> float:
        # Purpose: Placeholder for risk-reward estimation. Return a conservative default.
        return 1.5  # Placeholder value; replace with observed distribution in production

    def _calculate_consistency(self, trades: List[Dict]) -> float:
        # Purpose: Estimate how consistent position sizing is across trades (higher is better).
        if len(trades) < 2:
            return 50

        # Use coefficient of variation (std/mean) to estimate variability and convert to a score
        position_sizes = [t['quantity'] * t['price'] for t in trades]
        cv = np.std(position_sizes) / np.mean(position_sizes) if np.mean(position_sizes) > 0 else 1
        consistency = max(0, 100 - cv * 50)

        return consistency
        if len(trades) < 2:
            return 50
        
        # Look at position size consistency
        position_sizes = [t['quantity'] * t['price'] for t in trades]
        cv = np.std(position_sizes) / np.mean(position_sizes) if np.mean(position_sizes) > 0 else 1
        consistency = max(0, 100 - cv * 50)
        
        return consistency
    
    def _calculate_drawdown_risk(self, trades: List[Dict]) -> Dict:
        """Calculate drawdown risk metrics"""
        return {
            'risk_level': 'MEDIUM',
            'max_possible_drawdown': 12.5,  # Estimated %
            'recovery_factor': 1.8  # How quickly recovery happens
        }
    
    def _calculate_portfolio_concentration(self, trades: List[Dict]) -> Dict:
        """Calculate portfolio concentration metrics"""
        symbols = [t['symbol'] for t in trades]
        symbol_counts = {sym: symbols.count(sym) for sym in set(symbols)}
        
        if not symbol_counts:
            return {'concentration': 'LOW', 'top_symbols': []}
        
        total_trades = len(trades)
        top_symbol = max(symbol_counts.items(), key=lambda x: x[1])
        concentration_pct = (top_symbol[1] / total_trades) * 100
        
        if concentration_pct > 50:
            level = 'VERY_HIGH'
        elif concentration_pct > 30:
            level = 'HIGH'
        elif concentration_pct > 15:
            level = 'MEDIUM'
        else:
            level = 'LOW'
        
        return {
            'concentration': level,
            'top_symbols': sorted(symbol_counts.items(), key=lambda x: x[1], reverse=True)[:3],
            'concentration_percentage': concentration_pct
        }
    
    def _calculate_volatility_exposure(self, trades: List[Dict]) -> Dict:
        """Calculate volatility exposure"""
        avg_vol = np.mean([t.get('metrics', {}).get('volatility', 25) for t in trades])
        
        if avg_vol > 40:
            level = 'HIGH'
        elif avg_vol > 25:
            level = 'MEDIUM_HIGH'
        elif avg_vol > 15:
            level = 'MEDIUM'
        else:
            level = 'LOW'
        
        return {
            'average_volatility': avg_vol,
            'exposure_level': level,
            'risk_implication': 'High volatility means higher potential returns but also higher risk'
        }
    
    def _identify_behavior_patterns(self, trades: List[Dict]) -> List[Dict]:
        """Identify trader behavior patterns"""
        patterns = []
        
        # Check if trader tends to buy in morning
        morning_trades = [t for t in trades 
                         if datetime.strptime(t['timestamp'], '%Y-%m-%d %H:%M:%S').hour < 12]
        if len(morning_trades) / len(trades) > 0.6:
            patterns.append({
                'pattern': 'morning_trader',
                'confidence': 0.8,
                'description': 'Prefers trading in morning sessions'
            })
        
        # Check position sizing pattern
        sizes = [t['quantity'] * t['price'] for t in trades]
        if np.std(sizes) / np.mean(sizes) < 0.3:  # Low variance
            patterns.append({
                'pattern': 'consistent_sizer',
                'confidence': 0.75,
                'description': 'Uses consistent position sizes'
            })
        
        return patterns
    
    def _analyze_timing_patterns(self, trades: List[Dict]) -> Dict:
        """Analyze timing patterns in trading"""
        hours = [datetime.strptime(t['timestamp'], '%Y-%m-%d %H:%M:%S').hour for t in trades]
        
        return {
            'most_common_hour': max(set(hours), key=hours.count) if hours else None,
            'trading_window': f"{min(hours)}:00 to {max(hours)}:00" if hours else "N/A",
            'hour_distribution': {hour: hours.count(hour) for hour in set(hours)}
        }
    
    def _analyze_reasoning_patterns(self, trades: List[Dict]) -> Dict:
        """Analyze patterns in trade reasoning"""
        reasons = [t['reason'].lower() for t in trades]
        
        # Count keyword occurrences
        keywords = {
            'breakout': sum(1 for r in reasons if 'breakout' in r),
            'momentum': sum(1 for r in reasons if 'momentum' in r or 'trend' in r),
            'value': sum(1 for r in reasons if 'value' in r or 'cheap' in r),
            'news': sum(1 for r in reasons if 'news' in r or 'earnings' in r),
            'technical': sum(1 for r in reasons if any(word in r for word in ['support', 'resistance', 'rsi', 'moving average']))
        }
        
        primary_style = max(keywords.items(), key=lambda x: x[1])
        
        return {
            'primary_trading_style': primary_style[0],
            'keyword_frequency': keywords,
            'style_consistency': primary_style[1] / len(trades) if trades else 0
        }
    
    def _generate_recommendations(self, report: Dict) -> List[str]:
        """Generate personalized trading recommendations"""
        recs = []
        
        # Based on concentration
        concentration = report['risk_analysis']['concentration_risk']['concentration']
        if concentration in ['HIGH', 'VERY_HIGH']:
            recs.append("📊 **Diversify Portfolio**: Reduce concentration in top holdings to manage risk")
        
        # Based on volatility exposure
        vol_level = report['risk_analysis']['volatility_exposure']['exposure_level']
        if vol_level in ['HIGH', 'MEDIUM_HIGH']:
            recs.append("⚡ **Manage Volatility**: Consider adding lower-volatility positions to balance portfolio")
        
        # Based on consistency
        consistency = report['performance_metrics']['consistency_score']
        if consistency < 60:
            recs.append("🎯 **Improve Consistency**: Work on consistent position sizing and entry criteria")
        
        # Based on timing
        timing = report['behavior_patterns']['timing_habits']
        if timing.get('most_common_hour', 0) < 9 or timing.get('most_common_hour', 0) > 15:
            recs.append("⏰ **Optimize Timing**: Consider trading during core market hours (9:30 AM - 4:00 PM ET)")
        
        # Always include general recommendations
        recs.append("📈 **Track Performance**: Regularly review your trading journal and metrics")
        recs.append("🧠 **Continuous Learning**: Study both winning and losing trades for patterns")
        
        return recs

    # ===== COMPATIBILITY METHODS FOR TESTING =====
    def assess_trade_risk(self, trade_data: Dict) -> Dict:
        """
        Compatibility method for tests using existing analyze_trade_decision.
        
        Purpose: Provide backward-compatible interface for test scripts expecting assess_trade_risk.
        Motivation: Maintains test compatibility while leveraging the more comprehensive analyze_trade_decision method.
        Technique: Wraps analyze_trade_decision with minimal market context; returns simplified result format.
        Requirements: Dict type annotation; relies on analyze_trade_decision being defined.
        
        Args:
            trade_data: Dictionary with 'symbol', 'quantity', 'price', 'action' keys (from test scripts)
        
        Returns:
            Dictionary with 'risk_score', 'risk_level', 'quality_grade', 'key_insight', 'analysis', 'recommendations'
        """
        # Create minimal market context for compatibility (tests don't provide market context)
        market_context = {
            'market_trend': 'NEUTRAL',
            'vix_level': 20.0,
            'sector_performance': {},
            'economic_calendar': 'Normal'
        }
        
        # Use the existing comprehensive analysis method
        full_analysis = self.analyze_trade_decision(trade_data, market_context)
        
        # Return simplified format that backward-compatible tests expect
        return {
            'risk_score': full_analysis['risk_assessment']['overall_risk_score'],
            'risk_level': 'High' if full_analysis['risk_assessment']['overall_risk_score'] < 50 
                         else 'Medium' if full_analysis['risk_assessment']['overall_risk_score'] < 70 
                         else 'Low',
            'quality_grade': full_analysis['decision_quality']['grade'],
            'key_insight': full_analysis['learning_points'][0] if full_analysis['learning_points'] else 'No insights',
            'analysis': f"Risk score: {full_analysis['risk_assessment']['overall_risk_score']}/100",
            'recommendations': full_analysis['learning_points'][:3]  # Top 3 learning points as recommendations
        }


def analyze_trading_pattern(trades: List[Dict]) -> Dict:
    """
    Compatibility function for tests expecting pattern analysis.
    
    Purpose: Provide simple pattern analysis for batch trade evaluation.
    Motivation: Allows tests to detect trading behavior patterns without implementing full clustering.
    Technique: Iterates trades through analyze_trade_decision; extracts behavior categories from counts and results.
    Requirements: List[Dict] type hints; RiskIntelligenceEngine class must be instantiable.
    
    Args:
        trades: List of trade dictionaries, each with 'symbol', 'quantity', 'price', 'action' keys
    
    Returns:
        Dictionary with 'behavior_pattern', 'learning_points', 'improvement_suggestions'
    """
    # Edge case: No trades provided
    if not trades:
        return {
            'behavior_pattern': 'No trades yet',
            'learning_points': ['Start trading to see patterns'],
            'improvement_suggestions': ['Make your first trade']
        }
    
    # Create a temporary engine instance for analysis
    engine = RiskIntelligenceEngine()
    
    # Analyze all trades using the engine's comprehensive method
    pattern_analysis = []
    for trade in trades:
        # Provide minimal market context (tests don't supply this)
        market_context = {'market_trend': 'NEUTRAL', 'vix_level': 20.0}
        analysis = engine.analyze_trade_decision(trade, market_context)
        pattern_analysis.append(analysis)
    
    # Simple pattern detection based on buy/sell ratio
    buy_count = sum(1 for t in trades if t.get('action') == 'BUY')
    total_trades = len(trades)
    
    # Classify trading behavior based on buy/sell proportion
    if buy_count == total_trades:
        pattern = "Aggressive buying pattern"
    elif buy_count > total_trades / 2:
        pattern = "Bullish tendency"
    else:
        pattern = "Balanced approach"
    
    # Extract common themes from all learning points across trades
    all_learning_points = []
    for analysis in pattern_analysis:
        all_learning_points.extend(analysis['learning_points'])
    
    # Deduplicate and select top 3 unique learning points
    unique_points = list(set(all_learning_points))[:3]
    
    return {
        'behavior_pattern': pattern,
        'learning_points': unique_points if unique_points else ['Analyze more trades for patterns'],
        'improvement_suggestions': [
            'Review your risk management',
            'Track performance metrics',
            'Diversify your trades'
        ]
    }

# Backwards compatibility alias: some tests expect `RiskEngine` to exist
RiskEngine = RiskIntelligenceEngine

# ===== TEST THE ENGINE =====
if __name__ == "__main__":
    print("🧠 Testing Risk Intelligence Engine...\n")
    
    # Create engine
    engine = RiskIntelligenceEngine()
    
    # Sample trade data (like what your system generates)
    sample_trade = {
        'symbol': 'AAPL',
        'action': 'BUY',
        'quantity': 10,
        'price': 175.50,
        'reason': 'Price breakout above resistance with high volume',
        'timestamp': '2024-12-27 10:30:00',
        'metrics': {
            'volatility': 28.5,
            'trend': 'UP',
            'volume_trend': 'HIGH'
        }
    }
    
    sample_market_context = {
        'market_trend': 'BULLISH',
        'vix_level': 18.5,
        'sector_performance': {'technology': 1.2, 'healthcare': -0.3},
        'economic_calendar': 'Fed meeting upcoming'
    }
    
    # Analyze a single trade
    print("1. Analyzing Single Trade Decision:")
    print("-" * 40)


def analyze_trade(trade, market_context):
    """
    Main entry point for trade analysis - combines risk assessment and pattern analysis
    
    Args:
        trade: Trade object or dict
        market_context: MarketContext object or dict
    
    Returns:
        dict: Combined analysis with risk score, grade, learning points, etc.
    """
    # Use the existing engine implementation
    engine = RiskIntelligenceEngine()

    # Use the compatibility assess_trade_risk for a compact risk summary
    try:
        risk_result = engine.assess_trade_risk(trade)
    except Exception:
        # Fallback: run the full analysis and extract risk info
        full = engine.analyze_trade_decision(trade, market_context)
        risk_result = {
            'risk_score': full.get('risk_assessment', {}).get('overall_risk_score', 0),
            'risk_level': 'Unknown',
            'quality_grade': full.get('decision_quality', {}).get('grade', 'N/A'),
            'key_insight': full.get('learning_points', ["No insights"])[0] if full.get('learning_points') else 'No insights',
            'recommendations': full.get('learning_points', [])
        }

    # Get a more complete analysis to pull pattern info
    full_analysis = engine.analyze_trade_decision(trade, market_context)
    pattern_result = full_analysis.get('pattern_recognition', {})

    patterns = pattern_result.get('patterns_identified', [])
    primary = pattern_result.get('primary_pattern')
    primary_pattern = primary.get('pattern') if isinstance(primary, dict) and primary else (primary or "NONE")

    combined_result = {
        "risk_score": risk_result.get("risk_score", full_analysis.get('risk_assessment', {}).get('overall_risk_score', 0)),
        "risk_category": risk_result.get("risk_level", full_analysis.get('risk_assessment', {}).get('position_size_risk', "UNKNOWN")),
        "position_size_risk": full_analysis.get('risk_assessment', {}).get('position_size_risk', "UNKNOWN"),
        "patterns": patterns,
        "primary_pattern": primary_pattern,
        "decision_grade": risk_result.get("quality_grade", full_analysis.get('decision_quality', {}).get('grade', "N/A")),
        "learning_point": risk_result.get("key_insight", full_analysis.get('learning_points', ["No insights"])[0] if full_analysis.get('learning_points') else "No insights"),
        "recommendation": (risk_result.get("recommendations") or full_analysis.get('learning_points', []))[:1] if (risk_result.get("recommendations") or full_analysis.get('learning_points')) else [],
        "behavior_insight": ""
    }

    return combined_result
    analysis = engine.analyze_trade_decision(sample_trade, sample_market_context)
    
    print(f"   Symbol: {analysis['trade_summary']['symbol']}")
    print(f"   Action: {analysis['trade_summary']['action']}")
    print(f"   Reason: {analysis['trade_summary']['reason']}")
    print(f"   Risk Score: {analysis['risk_assessment']['overall_risk_score']}/100")
    print(f"   Decision Quality: {analysis['decision_quality']['grade']} ({analysis['decision_quality']['score']}/100)")
    
    print("\n   Key Insights:")
    for point in analysis['learning_points'][:3]:  # Show top 3
        print(f"   • {point}")
    
    # Generate a full report
    print("\n\n2. Generating Trading Performance Report:")
    print("-" * 40)
    
    # Create sample trades for report
    sample_trades = [
        sample_trade,
        {
            'symbol': 'MSFT',
            'action': 'BUY',
            'quantity': 5,
            'price': 380.25,
            'reason': 'Cloud growth momentum continuing',
            'timestamp': '2024-12-27 11:15:00',
            'metrics': {'volatility': 22.1, 'trend': 'UP', 'volume_trend': 'HIGH'}
        },
        {
            'symbol': 'TSLA',
            'action': 'BUY',
            'quantity': 3,
            'price': 250.75,
            'reason': 'Oversold bounce from support',
            'timestamp': '2024-12-27 14:45:00',
            'metrics': {'volatility': 45.2, 'trend': 'DOWN', 'volume_trend': 'MEDIUM'}
        }
    ]
    
    report = engine.generate_trading_report(sample_trades)
    
    print(f"   Total Trades Analyzed: {report['summary']['total_trades']}")
    print(f"   Estimated Win Rate: {report['performance_metrics']['win_rate']*100:.1f}%")
    print(f"   Consistency Score: {report['performance_metrics']['consistency_score']:.1f}/100")
    
    print(f"\n   Primary Trading Style: {report['behavior_patterns']['reasoning_patterns']['primary_trading_style']}")
    
    print("\n   Top Recommendations:")
    for i, rec in enumerate(report['recommendations'][:3], 1):
        print(f"   {i}. {rec}")
    
    print("\n" + "=" * 60)
    print("✅ Risk Intelligence Engine Test Complete!")
    print("\n💡 This engine can now be integrated into your main system.")
    print("   It will provide DEEP understanding of WHY trades work/fail.")  
# Adding analyze_trade function for main interface  
  
def analyze_trade(trade, market_context):  
    \"\"\" >> risk_engine.py && echo.    Main entry point for trade analysis - combines risk assessment and pattern analysis >> risk_engine.py && echo.    >> risk_engine.py && echo.    Args: >> risk_engine.py && echo.        trade: Trade object from schemas >> risk_engine.py && echo.        market_context: MarketContext object from schemas >> risk_engine.py && echo.    >> risk_engine.py && echo.    Returns: >> risk_engine.py && echo.        dict: Combined analysis with risk score, grade, learning points, etc. >> risk_engine.py && echo.    \"\"\"  
    engine = RiskEngine()  
     
    # Get risk assessment  
    risk_result = engine.assess_risk(trade, market_context)  
     
    # Get pattern analysis  
    pattern_result = engine.analyze_patterns(trade, market_context)  
     
    # Combine results  
    combined_result = {  
        \"risk_score\": risk_result.get(\"risk_score\", 0),  
        \"risk_category\": risk_result.get(\"risk_category\", \"UNKNOWN\"),  
        \"position_size_risk\": risk_result.get(\"position_size_risk\", \"UNKNOWN\"),  
        \"patterns\": pattern_result.get(\"patterns\", []),  
        \"primary_pattern\": pattern_result.get(\"primary_pattern\", \"NONE\"),  
        \"decision_grade\": risk_result.get(\"decision_grade\", \"N/A\"),  
        \"learning_point\": risk_result.get(\"learning_point\", \"No insights\"),  
        \"recommendation\": risk_result.get(\"recommendation\", \"No recommendation\"),  
        \"behavior_insight\": risk_result.get(\"behavior_insight\", \"\")  
    }  
     
    return combined_result 

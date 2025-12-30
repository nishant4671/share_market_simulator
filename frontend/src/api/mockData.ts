// COMPLETE MOCK DATA FOR MARKET MASTERMIND - Educational Trading Simulator

export interface MockPosition {
  symbol: string;
  shares: number;
  avg_cost: number;
  current_price: number;
  market_value: number;
  pnl: number;
  pnl_percentage: number;
  sector: string;
}

export interface MockTrade {
  id: number;
  timestamp: string;
  symbol: string;
  action: 'BUY' | 'SELL';
  shares: number;
  price: number;
  risk_score: number;
  decision_grade: string;
  learning_point: string;
  patterns: string[];
}

export interface MockPortfolio {
  total_value: number;
  cash_balance: number;
  total_pnl: number;
  total_pnl_percentage: number;
  positions: MockPosition[];
}

export interface MockRiskInsights {
  overall_score: number;
  grade: string;
  warnings: string[];
  recommendations: string[];
  patterns_detected: string[];
}

// Sample portfolio data - 10 US stocks
export const mockPortfolio: MockPortfolio = {
  total_value: 125000.75,
  cash_balance: 25000.50,
  total_pnl: 15000.25,
  total_pnl_percentage: 13.62,
  positions: [
    { symbol: 'AAPL', shares: 50, avg_cost: 175.25, current_price: 182.50, market_value: 9125.00, pnl: 362.50, pnl_percentage: 4.14, sector: 'Technology' },
    { symbol: 'MSFT', shares: 30, avg_cost: 325.75, current_price: 340.25, market_value: 10207.50, pnl: 435.00, pnl_percentage: 4.45, sector: 'Technology' },
    { symbol: 'TSLA', shares: 25, avg_cost: 220.50, current_price: 235.75, market_value: 5893.75, pnl: 381.25, pnl_percentage: 6.92, sector: 'Consumer Cyclical' },
    { symbol: 'GOOGL', shares: 15, avg_cost: 135.80, current_price: 142.25, market_value: 2133.75, pnl: 96.75, pnl_percentage: 4.75, sector: 'Communication Services' },
    { symbol: 'AMZN', shares: 20, avg_cost: 175.40, current_price: 182.90, market_value: 3658.00, pnl: 150.00, pnl_percentage: 4.28, sector: 'Consumer Cyclical' },
    { symbol: 'NVDA', shares: 10, avg_cost: 450.25, current_price: 495.75, market_value: 4957.50, pnl: 455.00, pnl_percentage: 10.11, sector: 'Technology' },
    { symbol: 'META', shares: 18, avg_cost: 310.50, current_price: 325.25, market_value: 5854.50, pnl: 265.50, pnl_percentage: 4.75, sector: 'Communication Services' },
    { symbol: 'JPM', shares: 25, avg_cost: 145.75, current_price: 148.90, market_value: 3722.50, pnl: 78.75, pnl_percentage: 2.16, sector: 'Financial Services' },
    { symbol: 'JNJ', shares: 35, avg_cost: 152.25, current_price: 149.80, market_value: 5243.00, pnl: -85.75, pnl_percentage: -1.61, sector: 'Healthcare' },
    { symbol: 'XOM', shares: 40, avg_cost: 105.50, current_price: 110.25, market_value: 4410.00, pnl: 190.00, pnl_percentage: 4.50, sector: 'Energy' }
  ]
};

// Sample trades data
export const mockTrades: MockTrade[] = [
  { id: 1, timestamp: '2024-01-15T10:30:00Z', symbol: 'AAPL', action: 'BUY', shares: 10, price: 175.25, risk_score: 35, decision_grade: 'A', learning_point: 'Good entry point during dip', patterns: ['patient execution'] },
  { id: 2, timestamp: '2024-01-20T14:45:00Z', symbol: 'MSFT', action: 'BUY', shares: 5, price: 325.75, risk_score: 28, decision_grade: 'A+', learning_point: 'Strong fundamentals, bought on weakness', patterns: ['value investing'] },
  { id: 3, timestamp: '2024-02-05T11:15:00Z', symbol: 'TSLA', action: 'BUY', shares: 25, price: 220.50, risk_score: 65, decision_grade: 'B', learning_point: 'High volatility position, size appropriately', patterns: ['momentum chase'] },
  { id: 4, timestamp: '2024-02-10T09:20:00Z', symbol: 'GOOGL', action: 'BUY', shares: 15, price: 135.80, risk_score: 42, decision_grade: 'A', learning_point: 'Diversified tech exposure', patterns: ['diversification'] },
  { id: 5, timestamp: '2024-02-28T15:30:00Z', symbol: 'AAPL', action: 'SELL', shares: 5, price: 185.50, risk_score: 25, decision_grade: 'A+', learning_point: 'Took partial profits at resistance', patterns: ['profit taking'] }
];

// Risk insights
export const mockRiskInsights: MockRiskInsights = {
  overall_score: 72,
  grade: 'B+',
  warnings: ['Portfolio has 40% concentration in Technology sector', 'High volatility position in TSLA'],
  recommendations: ['Consider adding defensive stocks', 'Rebalance portfolio to reduce tech exposure'],
  patterns_detected: ['Good diversification overall', 'Patient execution on most trades']
};

// Historical data for charts
export const mockHistoricalData = Array.from({ length: 180 }, (_, i) => ({
  date: new Date(2024, 0, i + 1).toISOString().split('T')[0],
  portfolio_value: 100000 + (Math.sin(i / 30) * 20000) + (i * 150),
  daily_pnl: (Math.random() - 0.5) * 2000
}));

// Current market prices
export const mockMarketData: Record<string, number> = {
  AAPL: 182.50, MSFT: 340.25, TSLA: 235.75, GOOGL: 142.25, AMZN: 182.90,
  NVDA: 495.75, META: 325.25, JPM: 148.90, JNJ: 149.80, XOM: 110.25
};

// Helper function to check if demo mode is on
export const getIsDemoMode = () => true;

// Export MOCK_PORTFOLIO for backward compatibility
export const MOCK_PORTFOLIO = mockPortfolio;

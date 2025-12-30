// SIMPLIFIED API - For testing connection
import { mockPortfolio, mockTrades, mockRiskInsights, mockMarketData } from './mockData';

// Simulate API delay
const delay = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

export const checkHealth = async () => {
  await delay(200);
  return { status: 'healthy', message: 'Mock API is working' };
};

export const getPortfolio = async () => {
  await delay(300);
  return { data: mockPortfolio };
};

export const getTrades = async () => {
  await delay(250);
  return { data: mockTrades };
};

export const getRiskInsights = async () => {
  await delay(350);
  return { data: mockRiskInsights };
};

export const getMarketData = async (symbols: string[]) => {
  await delay(150);
  const result: Record<string, number> = {};
  symbols.forEach(symbol => {
    result[symbol] = mockMarketData[symbol] || 100.00;
  });
  return { data: result };
};

export const executeTrade = async (tradeData: any) => {
  await delay(500);
  console.log('Mock trade executed:', tradeData);
  return { 
    success: true, 
    message: 'Trade executed in demo mode',
    trade_id: Date.now()
  };
};

// Check if demo mode is active
export const getIsDemoMode = () => true;

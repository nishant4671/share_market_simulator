import { create } from 'zustand';
import { mockPortfolio, mockTrades, mockRiskInsights, mockHistoricalData, mockMarketData } from '../api/mockData';

interface AppState {
  portfolio: any | null;
  trades: any[];
  riskInsights: any | null;
  historicalData: any[];
  marketData: Record<string, number>;
  isDemoMode: boolean;
  isLoading: boolean;
  setPortfolio: (portfolio: any) => void;
  setTrades: (trades: any[]) => void;
  setRiskInsights: (insights: any) => void;
  toggleDemoMode: () => void;
  loadMockData: () => void;
  refreshData: () => void;
}

export const useAppStore = create<AppState>((set) => ({
  portfolio: mockPortfolio,
  trades: mockTrades,
  riskInsights: mockRiskInsights,
  historicalData: mockHistoricalData,
  marketData: mockMarketData,
  isDemoMode: true,
  isLoading: false,
  setPortfolio: (portfolio) => set({ portfolio }),
  setTrades: (trades) => set({ trades }),
  setRiskInsights: (insights) => set({ riskInsights: insights }),
  toggleDemoMode: () => set((state) => ({ isDemoMode: !state.isDemoMode })),
  loadMockData: () => {
    set({
      portfolio: mockPortfolio,
      trades: mockTrades,
      riskInsights: mockRiskInsights,
      historicalData: mockHistoricalData,
      marketData: mockMarketData,
      isDemoMode: true
    });
  },
  refreshData: () => {
    set({ isLoading: true });
    // Simulate API call
    setTimeout(() => {
      set({ 
        isLoading: false,
        portfolio: mockPortfolio,
        trades: mockTrades,
        riskInsights: mockRiskInsights 
      });
    }, 1000);
  },
}));

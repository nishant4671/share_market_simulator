import React, { useState, useEffect } from 'react';
import { checkHealth, getPortfolio, getRiskInsights } from '../api/marketMastermindApi';
import PortfolioPanel from './PortfolioPanel';
import TradePanel from './TradePanel';
import RiskPanel from './RiskPanel';
import { AlertCircle, CheckCircle, TrendingUp, RefreshCw } from 'lucide-react';

const Dashboard: React.FC = () => {
  const [backendStatus, setBackendStatus] = useState<'loading' | 'connected' | 'error'>('loading');
  const [portfolio, setPortfolio] = useState<any>(null);
  const [riskInsights, setRiskInsights] = useState<any>(null);
  const [isRefreshing, setIsRefreshing] = useState(false);

  const loadData = async () => { try { refreshData(); } catch (error) {
      console.error('Failed to load data:', error);
    }
  };

  const handleRefresh = async () => {
    setIsRefreshing(true);
    await loadData();
    setIsRefreshing(false);
  };

  useEffect(() => {
    const initializeDashboard = async () => {
      try {
        await checkHealth();
        setBackendStatus('connected');
        await loadData();
      } catch (error) {
        console.error('Backend connection failed:', error);
        setBackendStatus('error');
      }
    };
    
    initializeDashboard();
  }, []);

  return (
    <div className="min-h-screen bg-gray-900 text-gray-100">
      {/* Header */}
      <header className="border-b border-gray-800 bg-gray-900/95 backdrop-blur supports-[backdrop-filter]:bg-gray-900/60 sticky top-0 z-50">
        <div className="px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="p-2 bg-gradient-to-br from-blue-500 to-cyan-400 rounded-lg">
                <TrendingUp className="h-6 w-6 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold tracking-tight">Market Mastermind</h1>
                <p className="text-sm text-gray-400">Educational Trading Simulator</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-4">
              <button
                onClick={handleRefresh}
                disabled={isRefreshing}
                className="flex items-center gap-2 px-3 py-2 bg-gray-800 hover:bg-gray-700 rounded-lg transition-colors disabled:opacity-50"
              >
                <RefreshCw className={`h-4 w-4 ${isRefreshing ? 'animate-spin' : ''}`} />
                <span className="text-sm">Refresh</span>
              </button>
              
              <div className={`flex items-center space-x-2 px-3 py-2 rounded-lg ${
                backendStatus === 'connected' ? 'bg-green-900/30 text-green-400' :
                backendStatus === 'error' ? 'bg-red-900/30 text-red-400' :
                'bg-yellow-900/30 text-yellow-400'
              }`}>
                {backendStatus === 'connected' ? (
                  <CheckCircle className="h-4 w-4" />
                ) : backendStatus === 'error' ? (
                  <AlertCircle className="h-4 w-4" />
                ) : (
                  <div className="h-4 w-4 animate-spin rounded-full border-2 border-current border-t-transparent" />
                )}
                <span className="text-sm font-medium">
                  {backendStatus === 'connected' ? 'Backend Connected' :
                   backendStatus === 'error' ? 'Backend Error' :
                   'Connecting...'}
                </span>
              </div>
              
              {portfolio && (
                <div className="hidden md:block px-4 py-2 bg-gray-800 rounded-lg">
                  <div className="text-sm text-gray-400">Portfolio Value</div>
                  <div className="text-lg font-bold">
                    ${portfolio.total_value?.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </header>

      {/* Main 3-panel dashboard */}
      <main className="p-4 md:p-6">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 max-w-7xl mx-auto">
          {/* Panel 1: Portfolio */}
          <div className="lg:col-span-1">
            <PortfolioPanel portfolio={portfolio} />
          </div>
          
          {/* Panel 2: Trade Execution */}
          <div className="lg:col-span-1">
            <TradePanel onTradeExecuted={handleRefresh} />
          </div>
          
          {/* Panel 3: Risk Insights */}
          <div className="lg:col-span-1">
            <RiskPanel riskInsights={riskInsights} />
          </div>
        </div>
        
        {/* Educational Note */}
        <div className="mt-6 p-4 bg-gray-800/30 rounded-xl border border-gray-700 max-w-7xl mx-auto">
          <div className="text-center">
            <p className="text-gray-300">🎓 <span className="font-medium">Educational Focus:</span> This simulator emphasizes understanding over profit</p>
            <p className="text-sm text-gray-500 mt-1">Each trade is analyzed for risk patterns and learning opportunities</p>
          </div>
        </div>
      </main>
      
      {/* Footer */}
      <footer className="mt-8 border-t border-gray-800 py-4">
        <div className="max-w-7xl mx-auto px-6">
          <p className="text-center text-gray-500 text-sm">
            Market Mastermind v1.0 • Educational Tool • No Real Money Involved
          </p>
        </div>
      </footer>
    </div>
  );
};

export default Dashboard;


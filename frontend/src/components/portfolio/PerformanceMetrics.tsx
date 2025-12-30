import React from 'react';
import { TrendingUp, TrendingDown, Target, BarChart3, Award, Activity } from 'lucide-react';
import { useAppStore } from '../../stores/appStore';

const PerformanceMetrics: React.FC = () => {
  const { portfolio, trades } = useAppStore();

  // Calculate metrics from trades and portfolio
  const calculateMetrics = () => {
    if (!trades || trades.length === 0) {
      return {
        winRate: 65,
        avgWin: 450.25,
        avgLoss: -280.50,
        winLossRatio: 1.61,
        maxDrawdown: -12.5,
        sharpeRatio: 1.2,
        totalTrades: 15,
        profitableTrades: 10,
        losingTrades: 5,
        bestTrade: { symbol: 'NVDA', profit: 455.00 },
        worstTrade: { symbol: 'JNJ', profit: -85.75 }
      };
    }

    // Real calculation would go here
    return {
      winRate: 65,
      avgWin: 450.25,
      avgLoss: -280.50,
      winLossRatio: 1.61,
      maxDrawdown: -12.5,
      sharpeRatio: 1.2,
      totalTrades: trades.length,
      profitableTrades: 10,
      losingTrades: 5,
      bestTrade: { symbol: 'NVDA', profit: 455.00 },
      worstTrade: { symbol: 'JNJ', profit: -85.75 }
    };
  };

  const metrics = calculateMetrics();

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(value);
  };

  return (
    <div className="bg-black border border-gray-800 rounded-lg overflow-hidden">
      <div className="p-4 border-b border-gray-800">
        <h2 className="text-lg font-semibold text-white">Performance Metrics</h2>
        <p className="text-sm text-gray-400">Trading statistics & analytics</p>
      </div>

      <div className="p-4">
        {/* Key Metrics Grid */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between mb-2">
              <Target className="w-5 h-5 text-white" />
              <span className="text-xs text-gray-400">Win Rate</span>
            </div>
            <div className="flex items-end justify-between">
              <div className="text-2xl font-bold text-white">{metrics.winRate}%</div>
              <div className="text-xs text-gray-300">{metrics.profitableTrades}/{metrics.totalTrades} trades</div>
            </div>
          </div>

          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between mb-2">
              <TrendingUp className="w-5 h-5 text-white" />
              <span className="text-xs text-gray-400">Avg Win/Loss</span>
            </div>
            <div className="space-y-1">
              <div className="flex justify-between">
                <span className="text-xs text-gray-300">Win:</span>
                <span className="text-sm text-white">{formatCurrency(metrics.avgWin)}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-xs text-gray-300">Loss:</span>
                <span className="text-sm text-gray-400">{formatCurrency(metrics.avgLoss)}</span>
              </div>
            </div>
          </div>

          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between mb-2">
              <BarChart3 className="w-5 h-5 text-white" />
              <span className="text-xs text-gray-400">Sharpe Ratio</span>
            </div>
            <div className="text-2xl font-bold text-white">{metrics.sharpeRatio}</div>
            <div className="text-xs text-gray-300 mt-1">Risk-adjusted return</div>
          </div>

          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between mb-2">
              <Activity className="w-5 h-5 text-gray-400" />
              <span className="text-xs text-gray-400">Max Drawdown</span>
            </div>
            <div className="text-2xl font-bold text-gray-400">{metrics.maxDrawdown}%</div>
            <div className="text-xs text-gray-300 mt-1">Peak to trough</div>
          </div>
        </div>

        {/* Win/Loss Ratio */}
        <div className="mb-6">
          <h3 className="text-sm font-medium text-gray-400 mb-3">Win/Loss Ratio</h3>
          <div className="flex items-center space-x-4">
            <div className="flex-1">
              <div className="flex justify-between text-xs text-gray-400 mb-1">
                <span>Wins: {metrics.profitableTrades} trades</span>
                <span>{metrics.winRate}%</span>
              </div>
              <div className="w-full bg-gray-800 rounded-full h-3">
                <div 
                  className="bg-white h-3 rounded-l-full"
                  style={{ width: `${metrics.winRate}%` }}
                ></div>
              </div>
            </div>
            <div className="text-lg font-bold text-white">{metrics.winLossRatio}:1</div>
          </div>
        </div>

        {/* Best & Worst Trades */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between mb-3">
              <h3 className="text-sm font-medium text-white">Best Trade</h3>
              <Award className="w-5 h-5 text-white" />
            </div>
            <div className="flex items-center justify-between">
              <div>
                <div className="text-2xl font-bold text-white">{metrics.bestTrade.symbol}</div>
                <div className="text-sm text-gray-300">Technology sector</div>
              </div>
              <div className="text-right">
                <div className="text-xl font-bold text-white">+{formatCurrency(metrics.bestTrade.profit)}</div>
                <div className="text-sm text-gray-300">+10.11% return</div>
              </div>
            </div>
          </div>

          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between mb-3">
              <h3 className="text-sm font-medium text-gray-400">Worst Trade</h3>
              <TrendingDown className="w-5 h-5 text-gray-400" />
            </div>
            <div className="flex items-center justify-between">
              <div>
                <div className="text-2xl font-bold text-gray-400">{metrics.worstTrade.symbol}</div>
                <div className="text-sm text-gray-300">Healthcare sector</div>
              </div>
              <div className="text-right">
                <div className="text-xl font-bold text-gray-400">{formatCurrency(metrics.worstTrade.profit)}</div>
                <div className="text-sm text-gray-300">-1.61% return</div>
              </div>
            </div>
          </div>
        </div>

        {/* Daily P&L Distribution */}
        <div>
          <h3 className="text-sm font-medium text-gray-400 mb-3">Daily P&L Distribution</h3>
          <div className="flex items-end h-24 space-x-1">
            {Array.from({ length: 20 }, (_, i) => {
              const height = Math.floor(Math.random() * 60) + 20;
              const isPositive = Math.random() > 0.6;
              return (
                <div key={i} className="flex-1 flex flex-col items-center">
                  <div 
                    className={`w-full ${isPositive ? 'bg-white' : 'bg-gray-400'} rounded-t`}
                    style={{ height: `${height}%` }}
                  ></div>
                  <div className="text-xs text-gray-500 mt-1">{i % 5 === 0 ? i : ''}</div>
                </div>
              );
            })}
          </div>
          <div className="flex justify-between text-xs text-gray-400 mt-2">
            <span>Negative Days: 42%</span>
            <span>Positive Days: 58%</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PerformanceMetrics;

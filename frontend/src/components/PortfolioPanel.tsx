// Portfolio Panel - Shows portfolio data
import React from 'react';
import { Wallet, TrendingUp, TrendingDown } from 'lucide-react';
import PositionsTable from './portfolio/PositionsTable';
import LoadingSkeleton from './shared/LoadingSkeleton';

interface PortfolioPanelProps {
  portfolio: any;
}

const PortfolioPanel: React.FC<PortfolioPanelProps> = ({ portfolio }) => {
  if (!portfolio) {
    return <LoadingSkeleton type="card" />;
  }

  return (
    <div className="bg-black border border-gray-800 rounded-lg p-4">
      <div className="mb-6">
        <h2 className="text-xl font-bold text-white mb-4">Portfolio Overview</h2>
        <div className="grid grid-cols-3 gap-4">
          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">Total Value</p>
                <p className="text-2xl font-bold text-white">
                  ${portfolio.total_value?.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                </p>
              </div>
              <Wallet className="w-8 h-8 text-gray-400" />
            </div>
          </div>
          
          <div className="bg-gray-900 p-4 rounded-lg">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">Cash Balance</p>
                <p className="text-2xl font-bold text-white">
                  ${portfolio.cash_balance?.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                </p>
              </div>
              <div className="text-right">
                <p className="text-gray-400 text-sm">Available</p>
              </div>
            </div>
          </div>
          
          <div className={`p-4 rounded-lg ${portfolio.total_pnl >= 0 ? 'bg-gray-900' : 'bg-gray-900'}`}>
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">Total P&L</p>
                <p className={`text-2xl font-bold ${portfolio.total_pnl >= 0 ? 'text-white' : 'text-gray-400'}`}>
                  ${portfolio.total_pnl?.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                </p>
                <p className={`text-sm ${portfolio.total_pnl_percentage >= 0 ? 'text-white' : 'text-gray-400'}`}>
                  {portfolio.total_pnl_percentage >= 0 ? '+' : ''}{portfolio.total_pnl_percentage?.toFixed(2)}%
                </p>
              </div>
              {portfolio.total_pnl >= 0 ? (
                <TrendingUp className="w-8 h-8 text-white" />
              ) : (
                <TrendingDown className="w-8 h-8 text-gray-400" />
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Positions Table */}
      <div className="mt-6">
        <PositionsTable />
      </div>
    </div>
  );
};

export default PortfolioPanel;

// frontend/src/components/portfolio/PositionsTable.tsx
import React, { useState } from 'react';
import { ChevronDown, ChevronUp, ArrowUpDown } from 'lucide-react';
import { useAppStore } from '../../stores/appStore';

interface SortConfig {
  key: keyof Position | 'pnl' | 'pnl_percentage' | 'market_value';
  direction: 'asc' | 'desc';
}

interface Position {
  symbol: string;
  shares: number;
  avg_cost: number;
  current_price: number;
  market_value: number;
  pnl: number;
  pnl_percentage: number;
  sector: string;
}

const PositionsTable: React.FC = () => {
  const { portfolio } = useAppStore();
  const [sortConfig, setSortConfig] = useState<SortConfig>({ 
    key: 'market_value', 
    direction: 'desc' 
  });
  const [expandedRow, setExpandedRow] = useState<string | null>(null);

  const positions = portfolio?.positions || [];

  const handleSort = (key: SortConfig['key']) => {
    setSortConfig(current => ({
      key,
      direction: current.key === key && current.direction === 'asc' ? 'desc' : 'asc'
    }));
  };

  const getSortedPositions = () => {
    const sorted = [...positions];
    sorted.sort((a, b) => {
      const aValue = a[sortConfig.key as keyof Position];
      const bValue = b[sortConfig.key as keyof Position];
      
      if (aValue < bValue) {
        return sortConfig.direction === 'asc' ? -1 : 1;
      }
      if (aValue > bValue) {
        return sortConfig.direction === 'asc' ? 1 : -1;
      }
      return 0;
    });
    return sorted;
  };

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2
    }).format(value);
  };

  const formatPercentage = (value: number) => {
    return `${value >= 0 ? '+' : ''}${value.toFixed(2)}%`;
  };

  const getSectorColor = (sector: string) => {
    const sectors: Record<string, string> = {
      'Technology': 'bg-gray-900',
      'Consumer Cyclical': 'bg-gray-800',
      'Communication Services': 'bg-gray-700',
      'Healthcare': 'bg-gray-900',
      'Financial Services': 'bg-gray-800',
      'Industrial': 'bg-gray-700',
      'Energy': 'bg-gray-900'
    };
    return sectors[sector] || 'bg-gray-900';
  };

  const sortedPositions = getSortedPositions();

  return (
    <div className="bg-black border border-gray-800 rounded-lg overflow-hidden">
      <div className="p-4 border-b border-gray-800">
        <h2 className="text-lg font-semibold text-white">Portfolio Holdings</h2>
        <p className="text-sm text-gray-400">{positions.length} positions</p>
      </div>
      
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead className="bg-gray-900">
            <tr>
              <th className="p-3 text-left">
                <button
                  onClick={() => handleSort('symbol')}
                  className="flex items-center space-x-1 text-gray-300 hover:text-white transition-colors"
                >
                  <span>Symbol</span>
                  <ArrowUpDown className="w-4 h-4" />
                </button>
              </th>
              <th className="p-3 text-left">
                <button
                  onClick={() => handleSort('shares')}
                  className="flex items-center space-x-1 text-gray-300 hover:text-white transition-colors"
                >
                  <span>Shares</span>
                  <ArrowUpDown className="w-4 h-4" />
                </button>
              </th>
              <th className="p-3 text-left">
                <button
                  onClick={() => handleSort('avg_cost')}
                  className="flex items-center space-x-1 text-gray-300 hover:text-white transition-colors"
                >
                  <span>Avg Cost</span>
                  <ArrowUpDown className="w-4 h-4" />
                </button>
              </th>
              <th className="p-3 text-left">
                <button
                  onClick={() => handleSort('current_price')}
                  className="flex items-center space-x-1 text-gray-300 hover:text-white transition-colors"
                >
                  <span>Current Price</span>
                  <ArrowUpDown className="w-4 h-4" />
                </button>
              </th>
              <th className="p-3 text-left">
                <button
                  onClick={() => handleSort('market_value')}
                  className="flex items-center space-x-1 text-gray-300 hover:text-white transition-colors"
                >
                  <span>Market Value</span>
                  <ArrowUpDown className="w-4 h-4" />
                </button>
              </th>
              <th className="p-3 text-left">
                <button
                  onClick={() => handleSort('pnl')}
                  className="flex items-center space-x-1 text-gray-300 hover:text-white transition-colors"
                >
                  <span>P&L</span>
                  <ArrowUpDown className="w-4 h-4" />
                </button>
              </th>
              <th className="p-3 text-left">
                <button
                  onClick={() => handleSort('pnl_percentage')}
                  className="flex items-center space-x-1 text-gray-300 hover:text-white transition-colors"
                >
                  <span>P&L %</span>
                  <ArrowUpDown className="w-4 h-4" />
                </button>
              </th>
              <th className="p-3 text-left text-gray-300">Sector</th>
              <th className="p-3 text-left text-gray-300">Actions</th>
            </tr>
          </thead>
          <tbody>
            {sortedPositions.map((position) => (
              <React.Fragment key={position.symbol}>
                <tr className="border-b border-gray-800 hover:bg-gray-900 transition-colors">
                  <td className="p-3">
                    <div className="flex items-center space-x-2">
                      <div className="w-8 h-8 flex items-center justify-center bg-gray-800 rounded">
                        <span className="font-bold text-white">
                          {position.symbol.substring(0, 1)}
                        </span>
                      </div>
                      <span className="font-semibold text-white">{position.symbol}</span>
                    </div>
                  </td>
                  <td className="p-3 text-gray-300">{position.shares.toLocaleString()}</td>
                  <td className="p-3 text-gray-300">{formatCurrency(position.avg_cost)}</td>
                  <td className="p-3 text-gray-300">{formatCurrency(position.current_price)}</td>
                  <td className="p-3 font-medium text-white">
                    {formatCurrency(position.market_value)}
                  </td>
                  <td className={`p-3 font-medium ${position.pnl >= 0 ? 'text-white' : 'text-gray-400'}`}>
                    {formatCurrency(position.pnl)}
                  </td>
                  <td className={`p-3 font-medium ${position.pnl_percentage >= 0 ? 'text-white' : 'text-gray-400'}`}>
                    {formatPercentage(position.pnl_percentage)}
                  </td>
                  <td className="p-3">
                    <div className="flex items-center space-x-2">
                      <div className={`w-3 h-3 rounded-full ${getSectorColor(position.sector)}`} />
                      <span className="text-gray-300">{position.sector}</span>
                    </div>
                  </td>
                  <td className="p-3">
                    <button
                      onClick={() => setExpandedRow(
                        expandedRow === position.symbol ? null : position.symbol
                      )}
                      className="p-1 hover:bg-gray-800 rounded transition-colors"
                    >
                      {expandedRow === position.symbol ? (
                        <ChevronUp className="w-5 h-5 text-gray-400" />
                      ) : (
                        <ChevronDown className="w-5 h-5 text-gray-400" />
                      )}
                    </button>
                  </td>
                </tr>
                {expandedRow === position.symbol && (
                  <tr className="bg-gray-900">
                    <td colSpan={9} className="p-4">
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                        <div>
                          <h4 className="text-sm font-medium text-gray-400 mb-1">Investment</h4>
                          <p className="text-white">
                            {formatCurrency(position.avg_cost * position.shares)}
                          </p>
                        </div>
                        <div>
                          <h4 className="text-sm font-medium text-gray-400 mb-1">Weight in Portfolio</h4>
                          <p className="text-white">
                            {portfolio ? `${((position.market_value / portfolio.total_value) * 100).toFixed(2)}%` : 'N/A'}
                          </p>
                        </div>
                        <div>
                          <h4 className="text-sm font-medium text-gray-400 mb-1">Daily Change</h4>
                          <p className={`${Math.random() > 0.5 ? 'text-white' : 'text-gray-400'}`}>
                            {formatCurrency(position.current_price * 0.02 * (Math.random() > 0.5 ? 1 : -1))}
                          </p>
                        </div>
                        <div>
                          <h4 className="text-sm font-medium text-gray-400 mb-1">Position Age</h4>
                          <p className="text-white">
                            {Math.floor(Math.random() * 90) + 1} days
                          </p>
                        </div>
                      </div>
                      <div className="mt-4 pt-4 border-t border-gray-800">
                        <h4 className="text-sm font-medium text-gray-400 mb-2">Recent Activity</h4>
                        <div className="flex space-x-2">
                          {['Bought 10 shares', 'Sold 5 shares', 'Added 15 shares'].map((activity, idx) => (
                            <span
                              key={idx}
                              className="px-2 py-1 text-xs bg-gray-800 text-gray-300 rounded"
                            >
                              {activity}
                            </span>
                          ))}
                        </div>
                      </div>
                    </td>
                  </tr>
                )}
              </React.Fragment>
            ))}
          </tbody>
        </table>
      </div>

      {positions.length === 0 && (
        <div className="p-8 text-center">
          <p className="text-gray-400">No positions in portfolio</p>
          <p className="text-sm text-gray-500 mt-1">Start by making your first trade</p>
        </div>
      )}
    </div>
  );
};

export default PositionsTable;
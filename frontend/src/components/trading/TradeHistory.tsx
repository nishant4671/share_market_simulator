import React, { useState } from 'react';
import { ChevronDown, Download, Filter, Calendar, TrendingUp, TrendingDown } from 'lucide-react';
import { useAppStore } from '../../stores/appStore';

interface Trade {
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

const TradeHistory: React.FC = () => {
  const { trades } = useAppStore();
  const [expandedTrade, setExpandedTrade] = useState<number | null>(null);
  const [filters, setFilters] = useState({
    symbol: '',
    action: '',
    riskLevel: '',
    dateFrom: '',
    dateTo: '',
  });
  const [currentPage, setCurrentPage] = useState(1);
  const tradesPerPage = 20;

  // Filter trades based on filters
  const filteredTrades = trades.filter((trade: Trade) => {
    const tradeDate = new Date(trade.timestamp).toISOString().split('T')[0];
    return (
      (filters.symbol === '' || trade.symbol.toLowerCase().includes(filters.symbol.toLowerCase())) &&
      (filters.action === '' || trade.action === filters.action) &&
      (filters.riskLevel === '' || 
        (filters.riskLevel === 'low' && trade.risk_score <= 30) ||
        (filters.riskLevel === 'medium' && trade.risk_score > 30 && trade.risk_score <= 70) ||
        (filters.riskLevel === 'high' && trade.risk_score > 70)
      ) &&
      (filters.dateFrom === '' || tradeDate >= filters.dateFrom) &&
      (filters.dateTo === '' || tradeDate <= filters.dateTo)
    );
  });

  // Pagination
  const indexOfLastTrade = currentPage * tradesPerPage;
  const indexOfFirstTrade = indexOfLastTrade - tradesPerPage;
  const currentTrades = filteredTrades.slice(indexOfFirstTrade, indexOfLastTrade);
  const totalPages = Math.ceil(filteredTrades.length / tradesPerPage);

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
    });
  };

  const formatTime = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleTimeString('en-US', {
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(value);
  };

  const getRiskColor = (score: number) => {
    if (score <= 30) return 'text-white';
    if (score <= 70) return 'text-gray-300';
    return 'text-gray-400';
  };

  const getGradeColor = (grade: string) => {
    switch (grade) {
      case 'A+': return 'text-white';
      case 'A': return 'text-white';
      case 'B': return 'text-gray-300';
      case 'C': return 'text-gray-400';
      case 'D': return 'text-gray-500';
      default: return 'text-gray-300';
    }
  };

  const handleExportCSV = () => {
    const headers = ['Date', 'Time', 'Symbol', 'Action', 'Shares', 'Price', 'Total', 'Risk Score', 'Grade', 'Learning Point', 'Patterns'];
    const csvData = filteredTrades.map((trade: Trade) => [
      formatDate(trade.timestamp),
      formatTime(trade.timestamp),
      trade.symbol,
      trade.action,
      trade.shares,
      trade.price,
      trade.shares * trade.price,
      trade.risk_score,
      trade.decision_grade,
      `"${trade.learning_point}"`,
      `"${trade.patterns.join(', ')}"`
    ]);

    const csvContent = [
      headers.join(','),
      ...csvData.map(row => row.join(',')),
    ].join('\n');

    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `trade-history-${new Date().toISOString().split('T')[0]}.csv`;
    a.click();
    window.URL.revokeObjectURL(url);
  };

  const clearFilters = () => {
    setFilters({
      symbol: '',
      action: '',
      riskLevel: '',
      dateFrom: '',
      dateTo: '',
    });
    setCurrentPage(1);
  };

  return (
    <div className="bg-black border border-gray-800 rounded-lg overflow-hidden">
      <div className="p-4 border-b border-gray-800 flex justify-between items-center">
        <div>
          <h2 className="text-lg font-semibold text-white">Trade History</h2>
          <p className="text-sm text-gray-400">{filteredTrades.length} trades • Page {currentPage} of {totalPages}</p>
        </div>
        <button
          onClick={handleExportCSV}
          className="flex items-center space-x-2 px-4 py-2 bg-gray-800 hover:bg-gray-700 rounded-lg transition"
        >
          <Download className="w-4 h-4" />
          <span>Export CSV</span>
        </button>
      </div>

      {/* Filters */}
      <div className="p-4 border-b border-gray-800 bg-gray-900">
        <div className="flex items-center justify-between mb-3">
          <div className="flex items-center space-x-2">
            <Filter className="w-4 h-4 text-gray-400" />
            <span className="text-sm text-gray-400">Filters</span>
          </div>
          <button
            onClick={clearFilters}
            className="text-sm text-gray-400 hover:text-white"
          >
            Clear All
          </button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
          <div>
            <label className="block text-sm text-gray-400 mb-1">Symbol</label>
            <input
              type="text"
              value={filters.symbol}
              onChange={(e) => { setFilters({ ...filters, symbol: e.target.value }); setCurrentPage(1); }}
              className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2 text-white text-sm"
              placeholder="AAPL, TSLA, etc."
            />
          </div>
          <div>
            <label className="block text-sm text-gray-400 mb-1">Action</label>
            <select
              value={filters.action}
              onChange={(e) => { setFilters({ ...filters, action: e.target.value }); setCurrentPage(1); }}
              className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2 text-white text-sm"
            >
              <option value="">All Actions</option>
              <option value="BUY">BUY</option>
              <option value="SELL">SELL</option>
            </select>
          </div>
          <div>
            <label className="block text-sm text-gray-400 mb-1">Risk Level</label>
            <select
              value={filters.riskLevel}
              onChange={(e) => { setFilters({ ...filters, riskLevel: e.target.value }); setCurrentPage(1); }}
              className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2 text-white text-sm"
            >
              <option value="">All Risk Levels</option>
              <option value="low">Low (0-30)</option>
              <option value="medium">Medium (31-70)</option>
              <option value="high">High (71-100)</option>
            </select>
          </div>
          <div>
            <label className="block text-sm text-gray-400 mb-1">From Date</label>
            <div className="relative">
              <Calendar className="absolute left-3 top-2.5 w-4 h-4 text-gray-500" />
              <input
                type="date"
                value={filters.dateFrom}
                onChange={(e) => { setFilters({ ...filters, dateFrom: e.target.value }); setCurrentPage(1); }}
                className="w-full bg-gray-800 border border-gray-700 rounded px-10 py-2 text-white text-sm"
              />
            </div>
          </div>
          <div>
            <label className="block text-sm text-gray-400 mb-1">To Date</label>
            <div className="relative">
              <Calendar className="absolute left-3 top-2.5 w-4 h-4 text-gray-500" />
              <input
                type="date"
                value={filters.dateTo}
                onChange={(e) => { setFilters({ ...filters, dateTo: e.target.value }); setCurrentPage(1); }}
                className="w-full bg-gray-800 border border-gray-700 rounded px-10 py-2 text-white text-sm"
              />
            </div>
          </div>
        </div>
      </div>

      {/* Table */}
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead className="bg-gray-900">
            <tr>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Date & Time</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Symbol</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Action</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Shares</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Price</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Total</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Risk Score</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Grade</th>
              <th className="p-3 text-left text-gray-300 text-sm font-medium">Details</th>
            </tr>
          </thead>
          <tbody>
            {currentTrades.map((trade: Trade) => (
              <React.Fragment key={trade.id}>
                <tr className="border-b border-gray-800 hover:bg-gray-900 transition-colors">
                  <td className="p-3">
                    <div className="text-gray-300 text-sm">{formatDate(trade.timestamp)}</div>
                    <div className="text-gray-500 text-xs">{formatTime(trade.timestamp)}</div>
                  </td>
                  <td className="p-3">
                    <div className="font-medium text-white text-sm">{trade.symbol}</div>
                  </td>
                  <td className="p-3">
                    <div className={`flex items-center space-x-1 ${trade.action === 'BUY' ? 'text-white' : 'text-gray-400'}`}>
                      {trade.action === 'BUY' ? (
                        <TrendingUp className="w-4 h-4" />
                      ) : (
                        <TrendingDown className="w-4 h-4" />
                      )}
                      <span className="text-sm font-medium">{trade.action}</span>
                    </div>
                  </td>
                  <td className="p-3 text-gray-300 text-sm">{trade.shares.toLocaleString()}</td>
                  <td className="p-3 text-gray-300 text-sm">{formatCurrency(trade.price)}</td>
                  <td className="p-3 text-white text-sm font-medium">{formatCurrency(trade.shares * trade.price)}</td>
                  <td className="p-3">
                    <div className="flex items-center space-x-2">
                      <div className="w-16 bg-gray-800 rounded-full h-2">
                        <div 
                          className={`h-2 rounded-full ${trade.risk_score <= 30 ? 'bg-white' : trade.risk_score <= 70 ? 'bg-gray-300' : 'bg-gray-400'}`}
                          style={{ width: `${trade.risk_score}%` }}
                        />
                      </div>
                      <span className={`text-sm ${getRiskColor(trade.risk_score)}`}>
                        {trade.risk_score}
                      </span>
                    </div>
                  </td>
                  <td className="p-3">
                    <span className={`text-sm font-bold ${getGradeColor(trade.decision_grade)}`}>
                      {trade.decision_grade}
                    </span>
                  </td>
                  <td className="p-3">
                    <button
                      onClick={() => setExpandedTrade(expandedTrade === trade.id ? null : trade.id)}
                      className="p-1 hover:bg-gray-800 rounded transition-colors"
                    >
                      <ChevronDown className={`w-5 h-5 text-gray-400 transition-transform ${expandedTrade === trade.id ? 'rotate-180' : ''}`} />
                    </button>
                  </td>
                </tr>
                {expandedTrade === trade.id && (
                  <tr className="bg-gray-900">
                    <td colSpan={9} className="p-4">
                      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        <div>
                          <h4 className="text-sm font-medium text-gray-400 mb-2">Learning Point</h4>
                          <p className="text-white text-sm leading-relaxed">{trade.learning_point}</p>
                        </div>
                        <div>
                          <h4 className="text-sm font-medium text-gray-400 mb-2">Patterns Detected</h4>
                          <div className="flex flex-wrap gap-2">
                            {trade.patterns.map((pattern, index) => (
                              <span key={index} className="px-3 py-1 bg-gray-800 text-gray-300 rounded-full text-xs">
                                {pattern}
                              </span>
                            ))}
                          </div>
                          <div className="mt-4">
                            <h4 className="text-sm font-medium text-gray-400 mb-2">Educational Insights</h4>
                            <ul className="text-sm text-gray-300 space-y-1">
                              <li>• Risk score: {trade.risk_score}/100</li>
                              <li>• Decision grade: {trade.decision_grade}</li>
                              <li>• Trade value: {formatCurrency(trade.shares * trade.price)}</li>
                            </ul>
                          </div>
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

      {/* Pagination */}
      {filteredTrades.length > tradesPerPage && (
        <div className="p-4 border-t border-gray-800 flex justify-between items-center">
          <div className="text-gray-400 text-sm">
            Showing {indexOfFirstTrade + 1}-{Math.min(indexOfLastTrade, filteredTrades.length)} of {filteredTrades.length} trades
          </div>
          <div className="flex space-x-2">
            <button
              onClick={() => setCurrentPage(prev => Math.max(prev - 1, 1))}
              disabled={currentPage === 1}
              className="px-3 py-1 bg-gray-800 hover:bg-gray-700 rounded disabled:opacity-50 disabled:cursor-not-allowed text-sm"
            >
              Previous
            </button>
            {Array.from({ length: Math.min(5, totalPages) }, (_, i) => {
              let pageNum;
              if (totalPages <= 5) {
                pageNum = i + 1;
              } else if (currentPage <= 3) {
                pageNum = i + 1;
              } else if (currentPage >= totalPages - 2) {
                pageNum = totalPages - 4 + i;
              } else {
                pageNum = currentPage - 2 + i;
              }
              
              return (
                <button
                  key={i}
                  onClick={() => setCurrentPage(pageNum)}
                  className={`px-3 py-1 rounded text-sm ${currentPage === pageNum ? 'bg-white text-black' : 'bg-gray-800 text-white hover:bg-gray-700'}`}
                >
                  {pageNum}
                </button>
              );
            })}
            <button
              onClick={() => setCurrentPage(prev => Math.min(prev + 1, totalPages))}
              disabled={currentPage === totalPages}
              className="px-3 py-1 bg-gray-800 hover:bg-gray-700 rounded disabled:opacity-50 disabled:cursor-not-allowed text-sm"
            >
              Next
            </button>
          </div>
        </div>
      )}

      {filteredTrades.length === 0 && (
        <div className="p-8 text-center">
          <p className="text-gray-400">No trades found matching the filters</p>
          <p className="text-sm text-gray-500 mt-1">Try adjusting your filter criteria</p>
        </div>
      )}
    </div>
  );
};

export default TradeHistory;

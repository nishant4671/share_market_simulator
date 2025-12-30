import React, { useState, useEffect } from 'react';
import { Search, TrendingUp, TrendingDown, DollarSign, BarChart3 } from 'lucide-react';

interface StockSuggestion {
  symbol: string;
  name: string;
  price: number;
  change: number;
  changePercent: number;
  volume: string;
  sector: string;
}

const SymbolSearch: React.FC<{
  onSelect: (symbol: string) => void;
  className?: string;
}> = ({ onSelect, className = '' }) => {
  const [query, setQuery] = useState('');
  const [suggestions, setSuggestions] = useState<StockSuggestion[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [showSuggestions, setShowSuggestions] = useState(false);

  // Mock stock data
  const stockDatabase: StockSuggestion[] = [
    { symbol: 'AAPL', name: 'Apple Inc.', price: 182.50, change: 2.25, changePercent: 1.25, volume: '45.2M', sector: 'Technology' },
    { symbol: 'MSFT', name: 'Microsoft Corp.', price: 340.25, change: -1.75, changePercent: -0.51, volume: '28.7M', sector: 'Technology' },
    { symbol: 'TSLA', name: 'Tesla Inc.', price: 235.75, change: 8.25, changePercent: 3.63, volume: '112.5M', sector: 'Consumer Cyclical' },
    { symbol: 'GOOGL', name: 'Alphabet Inc.', price: 142.25, change: 0.85, changePercent: 0.60, volume: '18.9M', sector: 'Communication Services' },
    { symbol: 'AMZN', name: 'Amazon.com Inc.', price: 182.90, change: 3.10, changePercent: 1.72, volume: '32.4M', sector: 'Consumer Cyclical' },
    { symbol: 'NVDA', name: 'NVIDIA Corp.', price: 495.75, change: 12.50, changePercent: 2.58, volume: '48.3M', sector: 'Technology' },
    { symbol: 'META', name: 'Meta Platforms Inc.', price: 325.25, change: -2.75, changePercent: -0.84, volume: '22.1M', sector: 'Communication Services' },
    { symbol: 'JPM', name: 'JPMorgan Chase & Co.', price: 148.90, change: 0.90, changePercent: 0.61, volume: '15.8M', sector: 'Financial Services' },
    { symbol: 'JNJ', name: 'Johnson & Johnson', price: 149.80, change: -0.45, changePercent: -0.30, volume: '12.3M', sector: 'Healthcare' },
    { symbol: 'XOM', name: 'Exxon Mobil Corp.', price: 110.25, change: 1.25, changePercent: 1.15, volume: '24.6M', sector: 'Energy' },
    { symbol: 'BRK.B', name: 'Berkshire Hathaway Inc.', price: 362.50, change: 2.75, changePercent: 0.76, volume: '8.4M', sector: 'Financial Services' },
    { symbol: 'V', name: 'Visa Inc.', price: 275.80, change: 1.20, changePercent: 0.44, volume: '9.7M', sector: 'Financial Services' },
    { symbol: 'WMT', name: 'Walmart Inc.', price: 165.40, change: -0.80, changePercent: -0.48, volume: '14.2M', sector: 'Consumer Defensive' },
    { symbol: 'PG', name: 'Procter & Gamble Co.', price: 158.25, change: 0.65, changePercent: 0.41, volume: '11.8M', sector: 'Consumer Defensive' },
    { symbol: 'MA', name: 'Mastercard Inc.', price: 445.60, change: 3.40, changePercent: 0.77, volume: '6.9M', sector: 'Financial Services' },
  ];

  useEffect(() => {
    if (query.length < 1) {
      setSuggestions([]);
      return;
    }

    setIsLoading(true);
    
    // Simulate API delay
    const timer = setTimeout(() => {
      const filtered = stockDatabase.filter(
        (stock) =>
          stock.symbol.toLowerCase().includes(query.toLowerCase()) ||
          stock.name.toLowerCase().includes(query.toLowerCase())
      ).slice(0, 8);
      
      setSuggestions(filtered);
      setIsLoading(false);
    }, 150);

    return () => clearTimeout(timer);
  }, [query]);

  const handleSelect = (symbol: string) => {
    onSelect(symbol);
    setQuery(symbol);
    setShowSuggestions(false);
  };

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(value);
  };

  return (
    <div className={`relative ${className}`}>
      <div className="relative">
        <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
        <input
          type="text"
          value={query}
          onChange={(e) => {
            setQuery(e.target.value);
            setShowSuggestions(true);
          }}
          onFocus={() => setShowSuggestions(true)}
          placeholder="Search stocks (AAPL, TSLA, MSFT...)"
          className="w-full bg-gray-900 border border-gray-700 rounded-lg pl-10 pr-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:border-gray-500"
        />
      </div>

      {showSuggestions && suggestions.length > 0 && (
        <div className="absolute top-full left-0 right-0 mt-1 bg-black border border-gray-800 rounded-lg shadow-lg z-50 max-h-96 overflow-y-auto">
          <div className="p-2">
            {suggestions.map((stock) => (
              <button
                key={stock.symbol}
                onClick={() => handleSelect(stock.symbol)}
                className="w-full p-3 hover:bg-gray-900 rounded-lg text-left transition-colors"
              >
                <div className="flex items-center justify-between">
                  <div className="flex-1">
                    <div className="flex items-center space-x-2">
                      <div className="w-8 h-8 flex items-center justify-center bg-gray-800 rounded">
                        <span className="font-bold text-white">{stock.symbol.substring(0, 1)}</span>
                      </div>
                      <div>
                        <div className="font-semibold text-white">{stock.symbol}</div>
                        <div className="text-xs text-gray-400 truncate">{stock.name}</div>
                      </div>
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="font-medium text-white">{formatCurrency(stock.price)}</div>
                    <div className={`flex items-center justify-end text-xs ${stock.change >= 0 ? 'text-white' : 'text-gray-400'}`}>
                      {stock.change >= 0 ? (
                        <TrendingUp className="w-3 h-3 mr-1" />
                      ) : (
                        <TrendingDown className="w-3 h-3 mr-1" />
                      )}
                      {stock.change >= 0 ? '+' : ''}{stock.changePercent.toFixed(2)}%
                    </div>
                  </div>
                </div>
                <div className="flex items-center justify-between mt-2 text-xs text-gray-400">
                  <div className="flex items-center space-x-2">
                    <BarChart3 className="w-3 h-3" />
                    <span>{stock.sector}</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <DollarSign className="w-3 h-3" />
                    <span>{stock.volume}</span>
                  </div>
                </div>
              </button>
            ))}
          </div>
        </div>
      )}

      {showSuggestions && query.length > 0 && suggestions.length === 0 && !isLoading && (
        <div className="absolute top-full left-0 right-0 mt-1 bg-black border border-gray-800 rounded-lg shadow-lg z-50 p-4">
          <p className="text-gray-400 text-center">No stocks found for "{query}"</p>
        </div>
      )}

      {/* Click outside to close */}
      {showSuggestions && (
        <div 
          className="fixed inset-0 z-40" 
          onClick={() => setShowSuggestions(false)}
        />
      )}
    </div>
  );
};

export default SymbolSearch;

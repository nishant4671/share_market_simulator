// Trade Panel with Tabs for Execution and History
import React, { useState } from 'react';
import SymbolSearch from './shared/SymbolSearch';
import { ArrowUpCircle, ArrowDownCircle, History, Zap } from 'lucide-react';
import TradeHistory from './trading/TradeHistory';
import { useAppStore } from '../stores/appStore';

const TradePanel: React.FC = () => {
  const { marketData } = useAppStore();
  const [activeTab, setActiveTab] = useState<'execute' | 'history'>('execute');
  const [symbol, setSymbol] = useState('');
  const [shares, setShares] = useState('');
  const [action, setAction] = useState<'BUY' | 'SELL'>('BUY');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!symbol || !shares || parseInt(shares) <= 0) {
      alert('Please enter valid symbol and share count');
      return;
    }

    const tradeData = {
      symbol: symbol.toUpperCase(),
      action,
      shares: parseInt(shares),
      price: marketData[symbol.toUpperCase()] || 100.00,
      timestamp: new Date().toISOString()
    };

    console.log('Trade executed:', tradeData);
    alert(`DEMO: ${action} ${shares} shares of ${symbol.toUpperCase()} at $${tradeData.price}`);
    
    // Reset form
    setSymbol('');
    setShares('');
  };

  const suggestedSymbols = ['AAPL', 'MSFT', 'TSLA', 'GOOGL', 'AMZN', 'NVDA', 'META', 'JPM'];

  return (
    <div className="bg-black border border-gray-800 rounded-lg overflow-hidden h-full">
      {/* Tabs */}
      <div className="flex border-b border-gray-800">
        <button
          onClick={() => setActiveTab('execute')}
          className={`flex-1 py-3 text-sm font-medium flex items-center justify-center space-x-2 ${activeTab === 'execute' ? 'bg-gray-900 text-white' : 'text-gray-400 hover:text-white'}`}
        >
          <Zap className="w-4 h-4" />
          <span>Execute Trade</span>
        </button>
        <button
          onClick={() => setActiveTab('history')}
          className={`flex-1 py-3 text-sm font-medium flex items-center justify-center space-x-2 ${activeTab === 'history' ? 'bg-gray-900 text-white' : 'text-gray-400 hover:text-white'}`}
        >
          <History className="w-4 h-4" />
          <span>Trade History</span>
        </button>
      </div>

      {/* Tab Content */}
      <div className="p-4">
        {activeTab === 'execute' ? (
          <div>
            <h2 className="text-lg font-semibold text-white mb-4">Execute Trade</h2>
            
            {/* Suggested Symbols */}
            <div className="mb-4">
              <p className="text-sm text-gray-400 mb-2">Quick Select:</p>
              <div className="flex flex-wrap gap-2">
                {suggestedSymbols.map((sym) => (
                  <button
                    key={sym}
                    type="button"
                    onClick={() => setSymbol(sym)}
                    className="px-3 py-1 bg-gray-800 hover:bg-gray-700 text-gray-300 rounded text-sm"
                  >
                    {sym}
                  </button>
                ))}
              </div>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-sm text-gray-400 mb-1">Symbol</label>
                <SymbolSearch onSelect={setSymbol} />
              </div>
              <div>
                <label className="block text-sm text-gray-400 mb-1">Shares</label>
                <input
                  type="number"
                  value={shares}
                  onChange={(e) => setShares(e.target.value)}
                  className="w-full bg-gray-900 border border-gray-700 rounded px-3 py-2 text-white"
                  placeholder="Enter number of shares"
                  min="1"
                  required
                />
              </div>
              <div>
                <label className="block text-sm text-gray-400 mb-2">Action</label>
                <div className="flex space-x-2">
                  <button
                    type="button"
                    onClick={() => setAction('BUY')}
                    className={`flex-1 py-3 rounded flex items-center justify-center space-x-2 ${action === 'BUY' ? 'bg-white text-black' : 'bg-gray-800 text-white'}`}
                  >
                    <ArrowUpCircle className="w-5 h-5" />
                    <span className="font-medium">BUY</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => setAction('SELL')}
                    className={`flex-1 py-3 rounded flex items-center justify-center space-x-2 ${action === 'SELL' ? 'bg-gray-400 text-black' : 'bg-gray-800 text-gray-400'}`}
                  >
                    <ArrowDownCircle className="w-5 h-5" />
                    <span className="font-medium">SELL</span>
                  </button>
                </div>
              </div>
              
              {/* Trade Summary */}
              {symbol && shares && parseInt(shares) > 0 && (
                <div className="p-3 bg-gray-900 rounded border border-gray-800">
                  <h4 className="text-sm font-medium text-gray-400 mb-2">Trade Summary</h4>
                  <div className="space-y-1 text-sm">
                    <div className="flex justify-between">
                      <span className="text-gray-300">Symbol:</span>
                      <span className="text-white font-medium">{symbol}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-300">Action:</span>
                      <span className={action === 'BUY' ? 'text-white' : 'text-gray-400'}>{action}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-300">Shares:</span>
                      <span className="text-white">{parseInt(shares).toLocaleString()}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-300">Estimated Price:</span>
                      <span className="text-white">${marketData[symbol]?.toFixed(2) || '100.00'}</span>
                    </div>
                    <div className="flex justify-between pt-2 border-t border-gray-800">
                      <span className="text-gray-300">Estimated Cost:</span>
                      <span className="text-white font-bold">
                        ${((marketData[symbol] || 100.00) * parseInt(shares)).toFixed(2)}
                      </span>
                    </div>
                  </div>
                </div>
              )}

              <button
                type="submit"
                className="w-full py-3 bg-gray-800 hover:bg-gray-700 text-white rounded transition font-medium"
              >
                Execute {action}
              </button>
            </form>
          </div>
        ) : (
          <div className="h-[500px] overflow-y-auto">
            <TradeHistory />
          </div>
        )}
      </div>
    </div>
  );
};

export default TradePanel;


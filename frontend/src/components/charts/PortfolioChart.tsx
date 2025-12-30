// Simple portfolio chart component
import React from 'react';

const PortfolioChart: React.FC = () => {
  return (
    <div className="bg-gray-900 p-4 rounded-lg mb-6">
      <h3 className="text-lg font-semibold text-white mb-4">Portfolio Value Trend</h3>
      <div className="h-64 flex items-center justify-center border border-gray-800 rounded">
        <div className="text-center">
          <div className="text-3xl font-bold text-white mb-2">$125,000</div>
          <div className="text-green-400">+13.6% overall</div>
          <div className="text-gray-400 text-sm mt-4">[Chart visualization would appear here]</div>
          <div className="text-xs text-gray-500 mt-2">Using mock data for demonstration</div>
        </div>
      </div>
    </div>
  );
};

export default PortfolioChart;

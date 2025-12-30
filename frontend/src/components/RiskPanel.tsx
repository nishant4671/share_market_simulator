// Risk Insights Panel - Shows detailed risk analysis
import React from 'react';
import { Shield, AlertTriangle, Lightbulb, TrendingUp, TrendingDown } from 'lucide-react';
import { useAppStore } from '../stores/appStore';

const RiskPanel: React.FC = () => {
  const { riskInsights } = useAppStore();

  if (!riskInsights) {
    return (
      <div className="bg-black border border-gray-800 rounded-lg p-4">
        <div className="animate-pulse space-y-3">
          <div className="h-6 bg-gray-800 rounded w-32"></div>
          <div className="h-4 bg-gray-800 rounded w-48"></div>
          <div className="space-y-2">
            <div className="h-3 bg-gray-800 rounded"></div>
            <div className="h-3 bg-gray-800 rounded w-5/6"></div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-black border border-gray-800 rounded-lg p-4">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-lg font-semibold text-white">Risk Analysis</h2>
        <div className="flex items-center space-x-1">
          <Shield className="w-5 h-5 text-gray-400" />
          <span className="text-sm text-gray-400">Detailed</span>
        </div>
      </div>

      {/* Risk Score Summary */}
      <div className="mb-6">
        <div className="flex items-center justify-between mb-3">
          <span className="text-sm text-gray-400">Overall Risk Grade</span>
          <div className="flex items-center space-x-2">
            <div className="w-16 h-8 flex items-center justify-center bg-gray-800 rounded">
              <span className="text-lg font-bold text-white">{riskInsights.grade}</span>
            </div>
            <span className="text-sm text-gray-300">{riskInsights.overall_score}/100</span>
          </div>
        </div>
      </div>

      {/* Warnings */}
      <div className="mb-6">
        <div className="flex items-center space-x-2 mb-3">
          <AlertTriangle className="w-5 h-5 text-gray-400" />
          <h3 className="text-sm font-medium text-gray-400">Risk Warnings</h3>
        </div>
        <ul className="space-y-2">
          {riskInsights.warnings.map((warning: string, index: number) => (
            <li key={index} className="flex items-start space-x-2">
              <div className="w-1.5 h-1.5 bg-gray-400 rounded-full mt-1.5"></div>
              <span className="text-sm text-gray-300 flex-1">{warning}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Recommendations */}
      <div className="mb-6">
        <div className="flex items-center space-x-2 mb-3">
          <Lightbulb className="w-5 h-5 text-white" />
          <h3 className="text-sm font-medium text-white">Recommendations</h3>
        </div>
        <ul className="space-y-2">
          {riskInsights.recommendations.map((rec: string, index: number) => (
            <li key={index} className="flex items-start space-x-2">
              <div className="w-1.5 h-1.5 bg-white rounded-full mt-1.5"></div>
              <span className="text-sm text-white flex-1">{rec}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Patterns Detected */}
      <div>
        <h3 className="text-sm font-medium text-gray-400 mb-3">Trading Patterns</h3>
        <div className="flex flex-wrap gap-2">
          {riskInsights.patterns_detected.map((pattern: string, index: number) => (
            <span
              key={index}
              className="px-3 py-1 bg-gray-800 text-gray-300 rounded-full text-xs"
            >
              {pattern}
            </span>
          ))}
        </div>
      </div>
    </div>
  );
};

export default RiskPanel;

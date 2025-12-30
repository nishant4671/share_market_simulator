import React from 'react';
import { AlertTriangle, Shield, TrendingUp, TrendingDown, Activity } from 'lucide-react';
import { useAppStore } from '../../stores/appStore';

interface RiskDimension {
  name: string;
  score: number;
  description: string;
}

const RiskGauge: React.FC = () => {
  const { riskInsights } = useAppStore();
  
  const overallScore = riskInsights?.overall_score || 72;
  
  // Risk dimensions data
  const riskDimensions: RiskDimension[] = [
    { name: 'Concentration', score: 65, description: 'Portfolio concentration in Tech sector' },
    { name: 'Volatility', score: 58, description: 'Moderate exposure to high-volatility stocks' },
    { name: 'Liquidity', score: 85, description: 'Good cash position and liquid holdings' },
    { name: 'Diversification', score: 70, description: 'Adequate sector diversification' },
    { name: 'Trend Alignment', score: 68, description: 'Positions aligned with market trends' }
  ];

  const getRiskLevel = (score: number) => {
    if (score <= 30) return { level: 'Low', color: 'text-white', bgColor: 'bg-green-500', ringColor: 'ring-green-500' };
    if (score <= 70) return { level: 'Medium', color: 'text-gray-300', bgColor: 'bg-yellow-500', ringColor: 'ring-yellow-500' };
    return { level: 'High', color: 'text-gray-400', bgColor: 'bg-red-500', ringColor: 'ring-red-500' };
  };

  const riskLevel = getRiskLevel(overallScore);

  // Calculate angle for gauge needle (0-180 degrees, where 0 is left, 90 is top, 180 is right)
  const needleAngle = (overallScore / 100) * 180;

  return (
    <div className="bg-black border border-gray-800 rounded-lg p-6">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-lg font-semibold text-white">Risk Assessment</h2>
        <div className="flex items-center space-x-2">
          <Shield className={`w-5 h-5 ${riskLevel.color}`} />
          <span className={`text-sm font-medium ${riskLevel.color}`}>{riskLevel.level} Risk</span>
        </div>
      </div>

      {/* Main Risk Gauge */}
      <div className="relative mb-8">
        <div className="flex justify-center">
          <div className="relative w-64 h-32">
            {/* Gauge Background */}
            <div className="absolute w-full h-full">
              {/* Gauge arc */}
              <div className="absolute w-full h-full border-8 border-gray-800 rounded-tl-full rounded-tr-full border-b-0"></div>
              
              {/* Colored segments */}
              <div className="absolute w-full h-full">
                <div className="absolute left-0 w-1/2 h-full overflow-hidden">
                  <div className="w-full h-full border-8 border-white rounded-tl-full border-b-0 border-r-0" 
                       style={{ clipPath: 'inset(0 0 50% 0)' }}></div>
                </div>
                <div className="absolute right-0 w-1/2 h-full overflow-hidden">
                  <div className="w-full h-full border-8 border-gray-400 rounded-tr-full border-b-0 border-l-0"
                       style={{ clipPath: 'inset(0 0 50% 0)' }}></div>
                </div>
              </div>
              
              {/* Risk markers */}
              <div className="absolute bottom-0 left-0 right-0 flex justify-between px-2">
                <span className="text-xs text-white">0</span>
                <span className="text-xs text-gray-300">50</span>
                <span className="text-xs text-gray-400">100</span>
              </div>
              
              {/* Needle */}
              <div className="absolute bottom-0 left-1/2 transform -translate-x-1/2">
                <div 
                  className="w-1 h-24 bg-white origin-bottom"
                  style={{ transform: `rotate(${needleAngle - 90}deg)` }}
                ></div>
                <div className="w-4 h-4 bg-white rounded-full -mt-2"></div>
              </div>
              
              {/* Current score */}
              <div className="absolute -bottom-8 left-1/2 transform -translate-x-1/2 text-center">
                <div className="text-3xl font-bold text-white">{overallScore}</div>
                <div className="text-sm text-gray-400">/100</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Risk Dimensions */}
      <div className="mb-6">
        <h3 className="text-sm font-medium text-gray-400 mb-4">Risk Dimensions</h3>
        <div className="space-y-3">
          {riskDimensions.map((dimension) => {
            const dimLevel = getRiskLevel(dimension.score);
            return (
              <div key={dimension.name} className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <Activity className="w-4 h-4 text-gray-400" />
                  <span className="text-sm text-gray-300">{dimension.name}</span>
                </div>
                <div className="flex items-center space-x-3">
                  <div className="w-24 bg-gray-800 rounded-full h-2">
                    <div 
                      className={`h-2 rounded-full ${dimLevel.bgColor}`}
                      style={{ width: `${dimension.score}%` }}
                    ></div>
                  </div>
                  <span className={`text-sm font-medium w-8 ${dimLevel.color}`}>
                    {dimension.score}
                  </span>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Risk Insights */}
      <div className="pt-4 border-t border-gray-800">
        <h3 className="text-sm font-medium text-gray-400 mb-3">Recent Changes</h3>
        <div className="space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-sm text-gray-300">Portfolio Risk</span>
            <div className="flex items-center space-x-1">
              <TrendingDown className="w-4 h-4 text-white" />
              <span className="text-sm text-white">-5 points</span>
            </div>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-sm text-gray-300">Volatility</span>
            <div className="flex items-center space-x-1">
              <TrendingUp className="w-4 h-4 text-gray-400" />
              <span className="text-sm text-gray-400">+3 points</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RiskGauge;

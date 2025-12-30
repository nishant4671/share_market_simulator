import React from 'react';
import { PlayCircle, Power } from 'lucide-react';
import { useAppStore } from '../../stores/appStore';

const DemoModeToggle: React.FC<{
  showLabel?: boolean;
  className?: string;
}> = ({ showLabel = true, className = '' }) => {
  const { isDemoMode, toggleDemoMode } = useAppStore();

  return (
    <button
      onClick={toggleDemoMode}
      className={`flex items-center space-x-2 px-4 py-2 rounded-lg transition-all ${
        isDemoMode 
          ? 'bg-purple-700 hover:bg-purple-600 text-white' 
          : 'bg-gray-800 hover:bg-gray-700 text-gray-300'
      } ${className}`}
    >
      {isDemoMode ? (
        <>
          <PlayCircle className="w-5 h-5" />
          {showLabel && <span className="font-medium">DEMO MODE: ON</span>}
        </>
      ) : (
        <>
          <Power className="w-5 h-5" />
          {showLabel && <span className="font-medium">LIVE MODE: OFF</span>}
        </>
      )}
    </button>
  );
};

export const DemoModeIndicator: React.FC = () => {
  const { isDemoMode } = useAppStore();

  if (!isDemoMode) return null;

  return (
    <div className="fixed bottom-4 left-4 z-40">
      <div className="bg-purple-700 text-white px-4 py-2 rounded-lg shadow-lg flex items-center space-x-2">
        <PlayCircle className="w-4 h-4" />
        <span className="text-sm font-medium">DEMO MODE ACTIVE</span>
        <div className="w-2 h-2 bg-white rounded-full animate-pulse"></div>
      </div>
    </div>
  );
};

export default DemoModeToggle;

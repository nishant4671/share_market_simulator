import React from 'react';

interface LoadingSkeletonProps {
  type?: 'table' | 'card' | 'chart' | 'metrics';
  rows?: number;
}

const LoadingSkeleton: React.FC<LoadingSkeletonProps> = ({ type = 'card', rows = 5 }) => {
  if (type === 'table') {
    return (
      <div className="bg-black border border-gray-800 rounded-lg overflow-hidden">
        <div className="p-4 border-b border-gray-800">
          <div className="h-6 bg-gray-800 rounded w-48 animate-pulse"></div>
          <div className="h-4 bg-gray-800 rounded w-32 mt-2 animate-pulse"></div>
        </div>
        <div className="p-4">
          <div className="space-y-3">
            {Array.from({ length: rows }).map((_, i) => (
              <div key={i} className="flex items-center space-x-4">
                <div className="h-10 bg-gray-800 rounded w-full animate-pulse"></div>
              </div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  if (type === 'chart') {
    return (
      <div className="bg-black border border-gray-800 rounded-lg p-4">
        <div className="h-6 bg-gray-800 rounded w-32 mb-6 animate-pulse"></div>
        <div className="h-64 bg-gray-800 rounded animate-pulse"></div>
      </div>
    );
  }

  if (type === 'metrics') {
    return (
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="bg-gray-900 p-4 rounded-lg">
            <div className="h-5 bg-gray-800 rounded w-24 mb-3 animate-pulse"></div>
            <div className="h-8 bg-gray-800 rounded w-32 animate-pulse"></div>
          </div>
        ))}
      </div>
    );
  }

  // Default card skeleton
  return (
    <div className="bg-black border border-gray-800 rounded-lg p-4 animate-pulse">
      <div className="h-6 bg-gray-800 rounded w-3/4 mb-4"></div>
      <div className="h-4 bg-gray-800 rounded w-1/2 mb-6"></div>
      <div className="space-y-3">
        {Array.from({ length: 3 }).map((_, i) => (
          <div key={i} className="h-4 bg-gray-800 rounded"></div>
        ))}
      </div>
    </div>
  );
};

export default LoadingSkeleton;

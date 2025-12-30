import React, { useState, useEffect } from 'react';
import { X, CheckCircle, AlertCircle, Info, AlertTriangle } from 'lucide-react';

export type ToastType = 'success' | 'error' | 'info' | 'warning';

export interface Toast {
  id: string;
  type: ToastType;
  title: string;
  message: string;
  duration?: number;
}

interface ToastNotificationsProps {
  toasts: Toast[];
  removeToast: (id: string) => void;
}

const ToastNotifications: React.FC<ToastNotificationsProps> = ({ toasts, removeToast }) => {
  const getIcon = (type: ToastType) => {
    switch (type) {
      case 'success':
        return <CheckCircle className="w-5 h-5 text-white" />;
      case 'error':
        return <AlertCircle className="w-5 h-5 text-white" />;
      case 'warning':
        return <AlertTriangle className="w-5 h-5 text-white" />;
      default:
        return <Info className="w-5 h-5 text-white" />;
    }
  };

  const getBgColor = (type: ToastType) => {
    switch (type) {
      case 'success':
        return 'bg-gray-900 border-l-4 border-white';
      case 'error':
        return 'bg-gray-900 border-l-4 border-gray-400';
      case 'warning':
        return 'bg-gray-900 border-l-4 border-gray-500';
      default:
        return 'bg-gray-900 border-l-4 border-gray-300';
    }
  };

  return (
    <div className="fixed top-4 right-4 z-50 space-y-3 w-80">
      {toasts.map((toast) => (
        <ToastItem 
          key={toast.id} 
          toast={toast} 
          onRemove={removeToast}
          getIcon={getIcon}
          getBgColor={getBgColor}
        />
      ))}
    </div>
  );
};

interface ToastItemProps {
  toast: Toast;
  onRemove: (id: string) => void;
  getIcon: (type: ToastType) => React.ReactNode;
  getBgColor: (type: ToastType) => string;
}

const ToastItem: React.FC<ToastItemProps> = ({ toast, onRemove, getIcon, getBgColor }) => {
  const [progress, setProgress] = useState(100);

  useEffect(() => {
    if (!toast.duration) return;

    const totalDuration = toast.duration;
    const interval = 50; // Update every 50ms for smooth animation
    const decrement = (100 / (totalDuration / interval));

    const timer = setInterval(() => {
      setProgress((prev) => {
        const newProgress = prev - decrement;
        if (newProgress <= 0) {
          clearInterval(timer);
          onRemove(toast.id);
          return 0;
        }
        return newProgress;
      });
    }, interval);

    return () => clearInterval(timer);
  }, [toast.id, toast.duration, onRemove]);

  return (
    <div className={`${getBgColor(toast.type)} rounded-lg shadow-lg overflow-hidden`}>
      <div className="p-4">
        <div className="flex items-start justify-between">
          <div className="flex items-start space-x-3">
            <div className="flex-shrink-0">
              {getIcon(toast.type)}
            </div>
            <div className="flex-1">
              <h4 className="font-medium text-white text-sm">{toast.title}</h4>
              <p className="text-gray-300 text-sm mt-1">{toast.message}</p>
            </div>
          </div>
          <button
            onClick={() => onRemove(toast.id)}
            className="ml-4 flex-shrink-0 text-gray-400 hover:text-white transition"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>
      {toast.duration && (
        <div className="h-1 bg-gray-800">
          <div 
            className="h-full bg-gray-600 transition-all duration-300"
            style={{ width: `${progress}%` }}
          />
        </div>
      )}
    </div>
  );
};

// Hook for using toast notifications
export const useToast = () => {
  const [toasts, setToasts] = useState<Toast[]>([]);

  const addToast = (toast: Omit<Toast, 'id'>) => {
    const id = Date.now().toString();
    setToasts((prev) => [...prev, { ...toast, id }]);
    
    // Auto remove if duration is set
    if (toast.duration) {
      setTimeout(() => {
        removeToast(id);
      }, toast.duration);
    }
    
    return id;
  };

  const removeToast = (id: string) => {
    setToasts((prev) => prev.filter((toast) => toast.id !== id));
  };

  const success = (title: string, message: string, duration = 5000) => {
    return addToast({ type: 'success', title, message, duration });
  };

  const error = (title: string, message: string, duration = 5000) => {
    return addToast({ type: 'error', title, message, duration });
  };

  const info = (title: string, message: string, duration = 5000) => {
    return addToast({ type: 'info', title, message, duration });
  };

  const warning = (title: string, message: string, duration = 5000) => {
    return addToast({ type: 'warning', title, message, duration });
  };

  return {
    toasts,
    addToast,
    removeToast,
    success,
    error,
    info,
    warning,
  };
};

export default ToastNotifications;

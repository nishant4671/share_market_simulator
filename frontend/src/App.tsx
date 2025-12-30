import React from 'react';
import Dashboard from './components/Dashboard';
import ToastNotifications, { useToast } from './components/shared/ToastNotifications';
import './App.css';

function App() {
  const { toasts, removeToast } = useToast();

  return (
    <>
      <Dashboard />
      <ToastNotifications toasts={toasts} removeToast={removeToast} />
    </>
  );
}

export default App;

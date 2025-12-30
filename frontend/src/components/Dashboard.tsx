import React from "react";
import { useAppStore } from "../stores/appStore";

const Dashboard = () => {
  const { isDemoMode, toggleDemoMode } = useAppStore();

  return (
    <div className="p-6">
      <div className="flex items-center space-x-4">
        <button
          onClick={toggleDemoMode}
          className={`px-4 py-2 rounded-lg text-white ${
            isDemoMode ? "bg-purple-700" : "bg-gray-800"
          }`}
        >
          {isDemoMode ? "DEMO MODE: ON" : "DEMO MODE: OFF"}
        </button>
      </div>
    </div>
  );
};

export default Dashboard;

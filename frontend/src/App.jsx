import React, { useState, useEffect } from 'react';
import FileUpload from './components/FileUpload';
import DatasetPreview from './components/DatasetPreview';
import EnergyChart from './components/EnergyChart';
import CostPanel from './components/CostPanel';
import AlertsPanel from './components/AlertsPanel';
import { simulateStep }n from './api';

function App() {
  const [previewRows, setPreviewRows] = useState([]);
  const [history, setHistory] = useState([]);
  const [optimization, setOptimization] = useState(null);
  const [alerts, setAlerts] = useState([]);

  const handleUploaded = (rows) => {
    setPreviewRows(rows);
    setHistory([]);
    setOptimization(null);
    setAlerts([]);
  };

  const handleSimulate = async () => {
    try {
      const r = await simulateStep();
      if (r.data.message === 'End of data') {
        alert('End of data');
        return;
      }
      const payload = r.data;
      // build chart entry
      const entry = {
        timestamp: payload.row.timestamp,
        energy_kwh: payload.row.energy_kwh,
        predicted_energy: payload.prediction
      };
      setHistory(h => [...h, entry]);
      setOptimization(payload.optimization);
    } catch (err) {
      console.error(err);
      alert('Simulation failed');
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>AI Energy Management Dashboard</h1>
      <FileUpload onUploaded={handleUploaded} />
      <DatasetPreview rows={previewRows} />
      <div style={{ marginTop: 20 }}>
        <button onClick={handleSimulate}>Simulate Next Step</button>
      </div>
      <EnergyChart data={history} />
      <CostPanel optimization={optimization} />
      <AlertsPanel alerts={alerts} />
    </div>
  );
}

export default App;

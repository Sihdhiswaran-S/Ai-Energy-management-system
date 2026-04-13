import React from 'react';
import { LineChart, Line, XAxis, YAxis, Tooltip, Legend } from 'recharts';

export default function EnergyChart({ data }) {
  if (!data || data.length === 0) return <div>No chart data</div>;
  return (
    <div>
      <h3>Actual vs Predicted Energy</h3>
      <LineChart width={700} height={300} data={data}>
        <XAxis dataKey="timestamp" />
        <YAxis />
        <Tooltip />
        <Legend />
        <Line type="monotone" dataKey="energy_kwh" name="Actual" />
        <Line type="monotone" dataKey="predicted_energy" name="Predicted" />
      </LineChart>
    </div>
  );
}

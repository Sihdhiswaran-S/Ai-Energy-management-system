import React from 'react';

export default function AlertsPanel({ alerts }) {
  if (!alerts || alerts.length === 0) return <div>No alerts</div>;
  return (
    <div>
      <h3>Alerts</h3>
      <ul>
        {alerts.map((a, i) => <li key={i}>{a.alert}</li>)}
      </ul>
    </div>
  );
}

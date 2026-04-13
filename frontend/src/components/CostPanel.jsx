import React from 'react';

export default function CostPanel({ optimization }) {
  if (!optimization) return <div>No optimization data</div>;
  return (
    <div>
      <h3>Cost & Savings</h3>
      <div>Original Cost: ₹{optimization.original_cost}</div>
      <div>Optimized Cost: ₹{optimization.optimized_cost}</div>
      <div>Energy Saved: {optimization.energy_saved} kWh</div>
      <div>CO₂ Reduction: {optimization.co2_reduction} kg</div>
      <div>Recommendation: {optimization.recommendation}</div>
    </div>
  );
}

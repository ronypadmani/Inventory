import React, { useState, useEffect } from 'react';
import api from '../services/api';

function Dashboard() {
  const [metrics, setMetrics] = useState(null);

  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const response = await api.get('/dashboard');
        setMetrics(response.data);
      } catch (error) {
        console.error("Dashboard error", error);
      }
    };
    fetchMetrics();
  }, []);

  if (!metrics) return <div>Loading...</div>;

  return (
    <div style={{ padding: '20px' }}>
      <h2>Dashboard Analytics</h2>
      <ul>
        <li>Total Products: {metrics.total_products}</li>
        <li><strong>Total Incoming Stock:</strong> {metrics.total_incoming_stock}</li>
        <li><strong>Total Outgoing Stock:</strong> {metrics.total_outgoing_stock}</li>
        <li>Low Stock Items: {metrics.low_stock_items}</li>
        <li>Out of Stock Items: {metrics.out_of_stock_items}</li>
        <li>Pending Receipts: {metrics.pending_receipts}</li>
        <li>Pending Deliveries: {metrics.pending_deliveries}</li>
        <li>Scheduled Transfers: {metrics.scheduled_transfers}</li>
      </ul>

      <h3>Recent Activity Log</h3>
      <table border="1" cellPadding="5">
        <thead>
          <tr>
            <th>Time</th>
            <th>Product</th>
            <th>Warehouse</th>
            <th>Operation</th>
            <th>Qty Change</th>
          </tr>
        </thead>
        <tbody>
          {metrics.recent_activity.map(log => (
            <tr key={log.id}>
              <td>{new Date(log.created_at).toLocaleString()}</td>
              <td>{log.product_name}</td>
              <td>{log.warehouse_name}</td>
              <td>{log.movement_type}</td>
              <td>{log.quantity_change > 0 ? `+${log.quantity_change}` : log.quantity_change}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Dashboard;

import React, { useState, useEffect } from 'react';
import api from '../services/api';

function Deliveries() {
  const [deliveries, setDeliveries] = useState([]);
  const [productId, setProductId] = useState('');
  const [quantity, setQuantity] = useState('');
  const [warehouseId, setWarehouseId] = useState('1'); 

  const fetchDeliveries = async () => {
    try {
      const response = await api.get('/deliveries');
      setDeliveries(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    fetchDeliveries();
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await api.post('/deliveries', { items: [{ product_id: parseInt(productId), quantity: parseInt(quantity) }] });
      fetchDeliveries();
    } catch (error) {
      alert("Failed to create delivery");
    }
  };

  const handleValidate = async (id) => {
    try {
      await api.post(`/deliveries/${id}/validate?warehouse_id=${warehouseId}`);
      fetchDeliveries();
    } catch (error) {
      alert("Validation failed. Check stock availability.");
    }
  }

  return (
    <div style={{ padding: '20px' }}>
      <h2>Deliveries</h2>
      <form onSubmit={handleCreate} style={{ marginBottom: '20px' }}>
        <input type="number" placeholder="Product ID" value={productId} onChange={e => setProductId(e.target.value)} required />
        <input type="number" placeholder="Quantity" value={quantity} onChange={e => setQuantity(e.target.value)} required />
        <button type="submit">Create Delivery</button>
      </form>
      <table border="1" cellPadding="5">
        <thead>
          <tr>
            <th>ID</th>
            <th>Status</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          {deliveries.map(r => (
            <tr key={r.id}>
              <td>{r.id}</td>
              <td>{r.status}</td>
              <td>
                {r.status === 'PENDING' && (
                  <div style={{ display: 'flex', gap: '5px' }}>
                    <input type="number" placeholder="WH ID" value={warehouseId} onChange={e => setWarehouseId(e.target.value)} style={{ width: '60px' }} />
                    <button onClick={() => handleValidate(r.id)}>Validate</button>
                  </div>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Deliveries;

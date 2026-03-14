import React, { useState, useEffect } from 'react';
import api from '../services/api';

function Receipts() {
  const [receipts, setReceipts] = useState([]);
  const [productId, setProductId] = useState('');
  const [quantity, setQuantity] = useState('');
  const [warehouseId, setWarehouseId] = useState('1'); // basic hardcoded for testing validation

  const fetchReceipts = async () => {
    try {
      const response = await api.get('/receipts');
      setReceipts(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    fetchReceipts();
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await api.post('/receipts', { items: [{ product_id: parseInt(productId), quantity: parseInt(quantity) }] });
      fetchReceipts();
    } catch (error) {
      alert("Failed to create receipt");
    }
  };

  const handleValidate = async (id) => {
    try {
      await api.post(`/receipts/${id}/validate?warehouse_id=${warehouseId}`);
      fetchReceipts();
    } catch (error) {
      alert("Failed to validate receipt");
    }
  }

  return (
    <div style={{ padding: '20px' }}>
      <h2>Receipts</h2>
      <form onSubmit={handleCreate} style={{ marginBottom: '20px' }}>
        <input type="number" placeholder="Product ID" value={productId} onChange={e => setProductId(e.target.value)} required />
        <input type="number" placeholder="Quantity" value={quantity} onChange={e => setQuantity(e.target.value)} required />
        <button type="submit">Create Receipt</button>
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
          {receipts.map(r => (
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

export default Receipts;

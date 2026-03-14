import React, { useState, useEffect } from 'react';
import api from '../services/api';

function Transfers() {
  const [transfers, setTransfers] = useState([]);
  const [sourceWarehouseId, setSourceWarehouseId] = useState('');
  const [destWarehouseId, setDestWarehouseId] = useState('');
  const [productId, setProductId] = useState('');
  const [quantity, setQuantity] = useState('');

  const fetchTransfers = async () => {
    try {
      const response = await api.get('/transfers');
      setTransfers(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    fetchTransfers();
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await api.post('/transfers', {
        source_warehouse_id: parseInt(sourceWarehouseId),
        dest_warehouse_id: parseInt(destWarehouseId),
        product_id: parseInt(productId),
        quantity: parseInt(quantity)
      });
      setSourceWarehouseId('');
      setDestWarehouseId('');
      setProductId('');
      setQuantity('');
      fetchTransfers();
    } catch (error) {
      alert("Failed to create transfer");
    }
  };

  const handleValidate = async (id) => {
    try {
      await api.post(`/transfers/${id}/validate`);
      fetchTransfers();
    } catch (error) {
      alert("Validation failed");
    }
  }

  return (
    <div style={{ padding: '20px' }}>
      <h2>Transfers</h2>
      <form onSubmit={handleCreate} style={{ marginBottom: '20px', display: 'flex', gap: '10px' }}>
        <input type="number" placeholder="Source WH ID" value={sourceWarehouseId} onChange={e => setSourceWarehouseId(e.target.value)} required style={{ width: '120px' }} />
        <input type="number" placeholder="Dest WH ID" value={destWarehouseId} onChange={e => setDestWarehouseId(e.target.value)} required style={{ width: '120px' }} />
        <input type="number" placeholder="Product ID" value={productId} onChange={e => setProductId(e.target.value)} required style={{ width: '100px' }} />
        <input type="number" placeholder="Quantity" value={quantity} onChange={e => setQuantity(e.target.value)} required style={{ width: '80px' }} />
        <button type="submit">Create Transfer</button>
      </form>
      <table border="1" cellPadding="5">
        <thead>
          <tr>
            <th>ID</th>
            <th>Source WH</th>
            <th>Dest WH</th>
            <th>Product</th>
            <th>Qty</th>
            <th>Status</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          {transfers.map(t => (
            <tr key={t.id}>
              <td>{t.id}</td>
              <td>{t.source_warehouse_id}</td>
              <td>{t.dest_warehouse_id}</td>
              <td>{t.product_id}</td>
              <td>{t.quantity}</td>
              <td>{t.status}</td>
              <td>
                {t.status === 'PENDING' && (
                  <button onClick={() => handleValidate(t.id)}>Validate</button>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Transfers;

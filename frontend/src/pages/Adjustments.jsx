import React, { useState } from 'react';
import api from '../services/api';

function Adjustments() {
  const [productId, setProductId] = useState('');
  const [warehouseId, setWarehouseId] = useState('');
  const [quantity, setQuantity] = useState('');

  const handleCreate = async (e) => {
    e.preventDefault();
    if (!window.confirm(`Adjust stock by ${quantity}? Positive means you found extra, negative means stock is missing.`)) return;

    try {
      await api.post('/adjustments', {
        product_id: parseInt(productId),
        warehouse_id: parseInt(warehouseId),
        quantity: parseInt(quantity)
      });
      alert("Adjustment successful!");
      setProductId('');
      setWarehouseId('');
      setQuantity('');
    } catch (error) {
      alert("Failed to create adjustment");
    }
  };

  return (
    <div style={{ padding: '20px' }}>
      <h2>Stock Adjustments</h2>
      <p>Use this form to correct physical inventory counts. Positive numbers increase stock, negative numbers decrease it.</p>
      <form onSubmit={handleCreate} style={{ marginBottom: '20px', display: 'flex', gap: '10px' }}>
        <input type="number" placeholder="Product ID" value={productId} onChange={e => setProductId(e.target.value)} required />
        <input type="number" placeholder="Warehouse ID" value={warehouseId} onChange={e => setWarehouseId(e.target.value)} required />
        <input type="number" placeholder="Quantity Change (+/-)" value={quantity} onChange={e => setQuantity(e.target.value)} required />
        <button type="submit">Submit Adjustment</button>
      </form>
    </div>
  );
}

export default Adjustments;

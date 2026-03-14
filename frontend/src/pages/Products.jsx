import React, { useState, useEffect } from 'react';
import api from '../services/api';

function Products() {
  const [products, setProducts] = useState([]);
  const [name, setName] = useState('');
  const [sku, setSku] = useState('');
  const [editingId, setEditingId] = useState(null);

  const fetchProducts = async () => {
    try {
      const response = await api.get('/products');
      setProducts(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    fetchProducts();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingId) {
         await api.put(`/products/${editingId}`, { name, sku });
         setEditingId(null);
      } else {
         await api.post('/products', { name, sku });
      }
      setName('');
      setSku('');
      fetchProducts();
    } catch (error) {
      alert("Failed to save product");
    }
  };

  const handleEdit = (p) => {
    setEditingId(p.id);
    setName(p.name);
    setSku(p.sku);
  };

  const handleDelete = async (id) => {
    if (window.confirm("Delete this product?")) {
      try {
        await api.delete(`/products/${id}`);
        fetchProducts();
      } catch (error) {
        alert("Failed to delete product (might be used in ledger)");
      }
    }
  };

  return (
    <div style={{ padding: '20px' }}>
      <h2>Products</h2>
      <form onSubmit={handleSubmit} style={{ marginBottom: '20px' }}>
        <input placeholder="Name" value={name} onChange={e => setName(e.target.value)} required />
        <input placeholder="SKU" value={sku} onChange={e => setSku(e.target.value)} required style={{ marginLeft: '10px' }} />
        <button type="submit" style={{ marginLeft: '10px' }}>{editingId ? "Update Product" : "Add Product"}</button>
        {editingId && <button type="button" onClick={() => { setEditingId(null); setName(''); setSku(''); }} style={{ marginLeft: '10px' }}>Cancel</button>}
      </form>
      <table border="1" cellPadding="5" style={{ width: '100%' }}>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>SKU</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {products.map(p => (
            <tr key={p.id}>
              <td>{p.id}</td>
              <td>{p.name}</td>
              <td>{p.sku}</td>
              <td>
                <button onClick={() => handleEdit(p)}>Edit</button>
                <button onClick={() => handleDelete(p.id)} style={{ marginLeft: '5px' }}>Delete</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Products;

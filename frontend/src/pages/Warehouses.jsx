import React, { useState, useEffect } from 'react';
import api from '../services/api';

function Warehouses() {
  const [warehouses, setWarehouses] = useState([]);
  const [name, setName] = useState('');
  const [location, setLocation] = useState('');

  const fetchWarehouses = async () => {
    try {
      const response = await api.get('/warehouses');
      setWarehouses(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    fetchWarehouses();
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await api.post('/warehouses', { name, location });
      setName('');
      setLocation('');
      fetchWarehouses();
    } catch (error) {
      alert("Failed to create warehouse");
    }
  };

  return (
    <div style={{ padding: '20px' }}>
      <h2>Warehouses</h2>
      <form onSubmit={handleCreate} style={{ marginBottom: '20px' }}>
        <input placeholder="Name" value={name} onChange={e => setName(e.target.value)} required />
        <input placeholder="Location" value={location} onChange={e => setLocation(e.target.value)} required style={{ marginLeft: '10px' }} />
        <button type="submit" style={{ marginLeft: '10px' }}>Add Warehouse</button>
      </form>
      <table border="1" cellPadding="5" style={{ width: '100%' }}>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Location</th>
          </tr>
        </thead>
        <tbody>
          {warehouses.map(w => (
            <tr key={w.id}>
              <td>{w.id}</td>
              <td>{w.name}</td>
              <td>{w.location}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Warehouses;

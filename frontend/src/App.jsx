import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useNavigate } from 'react-router-dom';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Products from './pages/Products';
import Receipts from './pages/Receipts';
import Deliveries from './pages/Deliveries';
import Transfers from './pages/Transfers';
import Warehouses from './pages/Warehouses';
import Adjustments from './pages/Adjustments';
import './App.css';

function Navigation() {
  const navigate = useNavigate();
  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/');
  };

  return (
    <nav style={{ padding: '10px', background: '#eee', marginBottom: '20px' }}>
      <Link to="/dashboard" style={{ marginRight: '10px' }}>Dashboard</Link>
      <Link to="/products" style={{ marginRight: '10px' }}>Products</Link>
      <Link to="/warehouses" style={{ marginRight: '10px' }}>Warehouses</Link>
      <Link to="/receipts" style={{ marginRight: '10px' }}>Receipts</Link>
      <Link to="/deliveries" style={{ marginRight: '10px' }}>Deliveries</Link>
      <Link to="/transfers" style={{ marginRight: '10px' }}>Transfers</Link>
      <Link to="/adjustments" style={{ marginRight: '10px' }}>Adjustments</Link>
      <button onClick={handleLogout}>Logout</button>
    </nav>
  );
}

function App() {
  return (
    <Router>
      <div>
        <Routes>
          <Route path="/" element={<Login />} />
          <Route path="/*" element={
            <>
              <Navigation />
              <Routes>
                <Route path="/dashboard" element={<Dashboard />} />
                <Route path="/products" element={<Products />} />
                <Route path="/warehouses" element={<Warehouses />} />
                <Route path="/receipts" element={<Receipts />} />
                <Route path="/deliveries" element={<Deliveries />} />
                <Route path="/transfers" element={<Transfers />} />
                <Route path="/adjustments" element={<Adjustments />} />
              </Routes>
            </>
          } />
        </Routes>
      </div>
    </Router>
  );
}

export default App;

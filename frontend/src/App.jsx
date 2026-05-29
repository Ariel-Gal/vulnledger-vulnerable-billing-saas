import { useMemo, useState } from 'react';
import Admin from './components/Admin.jsx';
import Dashboard from './components/Dashboard.jsx';
import Invoices from './components/Invoices.jsx';
import Login from './components/Login.jsx';
import Payments from './components/Payments.jsx';
import Reports from './components/Reports.jsx';
import Settings from './components/Settings.jsx';
import Shell from './components/Shell.jsx';
import Uploads from './components/Uploads.jsx';
import { getToken } from './api/client.js';

export default function App() {
  const [authenticated, setAuthenticated] = useState(Boolean(getToken()));
  const [active, setActive] = useState('dashboard');

  const page = useMemo(() => {
    const common = { onNavigate: setActive };
    switch (active) {
      case 'dashboard': return <Dashboard {...common} />;
      case 'invoices': return <Invoices />;
      case 'payments': return <Payments />;
      case 'reports': return <Reports />;
      case 'uploads': return <Uploads />;
      case 'admin': return <Admin />;
      case 'settings': return <Settings onLogout={() => setAuthenticated(false)} />;
      default: return <Dashboard {...common} />;
    }
  }, [active]);

  if (!authenticated) {
    return <Login onAuthenticated={() => setAuthenticated(true)} />;
  }

  return (
    <Shell active={active} onNavigate={setActive} onLogout={() => setAuthenticated(false)}>
      {page}
    </Shell>
  );
}

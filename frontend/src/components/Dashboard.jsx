import { activity, kpis, riskSignals } from '../data/mockData.js';

export default function Dashboard({ onNavigate }) {
  return (
    <div className="page-stack">
      <section className="kpi-grid">
        {kpis.map((item) => (
          <article key={item.label} className="kpi-card">
            <span>{item.label}</span>
            <strong>{item.value}</strong>
            <em className={item.tone}>{item.delta}</em>
          </article>
        ))}
      </section>

      <section className="content-grid two-columns">
        <article className="panel large-panel">
          <div className="section-header">
            <div>
              <p className="eyebrow">Revenue health</p>
              <h2>Tenant billing overview</h2>
            </div>
            <button className="secondary-button" onClick={() => onNavigate('reports')}>Run report</button>
          </div>
          <div className="chart-card">
            <div className="bar-row"><span style={{ height: '46%' }}></span><label>Jan</label></div>
            <div className="bar-row"><span style={{ height: '58%' }}></span><label>Feb</label></div>
            <div className="bar-row"><span style={{ height: '62%' }}></span><label>Mar</label></div>
            <div className="bar-row"><span style={{ height: '74%' }}></span><label>Apr</label></div>
            <div className="bar-row"><span style={{ height: '67%' }}></span><label>May</label></div>
            <div className="bar-row"><span style={{ height: '82%' }}></span><label>Jun</label></div>
            <div className="bar-row"><span style={{ height: '88%' }}></span><label>Jul</label></div>
          </div>
          <p className="muted">Demo graph uses local data only. API-backed widgets are available in the other tabs.</p>
        </article>

        <article className="panel">
          <div className="section-header">
            <h2>Risk signals</h2>
          </div>
          <div className="signal-list">
            {riskSignals.map((signal) => (
              <div className="signal-item" key={signal.title}>
                <div>
                  <strong>{signal.title}</strong>
                  <span>{signal.description}</span>
                </div>
                <em>{signal.level}</em>
              </div>
            ))}
          </div>
        </article>
      </section>

      <section className="panel">
        <div className="section-header">
          <h2>Recent activity</h2>
          <button className="ghost-button" onClick={() => onNavigate('invoices')}>View invoices</button>
        </div>
        <div className="activity-list">
          {activity.map((item) => (
            <div className={`activity-item ${item.status}`} key={item.text}>
              <span></span>
              <div>
                <strong>{item.text}</strong>
                <em>{item.time}</em>
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}

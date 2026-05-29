export default function OutputPanel({ title = 'Response', value, compact = false }) {
  if (!value) return null;
  const output = typeof value === 'string' ? value : JSON.stringify(value, null, 2);
  return (
    <section className={compact ? 'output-panel compact' : 'output-panel'}>
      <div className="section-header">
        <h3>{title}</h3>
      </div>
      <pre>{output}</pre>
    </section>
  );
}

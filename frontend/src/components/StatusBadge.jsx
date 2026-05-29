export default function StatusBadge({ value }) {
  const normalized = String(value || '').toLowerCase().replaceAll('_', '-');
  let tone = 'neutral';
  if (['paid', 'settled', 'success', 'approved'].includes(normalized)) tone = 'good';
  if (['open', 'pending', 'requires-capture'].includes(normalized)) tone = 'warn';
  if (['failed', 'past-due', 'rejected'].includes(normalized)) tone = 'bad';
  return <span className={`status-badge ${tone}`}>{String(value || 'unknown')}</span>;
}

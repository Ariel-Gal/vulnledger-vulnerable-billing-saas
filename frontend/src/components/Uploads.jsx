import { useState } from 'react';
import { uploadAttachment, uploadAvatarSafe } from '../api/client.js';
import OutputPanel from './OutputPanel.jsx';

export default function Uploads() {
  const [file, setFile] = useState(null);
  const [safeFile, setSafeFile] = useState(null);
  const [downloadName, setDownloadName] = useState('invoice.html');
  const [result, setResult] = useState(null);

  async function upload(useSafeEndpoint) {
    const chosen = useSafeEndpoint ? safeFile : file;
    if (!chosen) {
      setResult({ error: 'Choose a file first' });
      return;
    }
    setResult(useSafeEndpoint ? await uploadAvatarSafe(chosen) : await uploadAttachment(chosen));
  }

  return (
    <div className="page-stack">
      <section className="content-grid two-columns">
        <article className="panel">
          <div className="section-header"><h2>Customer attachments</h2></div>
          <p className="muted">Attachments represent invoice PDFs, customer logos, reconciliation data, and imported files.</p>
          <form className="stacked-form" onSubmit={(event) => event.preventDefault()}>
            <label>Attachment file<input type="file" onChange={(e) => setFile(e.target.files?.[0] || null)} /></label>
            <button className="primary-button" onClick={() => upload(false)}>Upload attachment</button>
            <label>Download name<input value={downloadName} onChange={(e) => setDownloadName(e.target.value)} /></label>
            <a className="secondary-button link-button" href={`/uploads/download/${downloadName}`} target="_blank" rel="noreferrer">Open attachment</a>
          </form>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Workspace avatar</h2></div>
          <p className="muted">Safe path uses generated filenames, content-type checks, and size limits.</p>
          <form className="stacked-form" onSubmit={(event) => event.preventDefault()}>
            <label>Avatar image<input type="file" accept="image/png,image/jpeg" onChange={(e) => setSafeFile(e.target.files?.[0] || null)} /></label>
            <button className="secondary-button" onClick={() => upload(true)}>Upload safe avatar</button>
          </form>
        </article>
      </section>
      <OutputPanel title="Upload response" value={result} />
    </div>
  );
}

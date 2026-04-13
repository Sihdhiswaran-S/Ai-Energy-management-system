import React, { useState } from 'react';
import { uploadFile, getPreview } from '../api';

export default function FileUpload({ onUploaded }) {
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState('');

  const handleChange = (e) => setFile(e.target.files[0]);

  const handleUpload = async () => {
    if (!file) return setMessage('Select a file first');
    const fd = new FormData();
    fd.append('datafile', file);
    try {
      const r = await uploadFile(fd);
      setMessage(r.data.message);
      const preview = await getPreview();
      onUploaded(preview.data);
    } catch (err) {
      setMessage('Upload failed');
    }
  };

  return (
    <div>
      <input type="file" accept=".csv,.json" onChange={handleChange} />
      <button onClick={handleUpload}>Upload & Preview</button>
      <div>{message}</div>
    </div>
  );
}

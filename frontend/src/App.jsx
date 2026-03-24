import React, { useState } from 'react';
import './App.css';

function App() {
  const [formData, setFormData] = useState({
    tone: 'professional',
    brand: '',
    platform: 'instagram',
    keyword: ''
  });
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [publishing, setPublishing] = useState(false);
  const [imageUrl, setImageUrl] = useState('');
  const [message, setMessage] = useState('');

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleGenerate = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage('');
    try {
      const response = await fetch('http://localhost:5000/api/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });
      const data = await response.json();
      setResults(data);
    } catch (error) {
      setMessage('Failed to generate content. Is the backend running?');
    } finally {
      setLoading(false);
    }
  };

  const handlePublish = async (caption) => {
    if (!imageUrl) {
      alert('Please enter a public image URL first.');
      return;
    }
    setPublishing(true);
    setMessage('');
    try {
      const response = await fetch('http://localhost:5000/api/publish', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ image_url: imageUrl, caption })
      });
      const data = await response.json();
      if (response.ok && data.success) {
        setMessage(`Successfully published! Post ID: ${data.post_id}`);
      } else {
        setMessage(`Publishing Failed: ${data.error || 'Unknown error'}`);
      }
    } catch (error) {
      setMessage('Failed to publish. Check backend connection.');
    } finally {
      setPublishing(false);
    }
  };

  return (
    <div className="container animate">
      <h1>AI Content Engine</h1>
      
      <div className="glass-card">
        <form onSubmit={handleGenerate}>
          <div className="form-group">
            <label>Brand Name</label>
            <input 
              name="brand" 
              placeholder="e.g. GlowSkincare" 
              value={formData.brand} 
              onChange={handleChange} 
              required
            />
          </div>
          
          <div className="form-group" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
            <div>
              <label>Tone</label>
              <select name="tone" value={formData.tone} onChange={handleChange}>
                <option value="professional">Professional</option>
                <option value="casual">Casual</option>
                <option value="funny">Funny</option>
                <option value="emotional">Emotional</option>
              </select>
            </div>
            <div>
              <label>Platform</label>
              <select name="platform" value={formData.platform} onChange={handleChange}>
                <option value="instagram">Instagram</option>
                <option value="blog">Blog</option>
                <option value="linkedin">LinkedIn</option>
              </select>
            </div>
          </div>

          <div className="form-group">
            <label>SEO Keyword</label>
            <input 
              name="keyword" 
              placeholder="e.g. anti-aging serum" 
              value={formData.keyword} 
              onChange={handleChange} 
              required
            />
          </div>

          <button type="submit" disabled={loading}>
            {loading ? 'Generating Magic...' : 'Generate AI Content ✨'}
          </button>
        </form>
      </div>

      {results && (
        <div className="results-grid animate">
          {/* Version A Card */}
          <div className="glass-card result-card">
            <div className="result-header">Version A (Primary)</div>
            <div className="result-content">{results.version_a}</div>
            
            {formData.platform === 'instagram' && (
              <div style={{ marginTop: '1.5rem' }}>
                <input 
                  placeholder="Paste Image URL here..." 
                  value={imageUrl} 
                  onChange={(e) => setImageUrl(e.target.value)} 
                  className="image-input"
                  style={{ marginBottom: '0.5rem' }}
                />
                <button 
                  className="publish-btn" 
                  onClick={() => handlePublish(results.version_a)}
                  disabled={publishing}
                >
                  {publishing ? 'Publishing...' : 'Publish Version A 🚀'}
                </button>
              </div>
            )}
          </div>

          {/* Version B Card */}
          <div className="glass-card result-card">
            <div className="result-header">Version B (Alternative)</div>
            <div className="result-content">{results.version_b}</div>

            {formData.platform === 'instagram' && (
              <div style={{ marginTop: '1.5rem' }}>
                {!imageUrl && results.version_a && <p style={{ fontSize: '0.8rem', color: '#888', marginBottom: '0.5rem' }}>Enter image URL above to publish</p>}
                <button 
                  className="publish-btn" 
                  onClick={() => handlePublish(results.version_b)}
                  disabled={publishing}
                  style={{ background: 'rgba(255,255,255,0.1)', color: 'white', border: '1px solid var(--glass-border)' }}
                >
                  {publishing ? 'Publishing...' : 'Publish Version B 🚀'}
                </button>
              </div>
            )}
          </div>
        </div>
      )}

      {message && (
        <div className="glass-card" style={{ marginTop: '2rem', textAlign: 'center', borderColor: message.includes('Success') ? '#00ff00' : '#ff3333' }}>
          {message}
        </div>
      )}
    </div>
  );
}

export default App;

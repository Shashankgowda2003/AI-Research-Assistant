import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [topic, setTopic] = useState('');
  const [research, setResearch] = useState([]);
  const [summary, setSummary] = useState('');
  const [blog, setBlog] = useState(null);

  const handleResearch = async () => {
    const res = await axios.post('http://localhost:8000/research', { topic });
    setResearch(res.data);
  };

  const handleSummarize = async () => {
    const res = await axios.post('http://localhost:8000/summarize', research);
    setSummary(res.data);
  };

  const handleWrite = async () => {
    const res = await axios.post('http://localhost:8000/write', summary);
    setBlog(res.data);
  };

  return (
    <div style={{ maxWidth: 600, margin: 'auto', padding: 20 }}>
      <h1>Generative AI Research Blog</h1>
      <input
        type="text"
        value={topic}
        onChange={e => setTopic(e.target.value)}
        placeholder="Enter a topic or question"
        style={{ width: '100%', marginBottom: 10 }}
      />
      <button onClick={handleResearch}>Find Papers</button>
      {research.length > 0 && (
        <div>
          <h2>Research Results</h2>
          <ul>
            {research.map((r, i) => (
              <li key={i}><a href={r.url} target="_blank" rel="noopener noreferrer">{r.title}</a>: {r.summary}</li>
            ))}
          </ul>
          <button onClick={handleSummarize}>Summarize Findings</button>
        </div>
      )}
      {summary && (
        <div>
          <h2>Summary</h2>
          <p>{summary}</p>
          <button onClick={handleWrite}>Generate Blog Post</button>
        </div>
      )}
      {blog && (
        <div>
          <h2>{blog.title}</h2>
          <p>{blog.content}</p>
        </div>
      )}
    </div>
  );
}

export default App;

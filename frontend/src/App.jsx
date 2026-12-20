import { useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000/match";

export default function App() {
  const [file, setFile] = useState(null);
  const [job, setJob] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async () => {
    if (!file || !job.trim()) {
      setError("Please upload a resume and paste a job description.");
      return;
    }
    setError("");
    setResult(null);
    setLoading(true);

    const formData = new FormData();
    formData.append("resume", file);
    formData.append("job_description", job);

    try {
      const res = await fetch(API_URL, { method: "POST", body: formData });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Something went wrong");
      setResult(data);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1>AI Resume Screener</h1>
      <p className="subtitle">Upload your resume and see how well it matches a job.</p>

      <div className="card">
        <label>Resume (PDF)</label>
        <input type="file" accept=".pdf" onChange={(e) => setFile(e.target.files[0])} />

        <label>Job description</label>
        <textarea
          rows="8"
          placeholder="Paste the job description here..."
          value={job}
          onChange={(e) => setJob(e.target.value)}
        />

        <button onClick={handleSubmit} disabled={loading}>
          {loading ? "Analyzing..." : "Check match"}
        </button>
        {error && <p className="error">{error}</p>}
      </div>

      {result && (
        <div className="card">
          <div className="score">{result.match_score}%</div>
          <p className="center">Overall match</p>

          <div className="bars">
            <Bar label="Skill match" value={result.skill_score} />
            <Bar label="TF-IDF similarity" value={result.tfidf_score} />
            {result.semantic_score !== null && (
              <Bar label="Semantic similarity" value={result.semantic_score} />
            )}
          </div>

          <h3>Matched skills</h3>
          <div className="tags">
            {result.matched_skills.length === 0 && <span>None found</span>}
            {result.matched_skills.map((s) => (
              <span key={s} className="tag good">{s}</span>
            ))}
          </div>

          <h3>Missing skills</h3>
          <div className="tags">
            {result.missing_skills.length === 0 && <span>Nothing missing 🎉</span>}
            {result.missing_skills.map((s) => (
              <span key={s} className="tag bad">{s}</span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function Bar({ label, value }) {
  return (
    <div className="bar-row">
      <span>{label}</span>
      <div className="bar"><div className="fill" style={{ width: `${value}%` }} /></div>
      <span>{value}%</span>
    </div>
  );
}
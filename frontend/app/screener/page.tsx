"use client";
import { useState, useRef } from "react";

const ROLES = ["Data Analyst", "Data Scientist", "Web Developer", "AI Engineer"];

const card = {
  background: "rgba(255,255,255,0.03)",
  border: "1px solid rgba(124,58,237,0.18)",
  borderRadius: 16, padding: 24,
};

interface ResultData {
  ats_score: number;
  required_skills: string[];
  missing_skills: string[];
  ai_suggestions: string[];
  source: string;
}

export default function ScreenerPage() {
  const [role, setRole] = useState("");
  const [customRole, setCustomRole] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<ResultData | null>(null);
  const [error, setError] = useState("");
  const [dragOver, setDragOver] = useState(false);
  const fileRef = useRef<HTMLInputElement>(null);

  const BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8001/api/v1";

  async function handleSubmit() {
    const selectedRole = customRole || role;
    if (!file) return setError("Please upload a resume file");
    if (!selectedRole) return setError("Please select or enter a job role");
    setError("");
    setLoading(true);
    setResult(null);

    try {
      const formData = new FormData();
      formData.append("file", file);
      formData.append("role", selectedRole);

      const res = await fetch(`${BASE}/screen`, {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error("Screening failed. Is your backend running?");
      const data = await res.json();
      setResult(data);
    } catch (e: any) {
      setError(e.message ?? "Something went wrong. Make sure backend is running on port 8001.");
    } finally {
      setLoading(false);
    }
  }

  function handleDrop(e: React.DragEvent) {
    e.preventDefault();
    setDragOver(false);
    const dropped = e.dataTransfer.files[0];
    if (dropped && (dropped.name.endsWith(".pdf") || dropped.name.endsWith(".docx"))) {
      setFile(dropped);
    } else {
      setError("Only PDF or DOCX files are supported");
    }
  }

  const scoreColor = result
    ? result.ats_score >= 75 ? "#34d399"
    : result.ats_score >= 50 ? "#fbbf24"
    : "#f87171"
    : "#7c3aed";

  return (
    <main style={{ paddingTop: 80, maxWidth: 1100, margin: "0 auto", padding: "80px 24px 60px" }}>
      {/* Header */}
      <div style={{ marginBottom: 32 }}>
        <h1 style={{ fontSize: "clamp(1.6rem,3vw,2.2rem)", fontWeight: 800, letterSpacing: "-0.5px", marginBottom: 6 }}>
          Resume Screener
        </h1>
        <p style={{ color: "#64748b", fontSize: 15 }}>
          Upload a resume, select a job role, and get instant ATS score + AI feedback
        </p>
      </div>

      {/* Input Card */}
      <div style={{ ...card, marginBottom: 24 }}>

        {/* File Upload */}
        <div style={{ marginBottom: 22 }}>
          <label style={{ display: "block", fontSize: 12, fontWeight: 600, color: "#7c3aed", letterSpacing: "0.08em", marginBottom: 8 }}>
            RESUME FILE
          </label>
          <div
            onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
            onDragLeave={() => setDragOver(false)}
            onDrop={handleDrop}
            onClick={() => fileRef.current?.click()}
            style={{
              border: dragOver ? "2px solid #7c3aed" : "2px dashed rgba(124,58,237,0.3)",
              borderRadius: 12, padding: "32px 20px", textAlign: "center", cursor: "pointer",
              background: dragOver ? "rgba(124,58,237,0.08)" : "rgba(124,58,237,0.03)",
              transition: "all 0.2s",
            }}
          >
            {file ? (
              <div>
                <div style={{ fontSize: 32, marginBottom: 8 }}>📄</div>
                <p style={{ color: "#c4b5fd", fontWeight: 600, fontSize: 15 }}>{file.name}</p>
                <p style={{ color: "#64748b", fontSize: 12, marginTop: 4 }}>
                  {(file.size / 1024).toFixed(1)} KB — Click to change
                </p>
              </div>
            ) : (
              <div>
                <div style={{ fontSize: 36, marginBottom: 8 }}>📁</div>
                <p style={{ color: "#94a3b8", fontSize: 15 }}>Drag & drop your resume here</p>
                <p style={{ color: "#475569", fontSize: 13, marginTop: 4 }}>or click to browse — PDF or DOCX</p>
              </div>
            )}
          </div>
          <input
            ref={fileRef} type="file" accept=".pdf,.docx"
            style={{ display: "none" }}
            onChange={(e) => {
              const f = e.target.files?.[0];
              if (f) setFile(f);
            }}
          />
        </div>

        {/* Role Selection */}
        <div style={{ marginBottom: 22 }}>
          <label style={{ display: "block", fontSize: 12, fontWeight: 600, color: "#7c3aed", letterSpacing: "0.08em", marginBottom: 8 }}>
            JOB ROLE
          </label>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(160px, 1fr))", gap: 10, marginBottom: 12 }}>
            {ROLES.map((r) => (
              <button key={r} onClick={() => { setRole(r); setCustomRole(""); }} style={{
                padding: "12px 8px", borderRadius: 10, cursor: "pointer", textAlign: "center",
                background: role === r && !customRole ? "rgba(124,58,237,0.18)" : "rgba(255,255,255,0.02)",
                border: role === r && !customRole ? "1px solid #7c3aed" : "1px solid rgba(255,255,255,0.06)",
                color: role === r && !customRole ? "#c4b5fd" : "#64748b",
                fontSize: 13, fontWeight: 500, transition: "all 0.2s",
              }}>{r}</button>
            ))}
          </div>
          <input
            value={customRole}
            onChange={(e) => { setCustomRole(e.target.value); setRole(""); }}
            placeholder="Or type a custom role (e.g. ML Engineer, DevOps)..."
            style={{
              width: "100%", padding: "12px 16px", borderRadius: 10,
              background: "rgba(124,58,237,0.06)", border: "1px solid rgba(124,58,237,0.25)",
              color: "#e2e8f0", fontSize: 14,
            }}
          />
        </div>

        {error && (
          <div style={{
            background: "rgba(239,68,68,0.08)", border: "1px solid rgba(239,68,68,0.25)",
            borderRadius: 8, padding: "10px 14px", color: "#fca5a5", fontSize: 13, marginBottom: 16,
          }}>❌ {error}</div>
        )}

        <button onClick={handleSubmit} disabled={loading || (!file) || (!role && !customRole)} style={{
          width: "100%", padding: 15, borderRadius: 12, border: "none", fontSize: 16, fontWeight: 700,
          cursor: loading || !file || (!role && !customRole) ? "not-allowed" : "pointer",
          background: loading || !file || (!role && !customRole)
            ? "rgba(124,58,237,0.25)"
            : "linear-gradient(135deg, #7c3aed, #06b6d4)",
          color: "#fff", transition: "all 0.2s",
          boxShadow: !loading && file ? "0 0 28px rgba(124,58,237,0.4)" : "none",
        }}>
          {loading ? "⏳  Analyzing Resume..." : "🎯  Screen Resume"}
        </button>
      </div>

      {/* Skeleton Loader */}
      {loading && (
        <div style={{ ...card, marginBottom: 24 }}>
          {[100, 60, 80, 90, 70].map((w, i) => (
            <div key={i} style={{
              height: 14, borderRadius: 6, marginBottom: 14,
              background: "linear-gradient(90deg,#1e293b,#334155,#1e293b)",
              backgroundSize: "200% 100%", animation: "shimmer 1.5s infinite",
              width: `${w}%`,
            }} />
          ))}
        </div>
      )}

      {/* Results */}
      {result && !loading && (
        <>
          {/* ATS Score Card */}
          <div style={{
            ...card, marginBottom: 16, display: "flex", alignItems: "center",
            gap: 24, flexWrap: "wrap",
          }}>
            <div style={{
              width: 110, height: 110, borderRadius: "50%", flexShrink: 0,
              border: `4px solid ${scoreColor}`,
              display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
              boxShadow: `0 0 24px ${scoreColor}44`,
            }}>
              <span style={{ fontSize: 26, fontWeight: 800, color: scoreColor }}>
                {result.ats_score}%
              </span>
              <span style={{ fontSize: 10, color: "#64748b", marginTop: 2 }}>ATS SCORE</span>
            </div>
            <div style={{ flex: 1 }}>
              <h3 style={{ fontSize: 18, fontWeight: 700, marginBottom: 6, color: "#e2e8f0" }}>
                {result.ats_score >= 75 ? "🎉 Great Match!" : result.ats_score >= 50 ? "⚠️ Average Match" : "❌ Poor Match"}
              </h3>
              <p style={{ color: "#64748b", fontSize: 14, lineHeight: 1.6 }}>
                {result.ats_score >= 75
                  ? "Your resume is a strong match for this role. A few tweaks can make it perfect."
                  : result.ats_score >= 50
                  ? "Your resume partially matches. Add missing skills to improve your score."
                  : "Your resume needs significant improvements for this role."}
              </p>
              <div style={{ marginTop: 10 }}>
                <span style={{
                  padding: "4px 14px", borderRadius: 999, fontSize: 12, fontWeight: 600,
                  background: "rgba(124,58,237,0.15)", border: "1px solid rgba(124,58,237,0.3)",
                  color: "#c4b5fd",
                }}>
                  Source: {result.source}
                </span>
              </div>
            </div>
          </div>

          {/* Three columns */}
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))", gap: 16, marginBottom: 16 }}>

            {/* Required Skills */}
            <div style={card}>
              <h3 style={{ fontSize: 14, fontWeight: 600, color: "#94a3b8", marginBottom: 14, display: "flex", alignItems: "center", gap: 6 }}>
                🎯 Required Skills
              </h3>
              <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
                {result.required_skills.map((s) => (
                  <span key={s} style={{
                    padding: "4px 10px", borderRadius: 999, fontSize: 12,
                    background: "rgba(16,185,129,0.12)", border: "1px solid rgba(16,185,129,0.3)",
                    color: "#34d399",
                  }}>{s}</span>
                ))}
              </div>
            </div>

            {/* Missing Skills */}
            <div style={card}>
              <h3 style={{ fontSize: 14, fontWeight: 600, color: "#94a3b8", marginBottom: 14, display: "flex", alignItems: "center", gap: 6 }}>
                ❌ Missing Skills
              </h3>
              {result.missing_skills.length === 0 ? (
                <p style={{ color: "#34d399", fontSize: 13 }}>✅ No missing skills! Great job.</p>
              ) : (
                <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
                  {result.missing_skills.map((s) => (
                    <span key={s} style={{
                      padding: "4px 10px", borderRadius: 999, fontSize: 12,
                      background: "rgba(239,68,68,0.12)", border: "1px solid rgba(239,68,68,0.3)",
                      color: "#f87171",
                    }}>{s}</span>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* AI Suggestions */}
          <div style={card}>
            <h3 style={{ fontSize: 14, fontWeight: 600, color: "#94a3b8", marginBottom: 16 }}>
              🤖 AI Suggestions
            </h3>
            <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
              {result.ai_suggestions.map((s, i) => (
                <div key={i} style={{
                  display: "flex", gap: 12, alignItems: "flex-start",
                  background: "rgba(124,58,237,0.05)", border: "1px solid rgba(124,58,237,0.15)",
                  borderRadius: 10, padding: "12px 14px",
                }}>
                  <span style={{
                    minWidth: 24, height: 24, borderRadius: "50%", fontSize: 11, fontWeight: 700,
                    background: "rgba(124,58,237,0.25)", color: "#c4b5fd",
                    display: "flex", alignItems: "center", justifyContent: "center",
                  }}>{i + 1}</span>
                  <p style={{ color: "#94a3b8", fontSize: 13, lineHeight: 1.6 }}>{s}</p>
                </div>
              ))}
            </div>
          </div>
        </>
      )}
    </main>
  );
}

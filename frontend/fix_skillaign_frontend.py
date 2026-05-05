import os

files = {}

# ============================================================
# ENVIRONMENT
# ============================================================
files[".env.local"] = "NEXT_PUBLIC_API_URL=http://localhost:8001/api/v1\n"

# ============================================================
# GLOBAL CSS
# ============================================================
files["app/globals.css"] = """@tailwind base;
@tailwind components;
@tailwind utilities;

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

body {
  background: #050818;
  color: #e2e8f0;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  min-height: 100vh;
}

::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #0a0f1e; }
::-webkit-scrollbar-thumb { background: #7c3aed; border-radius: 10px; }

@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(24px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes pulse-glow {
  0%, 100% { box-shadow: 0 0 20px rgba(124,58,237,0.4); }
  50% { box-shadow: 0 0 40px rgba(124,58,237,0.8); }
}
@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
"""

# ============================================================
# ROOT LAYOUT
# ============================================================
files["app/layout.tsx"] = """\
import type { Metadata } from "next";
import "./globals.css";
import Navbar from "@/components/layout/Navbar";

export const metadata: Metadata = {
  title: "SkillAlign — AI Resume Screener",
  description: "Intelligent Resume Screening and ATS Scoring powered by AI",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <Navbar />
        {children}
      </body>
    </html>
  );
}
"""

# ============================================================
# NAVBAR
# ============================================================
files["components/layout/Navbar.tsx"] = """\
"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";

export default function Navbar() {
  const path = usePathname();
  const links = [
    { href: "/", label: "Home" },
    { href: "/screener", label: "Screener" },
    { href: "/docs", label: "Docs" },
  ];

  return (
    <nav style={{
      position: "fixed", top: 0, left: 0, right: 0, zIndex: 999,
      borderBottom: "1px solid rgba(124,58,237,0.2)",
      background: "rgba(5,8,24,0.85)", backdropFilter: "blur(20px)",
    }}>
      <div style={{
        maxWidth: 1100, margin: "0 auto", padding: "0 24px", height: 64,
        display: "flex", alignItems: "center", justifyContent: "space-between",
      }}>
        <Link href="/" style={{ textDecoration: "none", display: "flex", alignItems: "center", gap: 10 }}>
          <div style={{
            width: 34, height: 34, borderRadius: 10,
            background: "linear-gradient(135deg, #7c3aed, #06b6d4)",
            display: "flex", alignItems: "center", justifyContent: "center",
            fontSize: 16, boxShadow: "0 0 16px rgba(124,58,237,0.5)",
          }}>🎯</div>
          <span style={{ fontWeight: 700, fontSize: 18, color: "#fff" }}>
            Skill<span style={{ color: "#7c3aed" }}>Align</span>
          </span>
        </Link>
        <div style={{ display: "flex", gap: 4, alignItems: "center" }}>
          {links.map((l) => (
            <Link key={l.href} href={l.href} style={{
              padding: "7px 16px", borderRadius: 8, fontSize: 14, textDecoration: "none",
              fontWeight: path === l.href ? 600 : 400,
              color: path === l.href ? "#c4b5fd" : "#94a3b8",
              background: path === l.href ? "rgba(124,58,237,0.15)" : "transparent",
              border: path === l.href ? "1px solid rgba(124,58,237,0.3)" : "1px solid transparent",
            }}>{l.label}</Link>
          ))}
          <Link href="/screener" style={{
            marginLeft: 8, padding: "7px 18px", borderRadius: 8, fontSize: 14,
            fontWeight: 600, textDecoration: "none", color: "#fff",
            background: "linear-gradient(135deg, #7c3aed, #06b6d4)",
            boxShadow: "0 0 16px rgba(124,58,237,0.35)",
          }}>Launch →</Link>
        </div>
      </div>
    </nav>
  );
}
"""

# ============================================================
# LANDING PAGE
# ============================================================
files["app/page.tsx"] = """\
"use client";
import Link from "next/link";

const features = [
  { icon: "🤖", title: "AI-Powered Screening", desc: "Uses Flan-T5 AI model to analyze resumes and provide intelligent feedback on skills and experience." },
  { icon: "📊", title: "ATS Score", desc: "Instantly calculate ATS compatibility score by comparing your resume against job role requirements." },
  { icon: "❌", title: "Missing Skills Detection", desc: "Identifies exactly which skills are missing from your resume for the target job role." },
  { icon: "💡", title: "Smart Suggestions", desc: "Get actionable AI suggestions to improve your resume and increase your chances of getting hired." },
  { icon: "📄", title: "PDF & DOCX Support", desc: "Upload your resume in PDF or Word format — we extract and analyze the content automatically." },
  { icon: "🎯", title: "Role-Based Analysis", desc: "Supports Data Analyst, Data Scientist, Web Developer, AI Engineer and more job roles." },
];

const roles = ["Data Analyst", "Data Scientist", "Web Developer", "AI Engineer"];

export default function LandingPage() {
  return (
    <main style={{ paddingTop: 64 }}>

      {/* HERO */}
      <section style={{
        minHeight: "90vh", display: "flex", flexDirection: "column",
        alignItems: "center", justifyContent: "center",
        textAlign: "center", padding: "60px 24px 40px",
        background: "radial-gradient(ellipse 80% 50% at 50% 0%, rgba(124,58,237,0.18) 0%, transparent 70%)",
        position: "relative", overflow: "hidden",
      }}>
        <div style={{
          position: "absolute", top: "15%", left: "10%", width: 300, height: 300,
          borderRadius: "50%", background: "rgba(124,58,237,0.08)", filter: "blur(80px)", pointerEvents: "none",
        }} />
        <div style={{
          position: "absolute", top: "20%", right: "10%", width: 250, height: 250,
          borderRadius: "50%", background: "rgba(6,182,212,0.08)", filter: "blur(80px)", pointerEvents: "none",
        }} />

        <div style={{
          display: "inline-flex", alignItems: "center", gap: 6,
          background: "rgba(124,58,237,0.12)", border: "1px solid rgba(124,58,237,0.35)",
          borderRadius: 999, padding: "6px 16px", fontSize: 13, color: "#c4b5fd", marginBottom: 28,
          animation: "fadeInUp 0.6s ease both",
        }}>
          🎯 Intelligent Resume Screening & ATS Scoring
        </div>

        <h1 style={{
          fontSize: "clamp(2.2rem, 5.5vw, 4rem)", fontWeight: 800,
          lineHeight: 1.12, letterSpacing: "-1px", marginBottom: 20, maxWidth: 780,
          animation: "fadeInUp 0.6s 0.1s ease both",
        }}>
          Screen Resumes with{" "}
          <span style={{
            background: "linear-gradient(135deg, #a78bfa, #06b6d4)",
            WebkitBackgroundClip: "text", WebkitTextFillColor: "transparent",
          }}>AI Precision</span>
        </h1>

        <p style={{
          fontSize: 16, color: "#475569", maxWidth: 520, lineHeight: 1.7,
          marginBottom: 40, margin: "0 auto 40px",
          animation: "fadeInUp 0.6s 0.3s ease both",
        }}>
          Upload any resume, enter a job role, and instantly get ATS score,
          missing skills, and AI-powered suggestions to improve your resume.
        </p>

        <div style={{ display: "flex", gap: 14, justifyContent: "center", flexWrap: "wrap" }}>
          <Link href="/screener" style={{
            padding: "14px 36px", borderRadius: 12,
            background: "linear-gradient(135deg, #7c3aed, #06b6d4)",
            color: "#fff", fontWeight: 700, fontSize: 16, textDecoration: "none",
            boxShadow: "0 0 32px rgba(124,58,237,0.45)",
            animation: "pulse-glow 2s ease-in-out infinite",
          }}>
            🎯 Screen Resume →
          </Link>
          <Link href="/docs" style={{
            padding: "14px 36px", borderRadius: 12,
            border: "1px solid rgba(124,58,237,0.3)",
            color: "#94a3b8", fontWeight: 500, fontSize: 16, textDecoration: "none",
            background: "rgba(124,58,237,0.05)",
          }}>
            View Docs
          </Link>
        </div>
      </section>

      {/* STATS */}
      <section style={{ padding: "0 24px 80px", maxWidth: 1100, margin: "0 auto" }}>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: 16 }}>
          {[
            { value: "4+", label: "Job Roles Supported", icon: "💼" },
            { value: "100%", label: "Free to Use", icon: "🆓" },
            { value: "ATS", label: "Score Calculation", icon: "📊" },
            { value: "AI", label: "Smart Suggestions", icon: "🤖" },
          ].map((s) => (
            <div key={s.label} style={{
              background: "rgba(124,58,237,0.06)", border: "1px solid rgba(124,58,237,0.2)",
              borderRadius: 16, padding: "28px 20px", textAlign: "center",
            }}>
              <div style={{ fontSize: 28, marginBottom: 8 }}>{s.icon}</div>
              <div style={{
                fontSize: 36, fontWeight: 800,
                background: "linear-gradient(135deg, #a78bfa, #06b6d4)",
                WebkitBackgroundClip: "text", WebkitTextFillColor: "transparent",
              }}>{s.value}</div>
              <div style={{ fontSize: 13, color: "#64748b", marginTop: 4 }}>{s.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* FEATURES */}
      <section style={{ padding: "0 24px 80px", maxWidth: 1100, margin: "0 auto" }}>
        <h2 style={{ fontSize: "clamp(1.6rem, 3vw, 2.2rem)", fontWeight: 700, textAlign: "center", marginBottom: 12 }}>
          Everything You Need
        </h2>
        <p style={{ textAlign: "center", color: "#475569", marginBottom: 48, fontSize: 15 }}>
          A complete AI-powered resume screening pipeline
        </p>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))", gap: 20 }}>
          {features.map((f) => (
            <div key={f.title} style={{
              background: "rgba(255,255,255,0.02)", border: "1px solid rgba(124,58,237,0.15)",
              borderRadius: 16, padding: "28px 24px",
            }}>
              <div style={{
                width: 48, height: 48, borderRadius: 12, fontSize: 22,
                background: "rgba(124,58,237,0.15)", border: "1px solid rgba(124,58,237,0.25)",
                display: "flex", alignItems: "center", justifyContent: "center", marginBottom: 16,
              }}>{f.icon}</div>
              <h3 style={{ fontSize: 16, fontWeight: 600, marginBottom: 8, color: "#e2e8f0" }}>{f.title}</h3>
              <p style={{ fontSize: 14, color: "#64748b", lineHeight: 1.65 }}>{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* SUPPORTED ROLES */}
      <section style={{ padding: "0 24px 80px", maxWidth: 1100, margin: "0 auto" }}>
        <div style={{
          background: "linear-gradient(135deg, rgba(124,58,237,0.15), rgba(6,182,212,0.1))",
          border: "1px solid rgba(124,58,237,0.25)", borderRadius: 20, padding: "60px 40px", textAlign: "center",
        }}>
          <h2 style={{ fontSize: "clamp(1.5rem, 3vw, 2rem)", fontWeight: 700, marginBottom: 12 }}>
            Supported Job Roles
          </h2>
          <p style={{ color: "#64748b", marginBottom: 32, fontSize: 15 }}>
            Instantly analyze resumes for these roles
          </p>
          <div style={{ display: "flex", gap: 12, justifyContent: "center", flexWrap: "wrap", marginBottom: 36 }}>
            {roles.map((r) => (
              <span key={r} style={{
                padding: "10px 24px", borderRadius: 999, fontSize: 14, fontWeight: 500,
                background: "rgba(124,58,237,0.15)", border: "1px solid rgba(124,58,237,0.3)",
                color: "#c4b5fd",
              }}>{r}</span>
            ))}
          </div>
          <Link href="/screener" style={{
            padding: "14px 44px", borderRadius: 12,
            background: "linear-gradient(135deg, #7c3aed, #06b6d4)",
            color: "#fff", fontWeight: 700, fontSize: 16, textDecoration: "none",
            boxShadow: "0 0 32px rgba(124,58,237,0.4)",
          }}>
            Start Screening →
          </Link>
        </div>
      </section>

      {/* FOOTER */}
      <footer style={{
        borderTop: "1px solid rgba(124,58,237,0.15)", padding: "32px 24px",
        textAlign: "center", color: "#334155", fontSize: 14,
      }}>
        <p>SkillAlign — Built with Next.js + FastAPI + Flan-T5 AI Model</p>
      </footer>
    </main>
  );
}
"""

# ============================================================
# SCREENER PAGE (Main App)
# ============================================================
files["app/screener/page.tsx"] = """\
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
"""

# ============================================================
# DOCS PAGE
# ============================================================
files["app/docs/page.tsx"] = """\
"use client";

const sections = [
  { title: "How It Works", icon: "🧠", content: "SkillAlign uses the Flan-T5 AI model to analyze your resume against job role requirements. Upload a PDF or DOCX file, select a role, and get instant results." },
  { title: "ATS Score", icon: "📊", content: "The ATS (Applicant Tracking System) score shows how well your resume matches the job role. It compares your resume keywords against required skills using CountVectorizer." },
  { title: "Missing Skills", icon: "❌", content: "We compare your resume content against required skills for the role and show exactly which skills are missing so you can add them." },
  { title: "AI Suggestions", icon: "🤖", content: "Rule-based and AI-generated suggestions help you improve your resume by adding projects, experience, action verbs, and measurable achievements." },
  { title: "Supported Formats", icon: "📄", content: "Upload PDF files (extracted using pdfplumber) or DOCX files (extracted using python-docx). Both formats are fully supported." },
  { title: "API Endpoints", icon: "🔌", content: "POST /api/v1/screen — Screen a resume. Send multipart form with 'file' (PDF/DOCX) and 'role' (job role string). Returns ATS score, required skills, missing skills, and AI suggestions." },
];

export default function DocsPage() {
  return (
    <main style={{ paddingTop: 80, maxWidth: 800, margin: "0 auto", padding: "80px 24px 60px" }}>
      <h1 style={{ fontSize: "clamp(1.6rem,3vw,2.2rem)", fontWeight: 800, letterSpacing: "-0.5px", marginBottom: 8 }}>
        Documentation
      </h1>
      <p style={{ color: "#64748b", marginBottom: 48, fontSize: 15 }}>
        How SkillAlign works under the hood.
      </p>
      <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
        {sections.map((s, i) => (
          <div key={s.title} style={{
            background: "rgba(255,255,255,0.02)", border: "1px solid rgba(124,58,237,0.18)",
            borderRadius: 14, padding: "22px 24px", display: "flex", gap: 18,
          }}>
            <div style={{
              width: 42, height: 42, flexShrink: 0, borderRadius: 10, fontSize: 20,
              background: "rgba(124,58,237,0.15)", border: "1px solid rgba(124,58,237,0.25)",
              display: "flex", alignItems: "center", justifyContent: "center",
            }}>{s.icon}</div>
            <div>
              <h3 style={{ fontSize: 15, fontWeight: 600, marginBottom: 6, color: "#c4b5fd" }}>
                {i + 1}. {s.title}
              </h3>
              <p style={{ color: "#64748b", lineHeight: 1.7, fontSize: 14 }}>{s.content}</p>
            </div>
          </div>
        ))}
      </div>
    </main>
  );
}
"""

# Write all files
for filepath, content in files.items():
    dirpath = os.path.dirname(filepath)
    if dirpath:
        os.makedirs(dirpath, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅  {filepath}")

print("\n🎉  SkillAlign frontend ready! Run: npm run dev")
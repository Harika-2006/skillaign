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

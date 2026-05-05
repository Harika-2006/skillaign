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

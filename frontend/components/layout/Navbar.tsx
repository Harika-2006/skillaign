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

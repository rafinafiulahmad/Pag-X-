// frontend/src/LandingPage.jsx
import React, { useState } from 'react';

const FEATURES = [
  { icon: '🗺️', title: 'National Digital Twin', desc: 'High-fidelity Leaflet map canvas rendering live climate hazards across all 64 districts in Bangladesh.', tag: 'GIS Engine' },
  { icon: '🔮', title: '2035 Scenario Simulator', desc: 'Predictive physics-informed algorithms modeling A/B action tracks, lives protected, and crop ROI.', tag: 'Future Projection' },
  { icon: '🇺🇳', title: 'UN SDG Tracking Engine', desc: 'Direct, mathematical alignment with Sustainable Development Goals 1, 3, 9, 11, and 13.', tag: 'Global Compliance' },
  { icon: '📢', title: 'Emergency Alert Hub', desc: 'Context-aware disaster advisory generator featuring browser-native client-side Bangla Text-to-Speech warnings.', tag: 'Community TTS' },
  { icon: '✨', title: 'AIGC Content Studio', desc: 'Google Gemini AI prompt sandbox creating multi-modal awareness campaigns and press releases on-the-fly.', tag: 'GenAI Core' },
  { icon: '🛡️', title: 'Physics Telemetry Fallback', desc: 'Thread-safe agroclimatic cache daemons providing uninterrupted hazard calculations during connectivity drops.', tag: 'Resilience' },
];

const METRICS = [
  { val: '64', label: 'Districts Covered', desc: 'Sync database records' },
  { val: '19.3ms', label: 'API Response Speed', desc: 'Low-latency edge feed' },
  { val: '45.2M', label: 'Expected Beneficiaries', desc: 'BBS census aligned' },
  { val: '7:1', label: 'Humanitarian ROI', desc: 'Early warning savings' },
];

export default function LandingPage({ onEnterDashboard }) {
  const [showLoginModal, setShowLoginModal] = useState(false);
  const [form, setForm] = useState({ username: 'admin', password: 'Admin@1234' });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function handleLoginSubmit(e) {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      const res = await fetch('/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || 'Login failed');
      localStorage.setItem('pagx_token', data.token);
      localStorage.setItem('pagx_user', JSON.stringify(data.user));
      onEnterDashboard(data.user);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-pagx-bg text-slate-100 relative overflow-x-hidden font-sans select-none font-sans">
      {/* Grid Overlay */}
      <div className="absolute inset-0 bg-grid-pattern bg-[size:50px_50px] opacity-20 pointer-events-none z-0" />
      {/* Glowing atmospheric circles */}
      <div className="absolute top-[-10%] left-[-10%] w-[600px] h-[600px] bg-pagx-accent/10 rounded-full blur-[140px] pointer-events-none" />
      <div className="absolute bottom-[20%] right-[-10%] w-[500px] h-[500px] bg-pagx-blue/10 rounded-full blur-[140px] pointer-events-none" />

      {/* ─── NAVBAR ───────────────────────────────────────────────────────────── */}
      <header className="relative z-10 border-b border-pagx-border/80 bg-pagx-bg/60 backdrop-blur-md sticky top-0">
        <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-pagx-accent to-pagx-blue flex items-center justify-center text-xl shadow-lg shadow-pagx-accent/10">
              🌍
            </div>
            <div>
              <span className="text-xl font-black text-white tracking-tight">PAG-X</span>
              <span className="text-[10px] text-pagx-accent font-mono block tracking-widest uppercase">Climate Intelligence</span>
            </div>
          </div>

          <div className="flex items-center gap-6">
            <span className="text-xs text-slate-400 font-mono hidden md:inline-flex items-center gap-1.5 bg-pagx-surface border border-pagx-border px-3 py-1 rounded-full">
              <span className="w-1.5 h-1.5 rounded-full bg-pagx-accent animate-pulse" />
              v4.1-RC1 Active
            </span>
            <button
              onClick={() => setShowLoginModal(true)}
              className="bg-pagx-accent hover:bg-emerald-400 text-slate-950 font-black text-xs px-5 py-2.5 rounded-xl shadow-lg shadow-pagx-accent/25 hover:shadow-pagx-accent/40 hover:-translate-y-0.5 transition-all duration-300 flex items-center gap-2"
            >
              🚀 Go to Dashboard
            </button>
          </div>
        </div>
      </header>

      {/* ─── HERO SECTION ─────────────────────────────────────────────────────── */}
      <section className="relative z-10 max-w-7xl mx-auto px-6 pt-20 pb-16 flex flex-col items-center text-center">
        <div className="inline-flex items-center gap-2 bg-pagx-accentGlow border border-pagx-accent/30 text-pagx-accent text-xs font-semibold px-4 py-1.5 rounded-full mb-8 animate-fade-in">
          <span className="w-1.5 h-1.5 rounded-full bg-pagx-accent animate-pulse" />
          AIGC for Future Global Challenge 2026 Submission
        </div>

        <h1 className="text-4xl sm:text-6xl font-black text-white leading-tight tracking-tight max-w-4xl mb-6">
          Predictive Anticipatory Governance for <span className="text-transparent bg-clip-text bg-gradient-to-r from-pagx-accent to-pagx-blue">Climate Adaptation</span>
        </h1>

        <p className="text-slate-400 text-sm sm:text-base max-w-2xl leading-relaxed mb-12">
          PAG-X is the institutional-grade Digital Twin of Bangladesh, fusing real-time weather sensors, decadal CRED registries, and Google Gemini models into actionable early-warning pathways.
        </p>

        <div className="flex flex-col sm:flex-row gap-4 mb-20">
          <button
            onClick={() => setShowLoginModal(true)}
            className="px-8 py-4 bg-pagx-accent hover:bg-emerald-400 text-slate-950 text-sm font-black rounded-xl shadow-xl shadow-pagx-accent/20 hover:shadow-pagx-accent/30 hover:-translate-y-0.5 transition-all duration-300 flex items-center justify-center gap-2"
          >
            📊 Access Live Dashboard
          </button>
          <a
            href="#capabilities"
            className="px-8 py-4 bg-pagx-surface border border-pagx-border hover:bg-pagx-border text-slate-300 text-sm font-bold rounded-xl transition-all flex items-center justify-center"
          >
            🔍 Explore Capabilities
          </a>
        </div>

        {/* ─── METRIC ROW ──────────────────────────────────────────────────────── */}
        <div className="w-full grid grid-cols-2 lg:grid-cols-4 gap-4 p-8 border border-pagx-border/80 rounded-3xl bg-pagx-surface/30 backdrop-blur-md shadow-2xl relative overflow-hidden">
          <div className="absolute inset-0 bg-gradient-to-r from-pagx-accent/5 to-transparent pointer-events-none" />
          {METRICS.map((m, idx) => (
            <div key={idx} className="text-center p-4 border-r border-pagx-border/50 last:border-0">
              <div className="text-3xl font-black text-white tracking-tight mb-1">{m.val}</div>
              <div className="text-xs font-bold text-pagx-accent mb-0.5 font-mono">{m.label}</div>
              <div className="text-[10px] text-slate-500">{m.desc}</div>
            </div>
          ))}
        </div>
      </section>

      {/* ─── CAPABILITIES GRID ────────────────────────────────────────────────── */}
      <section id="capabilities" className="relative z-10 max-w-7xl mx-auto px-6 py-20 border-t border-pagx-border/50">
        <div className="text-center mb-16">
          <h2 className="text-xs font-black text-pagx-accent uppercase tracking-widest font-mono mb-2">Technical Foundations</h2>
          <h3 className="text-3xl font-black text-white">Platform Core Ecosystem</h3>
          <p className="text-slate-400 text-xs max-w-md mx-auto mt-2">Explore the high-fidelity features powering Bangladesh's premier climate analytics digital twin.</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {FEATURES.map((f, idx) => (
            <div key={idx} className="bg-pagx-surface/40 border border-pagx-border/80 rounded-2xl p-6 hover:border-pagx-accent/50 hover:bg-pagx-surface/60 transition-all duration-300 flex flex-col group relative overflow-hidden">
              <div className="absolute top-3 right-3 bg-pagx-accentGlow text-pagx-accent text-[8px] font-mono font-bold px-2 py-0.5 rounded uppercase">
                {f.tag}
              </div>
              <div className="w-12 h-12 bg-pagx-bg rounded-xl flex items-center justify-center text-xl mb-5 group-hover:scale-110 transition duration-300 border border-pagx-border">
                {f.icon}
              </div>
              <h4 className="text-sm font-bold text-white mb-2">{f.title}</h4>
              <p className="text-xs text-slate-400 leading-relaxed flex-1">{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* ─── FOOTER ───────────────────────────────────────────────────────────── */}
      <footer className="relative z-10 border-t border-pagx-border/80 bg-pagx-bg/80 py-10 text-center">
        <div className="max-w-7xl mx-auto px-6 flex flex-col md:flex-row justify-between items-center gap-6">
          <div className="flex items-center gap-2">
            <span className="text-sm font-black text-white">PAG-X</span>
            <span className="text-slate-600 text-xs font-mono">v4.1 · © 2026 Bangladesh Climate Tech project</span>
          </div>
          <div className="flex gap-4 text-xs text-slate-500 font-mono">
            <span>Powered by Google Gemini AI</span>
            <span>·</span>
            <span>Mitigation Grade</span>
          </div>
        </div>
      </footer>

      {/* ─── SECURE SIGN IN MODAL ──────────────────────────────────────────────── */}
      {showLoginModal && (
        <div className="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="w-full max-w-md bg-pagx-surface border border-pagx-border rounded-3xl p-8 shadow-2xl relative animate-scale-up">
            {/* Close Button */}
            <button
              onClick={() => setShowLoginModal(false)}
              className="absolute top-4 right-4 text-slate-400 hover:text-white transition text-lg"
            >
              ✕
            </button>

            <div className="text-center mb-6">
              <div className="flex items-center justify-center gap-2 mb-2">
                <span className="text-xl">🔐</span>
                <h3 className="text-lg font-black text-white">Administrative Portal</h3>
              </div>
              <p className="text-xs text-slate-400">Predictive Anticipatory Governance Credentials</p>
            </div>

            {error && (
              <div className="mb-4 bg-red-950/40 border border-red-800/50 text-red-400 rounded-xl p-3 text-xs flex items-start gap-2">
                <span>⚠️</span>
                <span>{error}</span>
              </div>
            )}

            <form onSubmit={handleLoginSubmit} className="space-y-4">
              <div>
                <label className="block text-[10px] font-semibold text-slate-400 mb-1.5 uppercase tracking-wider">Username</label>
                <input
                  type="text"
                  required
                  value={form.username}
                  onChange={e => setForm({ ...form, username: e.target.value })}
                  className="w-full bg-pagx-bg border border-pagx-border rounded-xl px-4 py-3 text-xs text-slate-100 focus:outline-none focus:ring-2 focus:ring-pagx-accent/50 focus:border-pagx-accent transition-all"
                />
              </div>
              <div>
                <label className="block text-[10px] font-semibold text-slate-400 mb-1.5 uppercase tracking-wider">Password</label>
                <input
                  type="password"
                  required
                  value={form.password}
                  onChange={e => setForm({ ...form, password: e.target.value })}
                  className="w-full bg-pagx-bg border border-pagx-border rounded-xl px-4 py-3 text-xs text-slate-100 focus:outline-none focus:ring-2 focus:ring-pagx-accent/50 focus:border-pagx-accent transition-all"
                />
              </div>
              <button
                type="submit"
                disabled={loading}
                className="w-full bg-pagx-accent hover:bg-emerald-400 disabled:opacity-50 text-slate-950 font-black text-xs py-3.5 rounded-xl transition-all shadow-md shadow-pagx-accent/20 hover:shadow-pagx-accent/30 flex items-center justify-center gap-2"
              >
                {loading ? 'Authenticating...' : '🔓 Enter Dashboard'}
              </button>
            </form>

            <div className="mt-5 border-t border-pagx-border/80 pt-4">
              <p className="text-[10px] text-slate-500 font-semibold uppercase tracking-wider text-center mb-2">Pre-Filled Credentials</p>
              <div className="grid grid-cols-2 gap-2 bg-pagx-bg/50 border border-pagx-border/80 rounded-xl p-3 text-center">
                <div>
                  <p className="text-[9px] text-slate-500">Username</p>
                  <p className="font-mono text-pagx-accent text-xs font-bold">admin</p>
                </div>
                <div>
                  <p className="text-[9px] text-slate-500">Password</p>
                  <p className="font-mono text-pagx-accent text-xs font-bold">Admin@1234</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

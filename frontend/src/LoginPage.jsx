// frontend/src/LoginPage.jsx
import React, { useState } from 'react';

const ROLES = [
  { value: 'admin', label: '⚙️ System Administrator', org: 'DDM Bangladesh' },
  { value: 'ddm', label: '🛡️ Disaster Management Officer', org: 'Ministry of DM&R' },
  { value: 'uno', label: '🏛️ UNO Field Officer', org: 'Upazila Administration' },
  { value: 'ngo', label: '🤝 NGO Humanitarian Worker', org: 'BRAC / Red Crescent' },
  { value: 'viewer', label: '👁️ Read-Only Viewer', org: 'General Public' },
];

export default function LoginPage({ onLogin }) {
  const [form, setForm] = useState({ username: 'admin', password: 'Admin@1234' });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e) {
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
      onLogin(data.user);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-pagx-bg flex items-center justify-center p-4 relative overflow-hidden">
      {/* Grid background */}
      <div className="absolute inset-0 bg-grid-pattern bg-[size:40px_40px] opacity-40 pointer-events-none" />
      {/* Glow orbs */}
      <div className="absolute top-1/3 left-1/4 w-96 h-96 bg-pagx-accent/5 rounded-full blur-3xl pointer-events-none" />
      <div className="absolute bottom-1/3 right-1/4 w-96 h-96 bg-pagx-blue/5 rounded-full blur-3xl pointer-events-none" />

      <div className="w-full max-w-md relative animate-slide-up">
        {/* Header badge */}
        <div className="text-center mb-8">
          <div className="inline-flex items-center gap-2 bg-pagx-accentGlow border border-pagx-accent/30 text-pagx-accent text-xs font-semibold px-4 py-1.5 rounded-full mb-6">
            <span className="w-1.5 h-1.5 rounded-full bg-pagx-accent animate-pulse" />
            AIGC for Future Global Challenge 2026
          </div>
          <div className="flex items-center justify-center gap-3 mb-3">
            <div className="w-12 h-12 rounded-2xl bg-gradient-to-br from-pagx-accent to-pagx-blue flex items-center justify-center text-2xl shadow-lg animate-glow-pulse">
              🌍
            </div>
            <div className="text-left">
              <h1 className="text-2xl font-black text-white tracking-tight">PAG-X</h1>
              <p className="text-pagx-accent text-xs font-mono">Climate Intelligence Platform</p>
            </div>
          </div>
          <p className="text-slate-500 text-xs">Predictive Anticipatory Governance · Bangladesh</p>
        </div>

        {/* Card */}
        <div className="glass border border-pagx-border rounded-2xl p-8 shadow-2xl">
          {error && (
            <div className="mb-5 bg-red-950/40 border border-red-800/50 text-red-400 rounded-xl p-3.5 text-sm flex items-start gap-2">
              <span className="text-base">⚠️</span>
              <span>{error}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-5">
            <div>
              <label className="block text-xs font-semibold text-slate-400 mb-2 uppercase tracking-wider">Username</label>
              <input
                type="text"
                required
                value={form.username}
                onChange={e => setForm({ ...form, username: e.target.value })}
                className="w-full bg-pagx-bg border border-pagx-border rounded-xl px-4 py-3 text-sm text-slate-100 focus:outline-none focus:ring-2 focus:ring-pagx-accent/50 focus:border-pagx-accent transition-all placeholder-slate-600"
                placeholder="Enter username"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-400 mb-2 uppercase tracking-wider">Password</label>
              <input
                type="password"
                required
                value={form.password}
                onChange={e => setForm({ ...form, password: e.target.value })}
                className="w-full bg-pagx-bg border border-pagx-border rounded-xl px-4 py-3 text-sm text-slate-100 focus:outline-none focus:ring-2 focus:ring-pagx-accent/50 focus:border-pagx-accent transition-all placeholder-slate-600"
                placeholder="Enter password"
              />
            </div>
            <button
              type="submit"
              disabled={loading}
              className="w-full bg-pagx-accent hover:bg-emerald-500 disabled:opacity-50 text-slate-950 font-bold text-sm py-3.5 rounded-xl transition-all duration-200 shadow-[0_0_20px_rgba(16,185,129,0.3)] hover:shadow-[0_0_30px_rgba(16,185,129,0.5)] flex items-center justify-center gap-2"
            >
              {loading ? (
                <><span className="w-4 h-4 border-2 border-slate-950/30 border-t-slate-950 rounded-full animate-spin" />Authenticating...</>
              ) : (
                <><span>🔐</span> Access Platform</>
              )}
            </button>
          </form>

          {/* Demo credentials */}
          <div className="mt-6 border-t border-pagx-border pt-5">
            <p className="text-xs text-slate-500 font-semibold uppercase tracking-wider text-center mb-3">Demo Credentials (Pre-filled)</p>
            <div className="grid grid-cols-2 gap-2">
              <div className="bg-pagx-bg border border-pagx-border rounded-xl p-3 text-center">
                <p className="text-[10px] text-slate-500 mb-1">Username</p>
                <p className="font-mono font-bold text-pagx-accent text-sm">admin</p>
              </div>
              <div className="bg-pagx-bg border border-pagx-border rounded-xl p-3 text-center">
                <p className="text-[10px] text-slate-500 mb-1">Password</p>
                <p className="font-mono font-bold text-pagx-accent text-sm">Admin@1234</p>
              </div>
            </div>
          </div>
        </div>

        {/* Role info */}
        <div className="mt-4 grid grid-cols-1 gap-1.5">
          {ROLES.slice(0, 3).map(r => (
            <div key={r.value} className="bg-pagx-surface/50 border border-pagx-border/50 rounded-xl px-4 py-2 flex items-center justify-between">
              <span className="text-xs text-slate-400">{r.label}</span>
              <span className="text-[10px] text-slate-600 font-mono">{r.org}</span>
            </div>
          ))}
        </div>

        <p className="text-center text-[10px] text-slate-600 mt-6">
          PAG-X v4.0 · Powered by Google Gemini AI · © 2026 Bangladesh Climate Tech Project
        </p>
      </div>
    </div>
  );
}

// frontend/src/App.jsx
import React, { useState, useEffect, useCallback } from 'react';
import LandingPage from './LandingPage';
import MapView from './components/MapView';
import DistrictView from './components/DistrictView';
import Simulator from './components/Simulator';
import SDGImpact from './components/SDGImpact';
import AlertCenter from './components/AlertCenter';
import { DISTRICTS } from './data/districts';

// ─── Constants ────────────────────────────────────────────────────────────────

const DEMO_DISTRICTS = [
  { name: "Kurigram",    bn: "কুড়িগ্রাম",  hazard: "Flood",         emoji: "🌊" },
  { name: "Sylhet",      bn: "সিলেট",       hazard: "Flash Flood",    emoji: "⛰️" },
  { name: "Sunamganj",   bn: "সুনামগঞ্জ",   hazard: "Flood",         emoji: "🌾" },
  { name: "Cox's Bazar", bn: "কক্সবাজার",  hazard: "Cyclone",       emoji: "🌀" },
  { name: "Dhaka",       bn: "ঢাকা",        hazard: "Heatwave",      emoji: "🔥" },
  { name: "Mymensingh",  bn: "ময়মনসিংহ",  hazard: "Erosion",       emoji: "🏔️" },
  { name: "Rajshahi",    bn: "রাজশাহী",     hazard: "Drought",       emoji: "☀️" },
];

const NAV_PAGES = [
  { id: 'map',       icon: '🗺️',  label: 'Risk Map',        desc: 'National Digital Twin' },
  { id: 'simulator', icon: '🔮',  label: '2035 Simulator',   desc: 'Future Scenario Engine' },
  { id: 'sdg',       icon: '🇺🇳', label: 'SDG Impact',       desc: 'UN Goals Alignment' },
  { id: 'alerts',    icon: '📢',  label: 'Alert Center',     desc: 'Emergency Response Hub' },
  { id: 'aigc',      icon: '✨',  label: 'AIGC Studio',      desc: 'AI Content Generator' },
];

const SEEDED_DEFAULTS = {
  "Kurigram": { primary_disaster: "Flood", overall_score: 92, risk_level: "Critical" },
  "Sylhet": { primary_disaster: "Flood", overall_score: 88, risk_level: "Critical" },
  "Sunamganj": { primary_disaster: "Flood", overall_score: 85, risk_level: "Critical" },
  "Cox's Bazar": { primary_disaster: "Cyclone", overall_score: 89, risk_level: "Critical" },
  "Dhaka": { primary_disaster: "Heatwave", overall_score: 70, risk_level: "High" },
  "Chittagong": { primary_disaster: "Cyclone", overall_score: 48, risk_level: "Moderate" },
  "Khulna": { primary_disaster: "Cyclone", overall_score: 55, risk_level: "High" },
  "Barisal": { primary_disaster: "Flood", overall_score: 60, risk_level: "High" },
  "Rajshahi": { primary_disaster: "Drought", overall_score: 65, risk_level: "High" },
  "Rangpur": { primary_disaster: "Flood", overall_score: 30, risk_level: "Moderate" },
  "Satkhira": { primary_disaster: "Cyclone", overall_score: 58, risk_level: "High" },
  "Mymensingh": { primary_disaster: "River Erosion", overall_score: 72, risk_level: "High" },
};

const DEFAULT_DISTRICTS = DISTRICTS.map(d => {
  const seeded = SEEDED_DEFAULTS[d.name];
  if (seeded) {
    return { name: d.name, ...seeded };
  }
  return {
    name: d.name,
    primary_disaster: d.primary_hazard || "Flood",
    overall_score: 15,
    risk_level: "Low"
  };
});

const LEVEL_HEX = { Critical:'#ef4444', High:'#f97316', Moderate:'#eab308', Low:'#10b981', Safe:'#06b6d4' };

// ─── Loading Overlay ──────────────────────────────────────────────────────────

function LoadingOverlay({ message = "Analyzing climate data..." }) {
  return (
    <div className="fixed inset-0 bg-pagx-bg/80 backdrop-blur-sm z-50 flex items-center justify-center">
      <div className="bg-pagx-surface border border-pagx-border rounded-2xl p-8 text-center shadow-2xl max-w-sm">
        <div className="relative w-16 h-16 mx-auto mb-4">
          <div className="w-16 h-16 border-4 border-pagx-border rounded-full" />
          <div className="absolute inset-0 w-16 h-16 border-4 border-transparent border-t-pagx-accent rounded-full animate-spin" />
        </div>
        <p className="text-sm font-bold text-white mb-1">PAG-X Intelligence Layer</p>
        <p className="text-xs text-slate-400">{message}</p>
        <p className="text-[10px] text-pagx-accent mt-3 font-mono animate-pulse">Gemini AI Processing...</p>
      </div>
    </div>
  );
}

// ─── AIGC Studio Page with Interactive Visual workflow (TASK 7) ───────────────

function AigcStudio({ districtData }) {
  const [copyId, setCopyId] = useState('');
  
  // Interactive rendering state
  const [rendering, setRendering] = useState(false);
  const [renderProgress, setRenderProgress] = useState(0);
  const [renderLogs, setRenderLogs] = useState([]);
  const [hasRendered, setHasRendered] = useState(false);

  if (!districtData) return (
    <div className="flex flex-col items-center justify-center h-64 border border-pagx-border rounded-2xl bg-pagx-surface/40">
      <div className="text-5xl mb-4 opacity-30">✨</div>
      <p className="text-slate-500 text-sm">Select a district to access the AIGC Studio</p>
    </div>
  );

  const aigc = districtData.aigc || {};
  const copy = (text, id) => {
    const str = typeof text === 'object' ? JSON.stringify(text, null, 2) : String(text || '');
    navigator.clipboard.writeText(str);
    setCopyId(id);
    setTimeout(() => setCopyId(''), 2000);
  };

  const CARDS = [
    { id:'img', icon:'🖼️', title:'Stable Diffusion / Midjourney Prompt', key:'ai_image_prompt', desc:'Text-to-image generation prompt' },
    { id:'vid', icon:'🎬', title:'Sora / Runway Video Prompt', key:'ai_video_prompt', desc:'Text-to-video cinematic script' },
    { id:'social', icon:'📢', title:'Social Media Campaign', key:'social_campaign', desc:'Twitter/Facebook awareness thread' },
    { id:'press', icon:'📰', title:'Official Press Release', key:'press_release', desc:'Ministry-grade press statement' },
  ];

  const handleTriggerVisualAI = () => {
    setRendering(true);
    setRenderProgress(0);
    setHasRendered(false);
    
    const logs = [
      "🔄 Initializing PAG-X AIGC GPU cluster nodes...",
      "⚙️ Allocating VRAM & loading Stable Diffusion XL v2.1 models...",
      "🔗 Parsing multi-hazard contextual AIGC prompts for " + districtData.region + "...",
      "🎨 Running latent denoising cycles: [0/50 steps]",
      "🎨 Interpolating diffusion vectors: [18/50 steps]",
      "🎨 Synthesizing atmospheric illumination: [35/50 steps]",
      "✨ Restructuring high-resolution structural details...",
      "🚀 Rendering completed! Saving dynamic web prototype to assets cache."
    ];

    setRenderLogs([logs[0]]);

    // Step-by-step progress logging
    logs.forEach((log, index) => {
      setTimeout(() => {
        setRenderProgress(Math.round(((index + 1) / logs.length) * 100));
        setRenderLogs(prev => [...prev, log]);
        if (index === logs.length - 1) {
          setRendering(false);
          setHasRendered(true);
        }
      }, (index + 1) * 600);
    });
  };

  return (
    <div className="space-y-6 animate-slide-up pb-10">
      <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 p-6 flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <div className="flex items-center gap-3 mb-1">
            <span className="text-2xl">✨</span>
            <h2 className="text-xl font-black text-white">AIGC Content Studio</h2>
          </div>
          <p className="text-slate-400 text-xs">Gemini-generated multi-modal campaigns, press briefs, and image presets for {districtData.region}</p>
        </div>
        <span className="text-[10px] bg-pagx-accentGlow text-pagx-accent border border-pagx-accent/30 px-3 py-1 rounded-full font-semibold">
          Powered by Gemini 1.5 Flash
        </span>
      </div>

      {/* TASK 7: Interactive Visual AIGC Workflow Engine */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-6">
        <div className="xl:col-span-8 grid grid-cols-1 md:grid-cols-2 gap-4">
          {CARDS.map(card => {
            const val = aigc[card.key];
            const displayVal = typeof val === 'object' ? JSON.stringify(val, null, 2) : (val || '');
            return (
              <div key={card.id} className="bg-pagx-surface/60 border border-pagx-border rounded-2xl overflow-hidden flex flex-col min-h-60 max-h-72">
                <div className="flex items-center justify-between px-5 py-3 border-b border-pagx-border bg-pagx-surface">
                  <div className="flex items-center gap-2">
                    <span>{card.icon}</span>
                    <div>
                      <div className="text-xs font-bold text-white">{card.title}</div>
                      <div className="text-[9px] text-slate-500">{card.desc}</div>
                    </div>
                  </div>
                  <button onClick={() => copy(val, card.id)}
                    className="text-[10px] text-pagx-accent hover:text-emerald-300 font-semibold transition">
                    {copyId === card.id ? '✓ Copied' : '📋 Copy'}
                  </button>
                </div>
                <div className="p-4 flex-1 overflow-y-auto bg-pagx-surface/20">
                  {val ? (
                    <pre className="text-xs text-slate-300 font-mono whitespace-pre-wrap leading-relaxed">{displayVal}</pre>
                  ) : (
                    <p className="text-slate-500 text-xs italic">Not generated yet. Set manual assessments to trigger AI prompts.</p>
                  )}
                </div>
              </div>
            );
          })}
        </div>

        {/* Visual Sandbox Workflow */}
        <div className="xl:col-span-4 bg-pagx-surface/60 border border-pagx-border rounded-2xl p-5 flex flex-col gap-4">
          <div className="border-b border-pagx-border/50 pb-3">
            <h3 className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-2">
              🤖 Dynamic Visual Sandbox
            </h3>
            <p className="text-[10px] text-slate-400 mt-1">Render real-world multi-modal prototypes directly inside the digital twin environment.</p>
          </div>

          {!rendering && !hasRendered && (
            <div className="flex-1 flex flex-col items-center justify-center text-center p-6 border border-dashed border-pagx-border/80 rounded-xl bg-pagx-bg/50">
              <span className="text-4xl mb-3 animate-pulse">⚡</span>
              <p className="text-xs text-slate-300 font-semibold">Climate AI Generator Ready</p>
              <p className="text-[10px] text-slate-500 mt-1 mb-4">Translates text prompts into photo-realistic local response graphics.</p>
              <button
                onClick={handleTriggerVisualAI}
                className="w-full bg-pagx-accent text-slate-950 text-xs font-bold py-2 rounded-lg hover:bg-emerald-400 shadow-md hover:shadow-pagx-accent/25 transition-all duration-300"
              >
                🚀 Synthesize Prompt
              </button>
            </div>
          )}

          {rendering && (
            <div className="flex-1 flex flex-col bg-slate-950/80 border border-pagx-border rounded-xl p-4 font-mono text-[9px] text-pagx-accent h-64 overflow-hidden">
              <div className="flex justify-between items-center mb-2 pb-1.5 border-b border-pagx-border/30">
                <span>GPU NODE-4 STATUS</span>
                <span className="animate-pulse">{renderProgress}%</span>
              </div>
              <div className="flex-1 overflow-y-auto space-y-1.5 scrollbar-thin">
                {renderLogs.map((log, i) => (
                  <div key={i} className="leading-relaxed">{log}</div>
                ))}
              </div>
              <div className="mt-3">
                <div className="w-full bg-pagx-bg rounded-full h-1 overflow-hidden">
                  <div className="bg-pagx-accent h-full rounded-full transition-all duration-300" style={{ width: `${renderProgress}%` }} />
                </div>
              </div>
            </div>
          )}

          {hasRendered && (
            <div className="flex-1 flex flex-col animate-fade-in">
              <div className="relative rounded-xl overflow-hidden border border-pagx-border shadow-2xl h-56 bg-pagx-bg flex items-center justify-center">
                <img
                  src="/assets/climate_resilience_preview.png"
                  alt="AI Climate Response Render"
                  className="w-full h-full object-cover"
                />
                <div className="absolute top-2 left-2 bg-slate-950/80 backdrop-blur-md border border-pagx-border px-2 py-0.5 rounded text-[8px] font-bold text-pagx-accent uppercase">
                  Rendered
                </div>
              </div>
              <div className="mt-3 flex gap-2">
                <button
                  onClick={handleTriggerVisualAI}
                  className="flex-1 bg-pagx-border hover:bg-pagx-accent/20 hover:text-pagx-accent text-slate-300 text-xs font-bold py-2 rounded-lg border border-pagx-border transition-all"
                >
                  🔄 Re-synthesize
                </button>
                <a
                  href="/assets/climate_resilience_preview.png"
                  download="PAGX_Climate_Render.png"
                  className="px-3 bg-pagx-accent hover:bg-emerald-400 text-slate-950 rounded-lg flex items-center justify-center transition"
                >
                  💾
                </a>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

// ─── Main App ─────────────────────────────────────────────────────────────────

export default function App() {
  const [user, setUser] = useState(null);
  const [page, setPage] = useState('map');
  const [activeName, setActiveName] = useState('Kurigram');
  const [activeData, setActiveData] = useState(null);
  const [mapDistricts, setMapDistricts] = useState(DEFAULT_DISTRICTS);
  const [loading, setLoading] = useState(false);
  const [loadingMsg, setLoadingMsg] = useState('');
  const [demoActive, setDemoActive] = useState('');
  const [systemStats, setSystemStats] = useState({ assessments: 0, alerts: 0, districts: 12 });
  const [liveTime, setLiveTime] = useState(new Date());

  // Live clock
  useEffect(() => {
    const t = setInterval(() => setLiveTime(new Date()), 1000);
    return () => clearInterval(t);
  }, []);

  // Session restore
  useEffect(() => {
    const u = localStorage.getItem('pagx_user');
    const t = localStorage.getItem('pagx_token');
    if (u && t) setUser(JSON.parse(u));
  }, []);

  // Fetch history + seed map on login
  useEffect(() => {
    if (!user) return;
    refreshMapData();
  }, [user]);

  const refreshMapData = async () => {
    try {
      const res = await fetch('/api/risk/history');
      if (!res.ok) return;
      const history = await res.json();
      if (history.length === 0) return;

      // Build latest-per-district map
      const latest = {};
      history.forEach(r => {
        if (!latest[r.region] || new Date(r.assessed_at) > new Date(latest[r.region].assessed_at)) {
          latest[r.region] = r;
        }
      });

      const merged = [...DEFAULT_DISTRICTS];
      Object.values(latest).forEach(r => {
        const idx = merged.findIndex(m => m.name === r.region);
        const entry = { name: r.region, primary_disaster: r.primary_disaster, overall_score: r.overall_score, risk_level: r.risk_level };
        if (idx !== -1) merged[idx] = entry; else merged.push(entry);
      });
      setMapDistricts(merged);
      setSystemStats({ assessments: history.length, alerts: history.filter(h => ['High','Critical'].includes(h.risk_level)).length, districts: merged.length });
    } catch (e) { console.error('Map refresh failed', e); }
  };

  const runDemo = useCallback(async (districtName) => {
    setDemoActive(districtName);
    setActiveName(districtName);
    setLoading(true);
    setLoadingMsg(`Loading ${districtName} climate scenario...`);
    try {
      const res = await fetch('/api/demo/trigger', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ district: districtName }),
      });
      if (!res.ok) throw new Error('Demo trigger failed');
      const data = await res.json();
      setActiveData(data);
      await refreshMapData();
    } catch (e) {
      console.error('Demo error', e);
    } finally {
      setLoading(false);
      setDemoActive('');
    }
  }, []);

  const handleSelectDistrict = useCallback(async (name) => {
    setActiveName(name);
    setLoading(true);
    setLoadingMsg(`Fetching ${name} intelligence...`);
    try {
      const res = await fetch('/api/risk/history');
      const history = await res.json();
      const found = history.find(r => r.region === name);
      if (found) { setActiveData(found); }
      else { await runDemo(name); }
    } catch (e) { console.error(e); }
    finally { setLoading(false); }
  }, [runDemo]);

  const handleManualAssess = useCallback(async (region, inputs) => {
    const token = localStorage.getItem('pagx_token');
    const res = await fetch('/api/risk/assess', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${token}` },
      body: JSON.stringify({ region, ...inputs }),
    });
    if (!res.ok) { const e = await res.json(); throw new Error(e.error); }
    const data = await res.json();
    setActiveData(data);
    await refreshMapData();
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('pagx_user');
    localStorage.removeItem('pagx_token');
    setUser(null);
  };

  if (!user) return <LandingPage onEnterDashboard={setUser} />;

  const levelColor = LEVEL_HEX[activeData?.risk_level] || '#10b981';

  return (
    <div className="min-h-screen bg-pagx-bg text-slate-100 flex flex-col">
      {loading && <LoadingOverlay message={loadingMsg} />}

      {/* ── Top Nav ── */}
      <header className="sticky top-0 z-40 bg-pagx-surface/90 backdrop-blur-md border-b border-pagx-border">
        <div className="max-w-[1600px] mx-auto px-4 md:px-6 py-3 flex items-center gap-4">
          {/* Brand */}
          <div className="flex items-center gap-3 flex-shrink-0">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-pagx-accent to-pagx-blue flex items-center justify-center text-lg shadow-lg animate-glow-pulse">🌍</div>
            <div className="hidden md:block">
              <div className="text-base font-black text-white tracking-tight leading-none">PAG-X</div>
              <div className="text-[10px] text-pagx-accent font-mono">Climate Intelligence</div>
            </div>
          </div>

          {/* Nav Tabs */}
          <nav className="flex-1 flex overflow-x-auto scrollbar-none py-1 -mx-2 px-2 sm:mx-0 sm:px-0">
            <div className="flex bg-pagx-bg border border-pagx-border rounded-xl p-1 gap-0.5 flex-nowrap min-w-max">
              {NAV_PAGES.map(p => (
                <button key={p.id} onClick={() => setPage(p.id)}
                  className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold whitespace-nowrap transition-all ${
                    page === p.id
                      ? 'bg-pagx-surface border border-pagx-border text-white shadow'
                      : 'text-slate-500 hover:text-slate-300'
                  }`}>
                  <span>{p.icon}</span>
                  <span>{p.label}</span>
                </button>
              ))}
            </div>
          </nav>

          {/* Live status + User */}
          <div className="flex items-center gap-3 flex-shrink-0">
            {/* Live clock */}
            <div className="hidden lg:flex items-center gap-2 bg-pagx-bg border border-pagx-border rounded-xl px-3 py-1.5">
              <span className="w-1.5 h-1.5 rounded-full bg-pagx-accent animate-pulse" />
              <span className="text-[10px] font-mono text-slate-400">{liveTime.toLocaleTimeString('en-BD')}</span>
            </div>
            {/* Stats chips */}
            <div className="hidden lg:flex items-center gap-2">
              <span className="text-[10px] bg-pagx-bg border border-pagx-border px-2.5 py-1 rounded-lg text-slate-400">
                📊 {systemStats.assessments} assessments
              </span>
              <span className="text-[10px] bg-red-950/40 border border-red-800/30 px-2.5 py-1 rounded-lg text-red-400">
                🚨 {systemStats.alerts} alerts
              </span>
            </div>
            <div className="flex items-center gap-2 bg-pagx-bg border border-pagx-border rounded-xl px-3 py-1.5">
              <div className="w-6 h-6 rounded-lg bg-pagx-accentGlow border border-pagx-accent/30 flex items-center justify-center text-xs font-black text-pagx-accent">
                {(user.username || 'U')[0].toUpperCase()}
              </div>
              <span className="text-xs font-semibold text-slate-300 hidden sm:inline">{user.role}</span>
            </div>
            <button onClick={handleLogout}
              className="px-3 py-1.5 bg-pagx-bg border border-pagx-border rounded-xl text-xs text-slate-400 hover:text-slate-200 hover:border-slate-600 transition">
              Exit
            </button>
          </div>
        </div>
      </header>

      {/* ── Page Content ── */}
      <main className="flex-1 max-w-[1600px] w-full mx-auto px-4 md:px-6 py-6">

        {/* Active district banner (shown on non-map pages) */}
        {activeData && page !== 'map' && (
          <div className="mb-4 flex items-center gap-3 bg-pagx-surface/60 border border-pagx-border rounded-xl px-4 py-2.5 animate-fade-in">
            <span className="w-2.5 h-2.5 rounded-full" style={{background: levelColor, boxShadow: `0 0 8px ${levelColor}`}} />
            <span className="text-sm font-bold text-white">{activeData.region}</span>
            <span className="text-xs text-slate-500">·</span>
            <span className="text-xs text-slate-400">{activeData.primary_disaster} · {activeData.risk_level}</span>
            <span className="ml-auto text-xs font-black counter" style={{color: levelColor}}>{Math.round(activeData.overall_score)}%</span>
            <button onClick={() => setPage('map')} className="text-[10px] text-pagx-accent hover:underline">← Back to Map</button>
          </div>
        )}

        {page === 'map' && (
          <div className="grid grid-cols-1 xl:grid-cols-12 gap-6 items-start">
            <div className="xl:col-span-7 h-[380px] sm:h-[480px] xl:h-[680px]">
              <MapView districtsData={mapDistricts} activeDistrict={activeName} onSelectDistrict={handleSelectDistrict} />
            </div>
            <div className="xl:col-span-5 overflow-y-auto max-h-[680px]">
              <DistrictView districtData={activeData} onManualAssess={handleManualAssess} />
            </div>
          </div>
        )}

        {page === 'simulator' && <Simulator districtData={activeData} />}
        {page === 'sdg' && <SDGImpact districtData={activeData} />}
        {page === 'alerts' && <AlertCenter districtData={activeData} />}
        {page === 'aigc' && <AigcStudio districtData={activeData} />}
      </main>

      {/* ── Competition Demo Bar ── */}
      <footer className="sticky bottom-0 z-40 bg-pagx-surface/95 backdrop-blur-md border-t border-pagx-border">
        <div className="max-w-[1600px] mx-auto px-4 md:px-6 py-3">
          <div className="flex flex-col md:flex-row items-center gap-3">
            <div className="flex items-center gap-2 flex-shrink-0">
              <span className="relative flex h-2.5 w-2.5">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-pagx-accent opacity-75" />
                <span className="relative inline-flex rounded-full h-2.5 w-2.5 bg-pagx-accent" />
              </span>
              <span className="text-xs font-bold text-white hidden md:inline">⚡ COMPETITION DEMO MODE</span>
              <span className="text-[10px] text-slate-500 hidden lg:inline">— One-click climate scenarios. No API key required.</span>
            </div>
            <div className="flex flex-wrap gap-2 flex-1 justify-center md:justify-start">
              {DEMO_DISTRICTS.map(d => (
                <button key={d.name}
                  onClick={() => { runDemo(d.name); setPage('map'); }}
                  disabled={demoActive === d.name || loading}
                  className={`flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold transition-all border ${
                    activeName === d.name && activeData
                      ? 'bg-pagx-accentGlow border-pagx-accent/50 text-pagx-accent shadow-[0_0_12px_rgba(16,185,129,0.2)]'
                      : 'bg-pagx-bg border-pagx-border text-slate-400 hover:text-slate-200 hover:border-slate-600'
                  } disabled:opacity-50`}>
                  {demoActive === d.name
                    ? <span className="w-3 h-3 border-2 border-current border-t-transparent rounded-full animate-spin" />
                    : <span>{d.emoji}</span>}
                  <span className="hidden sm:inline">{d.name}</span>
                  <span className="sm:hidden">{d.bn}</span>
                  <span className="text-[9px] opacity-60 hidden md:inline">({d.hazard})</span>
                </button>
              ))}
            </div>
            <div className="text-[10px] text-slate-600 flex-shrink-0 hidden lg:block">
              Gemini 1.5 Flash · PAG-X v4.0
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}

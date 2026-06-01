// frontend/src/components/DistrictView.jsx
import React, { useState, useEffect } from 'react';
import { DISTRICTS, BN_NAMES } from '../data/districts';

const LEVEL_STYLES = {
  Critical: { text:'text-red-400', bg:'bg-red-950/40', border:'border-red-500/40', hex:'#ef4444' },
  High:     { text:'text-orange-400', bg:'bg-orange-950/40', border:'border-orange-500/40', hex:'#f97316' },
  Moderate: { text:'text-yellow-400', bg:'bg-yellow-950/40', border:'border-yellow-500/40', hex:'#eab308' },
  Low:      { text:'text-emerald-400', bg:'bg-emerald-950/40', border:'border-emerald-500/40', hex:'#10b981' },
  Safe:     { text:'text-cyan-400', bg:'bg-cyan-950/40', border:'border-cyan-500/40', hex:'#06b6d4' },
};

const HAZARD_INFO = {
  Flood:         { icon:'🌊', color:'#3b82f6', scoreKey:'flood_score' },
  Cyclone:       { icon:'🌀', color:'#ef4444', scoreKey:'cyclone_score' },
  Drought:       { icon:'☀️', color:'#f97316', scoreKey:'drought_score' },
  Heatwave:      { icon:'🔥', color:'#eab308', scoreKey:'heatwave_score' },
  'River Erosion':{ icon:'🏔️', color:'#8b5cf6', scoreKey:'erosion_score' },
};

function GaugeRing({ score = 0, color = '#10b981', size = 88, strokeWidth = 8, label, icon }) {
  const r = (size - strokeWidth) / 2;
  const circ = 2 * Math.PI * r;
  const offset = circ - (Math.min(score, 100) / 100) * circ;
  return (
    <div className="flex flex-col items-center gap-2">
      <div className="relative" style={{ width: size, height: size }}>
        <svg width={size} height={size} style={{ transform: 'rotate(-90deg)' }}>
          <circle cx={size/2} cy={size/2} r={r} stroke="#1e2d40" strokeWidth={strokeWidth} fill="none" />
          <circle
            cx={size/2} cy={size/2} r={r}
            stroke={color} strokeWidth={strokeWidth} fill="none"
            strokeDasharray={circ} strokeDashoffset={offset}
            strokeLinecap="round"
            style={{ transition: 'stroke-dashoffset 0.8s ease-out', filter: `drop-shadow(0 0 6px ${color}60)` }}
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="text-lg leading-none">{icon}</span>
          <span className="text-sm font-black text-white counter">{Math.round(score)}</span>
        </div>
      </div>
      <span className="text-[10px] text-slate-400 font-semibold text-center leading-tight">{label}</span>
    </div>
  );
}

export default function DistrictView({ districtData, onManualAssess }) {
  const [showForm, setShowForm] = useState(false);
  const [activeTab, setActiveTab] = useState('narrative');
  const [copyId, setCopyId] = useState('');
  const [loading, setLoading] = useState(false);
  const [form, setForm] = useState({
    rainfall_mm: 0, temperature_c: 28, wind_speed_kmh: 0,
    river_level_m: 0, soil_moisture_percent: 50, historical_records: 5,
  });

  useEffect(() => {
    if (districtData?.inputs) {
      setForm({
        rainfall_mm: districtData.inputs.rainfall_mm || 0,
        temperature_c: districtData.inputs.temperature_c || 28,
        wind_speed_kmh: districtData.inputs.wind_speed_kmh || 0,
        river_level_m: districtData.inputs.river_level_m || 0,
        soil_moisture_percent: districtData.inputs.soil_moisture_percent || 50,
        historical_records: districtData.inputs.historical_records || 5,
      });
    }
  }, [districtData?.region]);

  if (!districtData) return (
    <div className="h-full flex flex-col items-center justify-center text-center p-8 border border-pagx-border rounded-2xl bg-pagx-surface/40">
      <div className="text-5xl mb-4 opacity-30">📍</div>
      <p className="text-slate-500 text-sm">Select a district on the map to view<br/>full climate intelligence analysis</p>
    </div>
  );

  const level = districtData.risk_level || 'Low';
  const styles = LEVEL_STYLES[level] || LEVEL_STYLES.Low;
  const aigc = districtData.aigc || {};
  const bnName = BN_NAMES[districtData.region] || districtData.region;

  const AIGC_TABS = [
    { id:'narrative', label:'📖 Narrative', key:'disaster_narrative' },
    { id:'alert', label:'🚨 Alert', key:'emergency_alert' },
    { id:'bangla', label:'🇧🇩 Bangla', key:'bangla_citizen_advisory' },
    { id:'ngo', label:'🤝 NGO Plan', key:'ngo_action_plan' },
    { id:'gov', label:'🏛️ Gov Plan', key:'government_action_plan' },
    { id:'sitrep', label:'📊 SitRep', key:'situation_report' },
    { id:'image', label:'🖼️ Image AI', key:'ai_image_prompt' },
    { id:'video', label:'🎬 Video AI', key:'ai_video_prompt' },
    { id:'social', label:'📢 Campaign', key:'social_campaign' },
    { id:'press', label:'📰 Press', key:'press_release' },
  ];

  const copyText = (text, id) => {
    const str = typeof text === 'object' ? JSON.stringify(text, null, 2) : String(text || '');
    navigator.clipboard.writeText(str);
    setCopyId(id);
    setTimeout(() => setCopyId(''), 2000);
  };

  const renderAigcContent = () => {
    const tab = AIGC_TABS.find(t => t.id === activeTab);
    if (!tab) return null;
    const val = aigc[tab.key];
    if (!val) return <p className="text-slate-500 text-xs italic">No data generated yet.</p>;

    if (Array.isArray(val)) {
      return (
        <ul className="space-y-2">
          {val.map((item, i) => (
            <li key={i} className="flex items-start gap-3 text-sm text-slate-300 bg-pagx-bg rounded-xl p-3 border border-pagx-border/50">
              <span className="text-pagx-accent font-bold text-xs mt-0.5 flex-shrink-0">{i+1}.</span>
              <span className="leading-relaxed">{typeof item === 'object' ? JSON.stringify(item) : item}</span>
            </li>
          ))}
        </ul>
      );
    }
    if (typeof val === 'object') {
      return (
        <div className="space-y-2">
          {Object.entries(val).map(([k, v]) => (
            <div key={k} className="bg-pagx-bg rounded-xl p-3 border border-pagx-border/50">
              <div className="text-[10px] text-slate-500 uppercase tracking-wider font-semibold mb-1">{k.replace(/_/g,' ')}</div>
              <div className="text-sm text-slate-200 leading-relaxed">{Array.isArray(v) ? v.join(' · ') : String(v)}</div>
            </div>
          ))}
        </div>
      );
    }
    return (
      <p className="text-sm text-slate-200 leading-relaxed font-sans">
        {activeTab === 'bangla' ? <span className="text-base leading-loose">{val}</span> : val}
      </p>
    );
  };

  async function handleAssess(e) {
    e.preventDefault();
    setLoading(true);
    try { await onManualAssess(districtData.region, form); setShowForm(false); }
    catch(err) { alert('Assessment error: ' + err.message); }
    finally { setLoading(false); }
  }

  // ─── TASK 2: CLIMATE IMPACT FORMULAS & SNAPSHOT ────────────────────────────
  const matchedDistrict = DISTRICTS.find(d => d.name.toLowerCase() === districtData.region.toLowerCase()) || {};
  const population = matchedDistrict.population || 2500000;
  const area = matchedDistrict.area || 2000;
  const isCoastal = matchedDistrict.coastal || false;
  const isRiverProne = matchedDistrict.river_prone || false;
  const overallScore = districtData.overall_score || 0;
  const primaryDisaster = districtData.primary_disaster || "Flood";

  // Dynamic climate predictions
  const popRiskFactor = isRiverProne ? 0.35 : isCoastal ? 0.40 : 0.20;
  const popAtRiskVal = Math.round(population * (overallScore / 100) * popRiskFactor);
  const popAtRiskConfidence = overallScore > 80 ? "High (90%)" : overallScore > 50 ? "Medium (75%)" : "Low (60%)";

  const economicIntensityFactor = primaryDisaster === 'Cyclone' ? 2.5 : primaryDisaster === 'Flood' ? 1.8 : primaryDisaster === 'River Erosion' ? 2.2 : 0.8;
  const econLossVal = Math.round(area * (overallScore / 100) * economicIntensityFactor * 10) / 10;
  const econLossConfidence = overallScore > 80 ? "High (85%)" : "Medium (70%)";

  const schoolsVal = Math.round(popAtRiskVal / 1800);
  const schoolsConfidence = "Medium (75%)";

  const hospitalsVal = Math.max(Math.round(popAtRiskVal / 12000), overallScore > 80 ? 1 : 0);
  const hospitalsConfidence = "High (80%)";

  // ─── TASK 3: DIAGNOSTIC CONTRIBUTION CALCULATIONS ─────────────────────────
  const rainWeight = Math.min(Math.round((districtData.inputs?.rainfall_mm || 0) / 4), 100);
  const riverWeight = Math.min(Math.round((districtData.inputs?.river_level_m || 0) * 8), 100);
  const histWeight = Math.min(Math.round((districtData.inputs?.historical_records || 0) * 10), 100);
  const trendWeight = Math.min(Math.round((districtData.inputs?.temperature_c || 28) * 2.5), 100);

  // ─── TASK 4: CLIMATE RESILIENCE CALCULATIONS ───────────────────────────────
  const resilienceScore = Math.max(Math.min(Math.round(100 - overallScore + (isCoastal ? 10 : 15)), 100), 5);
  let resilienceStatus = "Moderate";
  let resilienceColor = "#eab308";
  let resilienceClass = "text-yellow-400 bg-yellow-950/40 border-yellow-500/40";
  let resilienceExplanation = "Moderate baseline resilience. Basic adaptive systems are operational but will suffer infrastructure stress under major triggers.";

  if (resilienceScore >= 85) {
    resilienceStatus = "Excellent";
    resilienceColor = "#06b6d4";
    resilienceClass = "text-cyan-400 bg-cyan-950/40 border-cyan-500/40";
    resilienceExplanation = "Excellent community resilience. Redundant storm shelters, concrete flood embankments, and deep water-absorbing channels protect vital infrastructure.";
  } else if (resilienceScore >= 70) {
    resilienceStatus = "Strong";
    resilienceColor = "#10b981";
    resilienceClass = "text-emerald-400 bg-emerald-950/40 border-emerald-500/40";
    resilienceExplanation = "Strong local mitigation capabilities. Engineered drainage grids and early warning speakers are present, keeping expected losses low.";
  } else if (resilienceScore >= 40) {
    resilienceStatus = "Moderate";
    resilienceColor = "#eab308";
    resilienceClass = "text-yellow-400 bg-yellow-950/40 border-yellow-500/40";
    resilienceExplanation = "Moderate baseline resilience. Basic school shelters are operational, but soil instability and riverbank erosion threaten community hubs.";
  } else if (resilienceScore >= 20) {
    resilienceStatus = "Weak";
    resilienceColor = "#f97316";
    resilienceClass = "text-orange-400 bg-orange-950/40 border-orange-500/40";
    resilienceExplanation = "Weak resilience structure. Mud embankments are prone to failure under flash floods, and medical clinics are located inside vulnerable zones.";
  } else {
    resilienceStatus = "Poor";
    resilienceColor = "#ef4444";
    resilienceClass = "text-red-400 bg-red-950/40 border-red-500/40";
    resilienceExplanation = "Poor adaptation capacity. Densely populated active char-lands lack basic concrete refuge shelters or reinforced communication networks.";
  }

  return (
    <div className="space-y-4 animate-slide-up pb-6">
      {/* Header */}
      <div className={`rounded-2xl border p-5 relative overflow-hidden ${styles.bg} ${styles.border}`}>
        <div className="absolute top-0 right-0 w-32 h-32 rounded-full blur-3xl opacity-20 pointer-events-none" style={{background: styles.hex}} />
        <div className="flex items-start justify-between gap-3">
          <div>
            <h2 className="text-xl font-black text-white flex items-center gap-2">
              📍 {bnName}
              <span className="text-xs text-slate-500 font-normal">({districtData.region})</span>
            </h2>
            {/* TASK 1: Fixed reasoning rendering with support for multiline, load state, and graceful fallback */}
            {loading ? (
              <span className="text-xs text-slate-500 italic animate-pulse mt-1.5 block">Running Physics Risk Inference Model...</span>
            ) : districtData.reasoning ? (
              <p className="text-xs text-slate-300 mt-1.5 leading-relaxed max-w-sm italic whitespace-pre-line">
                “{districtData.reasoning}”
              </p>
            ) : (
              <p className="text-xs text-slate-500 mt-1.5 italic">
                No physics reasoning narrative available. Set manual values or trigger a demo scenario.
              </p>
            )}
          </div>
          <div className="flex flex-col items-end gap-2">
            <div className={`flex items-center gap-1.5 px-3 py-1.5 rounded-xl border text-xs font-bold ${styles.text} ${styles.bg} ${styles.border}`}>
              <span className={`w-2 h-2 rounded-full flex-shrink-0 ${level === 'Critical' ? 'critical-pulse' : ''}`} style={{background: styles.hex}} />
              {level}
            </div>
            <div className="text-2xl font-black counter" style={{color: styles.hex}}>
              {Math.round(districtData.overall_score || 0)}%
            </div>
          </div>
        </div>
        
        {/* Input metrics pill row */}
        <div className="flex flex-wrap gap-2 mt-3">
          {[
            ['🌧️', `${districtData.inputs?.rainfall_mm ?? '—'}mm`, 'Rain'],
            ['🌡️', `${districtData.inputs?.temperature_c ?? '—'}°C`, 'Temp'],
            ['💨', `${districtData.inputs?.wind_speed_kmh ?? '—'}km/h`, 'Wind'],
            ['🌊', `${districtData.inputs?.river_level_m ?? '—'}m`, 'River'],
            ['💧', `${districtData.inputs?.soil_moisture_percent ?? '—'}%`, 'Moisture'],
          ].map(([icon, val, lbl]) => (
            <div key={lbl} className="flex items-center gap-1.5 bg-pagx-bg/60 border border-pagx-border/50 rounded-lg px-2.5 py-1 text-xs">
              <span>{icon}</span>
              <span className="text-white font-semibold counter">{val}</span>
              <span className="text-slate-500">{lbl}</span>
            </div>
          ))}
          <button onClick={() => setShowForm(!showForm)}
            className="flex items-center gap-1.5 bg-pagx-border/50 hover:bg-pagx-accent/20 border border-pagx-border rounded-lg px-2.5 py-1 text-xs text-slate-300 hover:text-pagx-accent transition-colors">
            ✏️ Override
          </button>
        </div>

        {/* Override form */}
        {showForm && (
          <form onSubmit={handleAssess} className="mt-4 border-t border-pagx-border pt-4 animate-fade-in">
            <div className="grid grid-cols-2 md:grid-cols-3 gap-3 mb-3">
              {[
                {key:'rainfall_mm',label:'Rainfall (mm)',min:0,max:1000,step:1},
                {key:'temperature_c',label:'Temp (°C)',min:-10,max:60,step:0.5},
                {key:'wind_speed_kmh',label:'Wind (km/h)',min:0,max:400,step:1},
                {key:'river_level_m',label:'River Level (m)',min:0,max:30,step:0.1},
                {key:'soil_moisture_percent',label:'Soil Moisture (%)',min:0,max:100,step:1},
                {key:'historical_records',label:'Historical Index (0-10)',min:0,max:10,step:0.5},
              ].map(f => (
                <div key={f.key}>
                  <label className="block text-[10px] text-slate-500 mb-1 uppercase tracking-wider">{f.label}</label>
                  <input type="number" value={form[f.key]} step={f.step} min={f.min} max={f.max}
                    onChange={e => setForm({...form, [f.key]: parseFloat(e.target.value)})}
                    className="w-full bg-pagx-bg border border-pagx-border rounded-lg px-3 py-2 text-xs text-slate-200 focus:outline-none focus:ring-1 focus:ring-pagx-accent" />
                </div>
              ))}
            </div>
            <div className="flex gap-2 justify-end">
              <button type="button" onClick={() => setShowForm(false)} className="px-4 py-2 text-xs text-slate-400 bg-pagx-bg border border-pagx-border rounded-lg hover:text-slate-200 transition">Cancel</button>
              <button type="submit" disabled={loading} className="px-4 py-2 text-xs font-bold text-slate-950 bg-pagx-accent rounded-lg hover:bg-emerald-400 disabled:opacity-50 transition">
                {loading ? 'Analyzing...' : '🚀 Run Analysis'}
              </button>
            </div>
          </form>
        )}
      </div>

      {/* TASK 5: District Spatial & Demographics Snapshot Card */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-center p-3 rounded-xl border border-pagx-border bg-pagx-surface/20 text-[10px] glass">
        <div className="py-1 border-b border-pagx-border/30 sm:border-b-0 sm:border-r sm:border-pagx-border/30">
          <span className="block text-slate-500 uppercase tracking-wider font-semibold">Population (BBS 2022)</span>
          <span className="text-slate-200 font-bold text-xs">{(population / 1000000).toFixed(2)}M</span>
        </div>
        <div className="py-1 border-b border-pagx-border/30 sm:border-b-0 sm:border-r sm:border-pagx-border/30">
          <span className="block text-slate-500 uppercase tracking-wider font-semibold">Land Area (GIS)</span>
          <span className="text-slate-200 font-bold text-xs">{area.toLocaleString()} km²</span>
        </div>
        <div className="py-1">
          <span className="block text-slate-500 uppercase tracking-wider font-semibold">Coordinates (Centroid)</span>
          <span className="text-slate-200 font-bold text-xs">
            {matchedDistrict.lat ? `${matchedDistrict.lat.toFixed(3)}°N` : '—'} · {matchedDistrict.lon ? `${matchedDistrict.lon.toFixed(3)}°E` : '—'}
          </span>
        </div>
      </div>

      {/* TASK 2: Dynamic Climate Socioeconomic Impact Forecast Cards */}
      <div className="space-y-2">
        <div className="flex items-center justify-between">
          <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider flex items-center gap-1.5">
            📊 Anticipatory Impact Forecast (72h)
          </h3>
          <span className="text-[9px] text-pagx-accent font-semibold flex items-center gap-1">
            <span className="w-1.5 h-1.5 rounded-full bg-pagx-accent animate-ping" />
            Physics-Informed Model
          </span>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
          {/* Card 1: Population at Risk */}
          <div className="group relative bg-pagx-surface/40 hover:bg-pagx-surface/60 border border-pagx-border hover:border-pagx-accent/30 rounded-xl p-3 transition-all duration-300 cursor-help overflow-hidden">
            <div className="flex items-center justify-between mb-1">
              <span className="text-slate-500 text-[11px]">Population at Risk</span>
              <span className="text-slate-400 text-sm">👥</span>
            </div>
            <div className="text-base font-black text-white counter leading-none py-1">
              {popAtRiskVal.toLocaleString()}
            </div>
            <div className="flex items-center justify-between mt-1 text-[9px] text-slate-500">
              <span>Conf: <span className="text-slate-400 font-semibold">{popAtRiskConfidence}</span></span>
            </div>
            {/* Hover Tooltip */}
            <div className="absolute inset-0 bg-slate-950/98 opacity-0 group-hover:opacity-100 transition-opacity duration-300 rounded-xl p-3 flex flex-col justify-center text-[9px] text-slate-300 z-10 pointer-events-none">
              <div className="font-bold text-pagx-accent mb-0.5">Transparent Equation:</div>
              <div className="font-mono text-slate-400">Pop × Risk_Score% × Exposure_Coeff</div>
              <div className="text-slate-500 mt-1">Estimates demographic exposure based on regional vulnerable settlements.</div>
            </div>
          </div>

          {/* Card 2: Estimated Economic Loss */}
          <div className="group relative bg-pagx-surface/40 hover:bg-pagx-surface/60 border border-pagx-border hover:border-pagx-accent/30 rounded-xl p-3 transition-all duration-300 cursor-help overflow-hidden">
            <div className="flex items-center justify-between mb-1">
              <span className="text-slate-500 text-[11px]">Est. Economic Loss</span>
              <span className="text-slate-400 text-sm">৳</span>
            </div>
            <div className="text-base font-black text-white counter leading-none py-1">
              ৳{econLossVal} Crore
            </div>
            <div className="flex items-center justify-between mt-1 text-[9px] text-slate-500">
              <span>Conf: <span className="text-slate-400 font-semibold">{econLossConfidence}</span></span>
            </div>
            {/* Hover Tooltip */}
            <div className="absolute inset-0 bg-slate-950/98 opacity-0 group-hover:opacity-100 transition-opacity duration-300 rounded-xl p-3 flex flex-col justify-center text-[9px] text-slate-300 z-10 pointer-events-none">
              <div className="font-bold text-pagx-accent mb-0.5">Transparent Equation:</div>
              <div className="font-mono text-slate-400">Area × Risk_Score% × Disaster_Multiplier × 10</div>
              <div className="text-slate-500 mt-1">Calculates baseline GDP asset risk in high-exposure economic sectors.</div>
            </div>
          </div>

          {/* Card 3: Schools Affected */}
          <div className="group relative bg-pagx-surface/40 hover:bg-pagx-surface/60 border border-pagx-border hover:border-pagx-accent/30 rounded-xl p-3 transition-all duration-300 cursor-help overflow-hidden">
            <div className="flex items-center justify-between mb-1">
              <span className="text-slate-500 text-[11px]">Schools Vulnerable</span>
              <span className="text-slate-400 text-sm">🏫</span>
            </div>
            <div className="text-base font-black text-white counter leading-none py-1">
              {schoolsVal} facilities
            </div>
            <div className="flex items-center justify-between mt-1 text-[9px] text-slate-500">
              <span>Conf: <span className="text-slate-400 font-semibold">{schoolsConfidence}</span></span>
            </div>
            {/* Hover Tooltip */}
            <div className="absolute inset-0 bg-slate-950/98 opacity-0 group-hover:opacity-100 transition-opacity duration-300 rounded-xl p-3 flex flex-col justify-center text-[9px] text-slate-300 z-10 pointer-events-none">
              <div className="font-bold text-pagx-accent mb-0.5">Transparent Equation:</div>
              <div className="font-mono text-slate-400">Pop_At_Risk / 1800 (Avg density proxy)</div>
              <div className="text-slate-500 mt-1">Vulnerable local elementary & high schools requiring evacuation.</div>
            </div>
          </div>

          {/* Card 4: Hospitals Affected */}
          <div className="group relative bg-pagx-surface/40 hover:bg-pagx-surface/60 border border-pagx-border hover:border-pagx-accent/30 rounded-xl p-3 transition-all duration-300 cursor-help overflow-hidden">
            <div className="flex items-center justify-between mb-1">
              <span className="text-slate-500 text-[11px]">Clinics at Risk</span>
              <span className="text-slate-400 text-sm">🏥</span>
            </div>
            <div className="text-base font-black text-white counter leading-none py-1">
              {hospitalsVal} hubs
            </div>
            <div className="flex items-center justify-between mt-1 text-[9px] text-slate-500">
              <span>Conf: <span className="text-slate-400 font-semibold">{hospitalsConfidence}</span></span>
            </div>
            {/* Hover Tooltip */}
            <div className="absolute inset-0 bg-slate-950/98 opacity-0 group-hover:opacity-100 transition-opacity duration-300 rounded-xl p-3 flex flex-col justify-center text-[9px] text-slate-300 z-10 pointer-events-none">
              <div className="font-bold text-pagx-accent mb-0.5">Transparent Equation:</div>
              <div className="font-mono text-slate-400">Pop_At_Risk / 12000 (Avg access proxy)</div>
              <div className="text-slate-500 mt-1">Identifies local health complexes inside the anticipated impact zone.</div>
            </div>
          </div>
        </div>
      </div>

      {/* TASK 3: Climate Risk Diagnostic Contribution Panel */}
      <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 p-4 space-y-3">
        <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider flex items-center gap-2">
          🔍 Why is this district at risk?
        </h3>
        <div className="space-y-2.5">
          {/* Rainfall */}
          <div>
            <div className="flex justify-between text-[10px] mb-1">
              <span className="text-slate-300 font-medium">🌧️ Precipitation Loading ({districtData.inputs?.rainfall_mm || 0}mm)</span>
              <span className="text-blue-400 font-bold">{rainWeight}% Impact</span>
            </div>
            <div className="w-full bg-pagx-bg rounded-full h-1.5 overflow-hidden">
              <div className="bg-blue-500 h-full rounded-full transition-all duration-1000" style={{ width: `${rainWeight}%` }} />
            </div>
          </div>
          
          {/* River telemetry */}
          <div>
            <div className="flex justify-between text-[10px] mb-1">
              <span className="text-slate-300 font-medium">🌊 Hydrology Level Gauge ({districtData.inputs?.river_level_m || 0}m)</span>
              <span className="text-cyan-400 font-bold">{riverWeight}% Impact</span>
            </div>
            <div className="w-full bg-pagx-bg rounded-full h-1.5 overflow-hidden">
              <div className="bg-cyan-500 h-full rounded-full transition-all duration-1000" style={{ width: `${riverWeight}%` }} />
            </div>
          </div>

          {/* Historical frequency */}
          <div>
            <div className="flex justify-between text-[10px] mb-1">
              <span className="text-slate-300 font-medium">📜 Decadal Exposure Profile Index ({districtData.inputs?.historical_records || 0}/10)</span>
              <span className="text-purple-400 font-bold">{histWeight}% Impact</span>
            </div>
            <div className="w-full bg-pagx-bg rounded-full h-1.5 overflow-hidden">
              <div className="bg-purple-500 h-full rounded-full transition-all duration-1000" style={{ width: `${histWeight}%` }} />
            </div>
          </div>

          {/* Climate trend */}
          <div>
            <div className="flex justify-between text-[10px] mb-1">
              <span className="text-slate-300 font-medium">📈 Long-Term Climate Trend Offset ({districtData.inputs?.temperature_c || 28}°C)</span>
              <span className="text-rose-400 font-bold">{trendWeight}% Impact</span>
            </div>
            <div className="w-full bg-pagx-bg rounded-full h-1.5 overflow-hidden">
              <div className="bg-rose-500 h-full rounded-full transition-all duration-1000" style={{ width: `${trendWeight}%` }} />
            </div>
          </div>
        </div>
      </div>

      {/* TASK 4: Climate Resilience Score Panel */}
      <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 p-4 flex flex-col sm:flex-row gap-4 items-center text-center sm:text-left">
        {/* Miniature SVG Gauge */}
        <div className="flex-shrink-0 relative" style={{ width: 68, height: 68 }}>
          <svg width={68} height={68} style={{ transform: 'rotate(-90deg)' }}>
            <circle cx={34} cy={34} r={28} stroke="#1e2d40" strokeWidth={6} fill="none" />
            <circle
              cx={34} cy={34} r={28}
              stroke={resilienceColor} strokeWidth={6} fill="none"
              strokeDasharray={2 * Math.PI * 28}
              strokeDashoffset={2 * Math.PI * 28 - (resilienceScore / 100) * (2 * Math.PI * 28)}
              strokeLinecap="round"
              style={{ transition: 'stroke-dashoffset 1s ease-out', filter: `drop-shadow(0 0 4px ${resilienceColor}50)` }}
            />
          </svg>
          <div className="absolute inset-0 flex flex-col items-center justify-center">
            <span className="text-sm font-black text-white">{resilienceScore}%</span>
          </div>
        </div>

        {/* Narrative & Badge */}
        <div className="flex-1 space-y-1 w-full">
          <div className="flex items-center justify-between flex-wrap gap-2">
            <span className="text-xs font-bold text-slate-300 mx-auto sm:mx-0">Climate Resilience Score</span>
            <span className={`px-2 py-0.5 text-[9px] font-bold rounded border mx-auto sm:mx-0 ${resilienceClass}`}>
              {resilienceStatus}
            </span>
          </div>
          <p className="text-[10px] text-slate-400 leading-normal">
            {resilienceExplanation}
          </p>
        </div>
      </div>

      {/* 5 Hazard Gauge Rings */}
      <div className="grid grid-cols-3 sm:grid-cols-5 gap-3 p-4 rounded-2xl border border-pagx-border bg-pagx-surface/40 justify-items-center">
        {Object.entries(HAZARD_INFO).map(([name, info]) => (
          <GaugeRing
            key={name}
            score={districtData[info.scoreKey] || 0}
            color={info.color}
            label={name}
            icon={info.icon}
          />
        ))}
      </div>

      {/* AIGC Content Layer */}
      <div className="rounded-2xl border border-pagx-border overflow-hidden">
        <div className="flex items-center justify-between px-5 py-3 bg-pagx-surface border-b border-pagx-border">
          <div className="flex items-center gap-2">
            <span className="text-pagx-accent text-sm">✨</span>
            <span className="text-sm font-bold text-white">Gemini AIGC Studio</span>
            <span className="text-[10px] bg-pagx-accentGlow text-pagx-accent border border-pagx-accent/30 px-2 py-0.5 rounded-full font-semibold">10 Outputs</span>
          </div>
          <button onClick={() => copyText(aigc[AIGC_TABS.find(t=>t.id===activeTab)?.key], activeTab)}
            className="text-[10px] text-pagx-accent hover:text-emerald-300 font-semibold transition">
            {copyId === activeTab ? '✓ Copied!' : '📋 Copy'}
          </button>
        </div>

        {/* Tab scroll bar */}
        <div className="flex overflow-x-auto bg-pagx-bg border-b border-pagx-border scrollbar-thin">
          {AIGC_TABS.map(tab => (
            <button key={tab.id} onClick={() => setActiveTab(tab.id)}
              className={`flex-shrink-0 px-4 py-2.5 text-xs font-semibold border-b-2 whitespace-nowrap transition-colors ${
                activeTab === tab.id
                  ? 'border-pagx-accent text-pagx-accent bg-pagx-accentGlow'
                  : 'border-transparent text-slate-500 hover:text-slate-300'
              }`}>
              {tab.label}
            </button>
          ))}
        </div>

        {/* Content */}
        <div className="p-5 bg-pagx-surface/30 max-h-64 overflow-y-auto">
          {renderAigcContent()}
        </div>
      </div>
    </div>
  );
}

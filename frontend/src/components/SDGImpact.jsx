// frontend/src/components/SDGImpact.jsx
import React from 'react';

const SDG_META = {
  1:  { title: 'No Poverty', emoji: '🎯', color: '#e5243b', desc: 'End poverty in all its forms everywhere' },
  3:  { title: 'Good Health & Well-being', emoji: '🏥', color: '#4c9f38', desc: 'Ensure healthy lives and promote well-being' },
  9:  { title: 'Industry, Innovation & Infrastructure', emoji: '🏗️', color: '#fd6925', desc: 'Build resilient infrastructure' },
  11: { title: 'Sustainable Cities & Communities', emoji: '🏘️', color: '#fd9d24', desc: 'Make cities inclusive, safe and resilient' },
  13: { title: 'Climate Action', emoji: '🌍', color: '#3f7e44', desc: 'Take urgent action to combat climate change' },
};

function RadialProgress({ score, color }) {
  const r = 32, stroke = 6, circ = 2 * Math.PI * r;
  const offset = circ - (Math.min(score, 100) / 100) * circ;
  return (
    <svg width={80} height={80} style={{ transform: 'rotate(-90deg)' }}>
      <circle cx={40} cy={40} r={r} stroke="#1e2d40" strokeWidth={stroke} fill="none" />
      <circle cx={40} cy={40} r={r} stroke={color} strokeWidth={stroke} fill="none"
        strokeDasharray={circ} strokeDashoffset={offset} strokeLinecap="round"
        style={{ transition: 'stroke-dashoffset 1s ease-out', filter: `drop-shadow(0 0 6px ${color}80)` }} />
    </svg>
  );
}

export default function SDGImpact({ districtData }) {
  if (!districtData) return (
    <div className="flex flex-col items-center justify-center h-64 text-center border border-pagx-border rounded-2xl bg-pagx-surface/40">
      <div className="text-5xl mb-4 opacity-30">🇺🇳</div>
      <p className="text-slate-500 text-sm">Select a district to view SDG impact alignment</p>
    </div>
  );

  const aigc = districtData.aigc || {};
  const sdgMapping = aigc.sdg_mapping || [
    { sdg_number: 1, impact_score: 85, description: 'Early cash support prevents extreme poverty regression.' },
    { sdg_number: 3, impact_score: 80, description: 'Pre-positioned health kits prevent outbreak.' },
    { sdg_number: 9, impact_score: 90, description: 'Infrastructure protection via early embankment reinforcement.' },
    { sdg_number: 11, impact_score: 88, description: 'Timely evacuation to cyclone shelters protects communities.' },
    { sdg_number: 13, impact_score: 96, description: 'AI-driven early warning is the cornerstone of climate action.' },
  ];

  const avgScore = Math.round(sdgMapping.reduce((a, s) => a + (s.impact_score || 0), 0) / sdgMapping.length);

  return (
    <div className="space-y-6 animate-slide-up">
      {/* Header */}
      <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 p-6">
        <div className="flex flex-col md:flex-row items-center justify-between gap-6">
          <div>
            <div className="flex items-center gap-3 mb-2">
              <span className="text-3xl">🇺🇳</span>
              <div>
                <h2 className="text-xl font-black text-white">UN SDG Impact Engine</h2>
                <p className="text-slate-500 text-xs">Every action mapped to the 2030 Agenda</p>
              </div>
            </div>
            <p className="text-slate-400 text-sm leading-relaxed max-w-2xl">
              PAG-X's anticipatory governance recommendations directly advance five critical SDGs.
              Each early warning and action generates measurable SDG alignment scores validated against UNDP frameworks.
            </p>
          </div>
          <div className="flex-shrink-0 text-center bg-pagx-bg border border-pagx-border rounded-2xl p-5 w-full md:w-auto">
            <div className="text-[10px] text-slate-500 uppercase tracking-wider mb-1">Overall SDG Score</div>
            <div className="text-4xl font-black text-pagx-accent counter">{avgScore}</div>
            <div className="text-[10px] text-slate-500 mt-1">out of 100</div>
          </div>
        </div>
      </div>

      {/* SDG Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {sdgMapping.map(sdg => {
          const num = sdg.sdg_number;
          const meta = SDG_META[num] || { title: `SDG ${num}`, emoji: '🎯', color: '#10b981', desc: '' };
          const score = sdg.impact_score || 0;
          return (
            <div key={num} className="bg-pagx-surface/60 border border-pagx-border hover:border-slate-600 rounded-2xl p-5 transition-all duration-300 group">
              {/* Top row: SDG number badge + ring */}
              <div className="flex items-start justify-between mb-4">
                <div className="flex items-center gap-3">
                  <div className="w-12 h-12 rounded-xl flex items-center justify-center text-2xl font-black text-white"
                    style={{ background: meta.color }}>
                    {num}
                  </div>
                  <div>
                    <div className="text-xs font-black text-white leading-tight">{meta.emoji} {meta.title}</div>
                    <div className="text-[10px] text-slate-500 mt-0.5 leading-tight max-w-[140px]">{meta.desc}</div>
                  </div>
                </div>
                <div className="relative flex-shrink-0">
                  <RadialProgress score={score} color={meta.color} />
                  <div className="absolute inset-0 flex items-center justify-center">
                    <span className="text-sm font-black text-white counter">{score}</span>
                  </div>
                </div>
              </div>

              {/* Progress bar */}
              <div className="mb-3">
                <div className="bg-pagx-bg border border-pagx-border rounded-full h-2 overflow-hidden">
                  <div className="h-full rounded-full transition-all duration-1000"
                    style={{ width: `${score}%`, background: meta.color, boxShadow: `0 0 8px ${meta.color}60` }} />
                </div>
              </div>

              {/* Description */}
              <p className="text-xs text-slate-400 leading-relaxed">{sdg.description}</p>

              {/* Impact badge */}
              <div className="mt-3 flex items-center gap-2">
                <div className="h-px flex-1 bg-pagx-border" />
                <span className="text-[9px] font-bold uppercase tracking-wider px-2 py-1 rounded-full border"
                  style={{ color: meta.color, borderColor: meta.color + '40', background: meta.color + '15' }}>
                  {score >= 80 ? 'High Impact' : score >= 60 ? 'Medium Impact' : 'Contributing'}
                </span>
              </div>
            </div>
          );
        })}

        {/* Summary card */}
        <div className="bg-gradient-to-br from-pagx-accentGlow to-pagx-surface border border-pagx-accent/30 rounded-2xl p-5 flex flex-col justify-between">
          <div>
            <div className="text-pagx-accent font-bold text-sm mb-2">🌐 UN 2030 Alignment Summary</div>
            <p className="text-slate-400 text-xs leading-relaxed mb-4">
              PAG-X's early warning system directly embodies human-centered AI for public good.
              Each anticipatory action prevents socioeconomic regression across all five targeted goals.
            </p>
          </div>
          <div className="space-y-2">
            {sdgMapping.map(s => {
              const meta = SDG_META[s.sdg_number] || {};
              return (
                <div key={s.sdg_number} className="flex items-center justify-between text-xs">
                  <span className="text-slate-400">{meta.emoji} SDG {s.sdg_number}: {meta.title}</span>
                  <span className="font-black counter" style={{ color: meta.color }}>{s.impact_score}%</span>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
}

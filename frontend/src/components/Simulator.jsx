// frontend/src/components/Simulator.jsx
import React, { useState } from 'react';

function DeltaBar({ labelA, valA, labelB, valB, unit = '', lowerIsBetter = true, formatFn }) {
  const max = Math.max(valA, valB, 1);
  const wA = (valA / max) * 100;
  const wB = (valB / max) * 100;
  const delta = lowerIsBetter ? Math.round(((valA - valB) / valA) * 100) : Math.round(((valB - valA) / valA) * 100);
  const fmt = formatFn || (v => v.toLocaleString() + unit);

  return (
    <div className="space-y-2">
      {/* Scenario A */}
      <div className="flex items-center gap-3">
        <div className="w-28 text-right flex-shrink-0">
          <span className="text-[10px] font-bold text-red-400 uppercase tracking-wider">{labelA}</span>
        </div>
        <div className="flex-1 relative">
          <div className="bg-pagx-bg border border-pagx-border rounded-full h-3 overflow-hidden">
            <div className="h-full rounded-full bg-gradient-to-r from-red-700 to-red-500 transition-all duration-700" style={{ width: `${wA}%` }} />
          </div>
        </div>
        <div className="w-24 text-right flex-shrink-0">
          <span className="text-xs font-black text-red-400 counter">{fmt(valA)}</span>
        </div>
      </div>
      {/* Scenario B */}
      <div className="flex items-center gap-3">
        <div className="w-28 text-right flex-shrink-0">
          <span className="text-[10px] font-bold text-pagx-accent uppercase tracking-wider">{labelB}</span>
        </div>
        <div className="flex-1 relative">
          <div className="bg-pagx-bg border border-pagx-border rounded-full h-3 overflow-hidden">
            <div className="h-full rounded-full transition-all duration-700"
              style={{ width: `${wB}%`, background: 'linear-gradient(to right, #065f46, #10b981)', boxShadow: '0 0 8px rgba(16,185,129,0.4)' }} />
          </div>
        </div>
        <div className="w-24 flex items-center gap-1.5 flex-shrink-0 justify-end">
          <span className="text-xs font-black text-pagx-accent counter">{fmt(valB)}</span>
          <span className="text-[9px] bg-emerald-950/60 text-pagx-accent border border-pagx-accent/30 px-1.5 py-0.5 rounded font-bold">
            -{delta}%
          </span>
        </div>
      </div>
    </div>
  );
}

const METRICS = [
  {
    key: 'economic_loss_crore',
    label: 'Economic Losses',
    icon: '💰',
    unit: ' Cr BDT',
    desc: 'Total projected economic damage and crop losses',
    lowerIsBetter: true,
  },
  {
    key: 'lives_affected',
    label: 'Lives Affected',
    icon: '👥',
    unit: '',
    desc: 'Displaced and directly affected people',
    lowerIsBetter: true,
    formatFn: v => v.toLocaleString() + ' people',
  },
  {
    key: 'infra_damage_percent',
    label: 'Infrastructure Damage',
    icon: '🏗️',
    unit: '%',
    desc: 'Roads, embankments, and public structures destroyed',
    lowerIsBetter: true,
  },
  {
    key: 'recovery_time_months',
    label: 'Recovery Time',
    icon: '⏱️',
    unit: ' months',
    desc: 'Estimated time to restore normalcy',
    lowerIsBetter: true,
  },
  {
    key: 'resilience_score',
    label: 'Resilience Score',
    icon: '🛡️',
    unit: '/100',
    desc: 'Ability to adapt, recover, and reduce future risk',
    lowerIsBetter: false,
  },
];

export default function Simulator({ districtData }) {
  const [activeMetric, setActiveMetric] = useState(null);

  if (!districtData) return (
    <div className="flex flex-col items-center justify-center h-64 text-center border border-pagx-border rounded-2xl bg-pagx-surface/40">
      <div className="text-5xl mb-4 opacity-30">🔮</div>
      <p className="text-slate-500 text-sm">Select a district to simulate Bangladesh 2035 futures</p>
    </div>
  );

  const aigc = districtData.aigc || {};
  const scA = aigc.scenario_a || { economic_loss_crore: 120, lives_affected: 180000, infra_damage_percent: 75, recovery_time_months: 12, resilience_score: 20 };
  const scB = aigc.scenario_b || { economic_loss_crore: 15, lives_affected: 8000, infra_damage_percent: 12, recovery_time_months: 2, resilience_score: 88 };

  const savedLives = (scA.lives_affected || 0) - (scB.lives_affected || 0);
  const savedMoney = (scA.economic_loss_crore || 0) - (scB.economic_loss_crore || 0);
  const roiPct = scA.economic_loss_crore > 0 ? Math.round((savedMoney / scA.economic_loss_crore) * 100) : 0;
  const timeGain = (scA.recovery_time_months || 0) - (scB.recovery_time_months || 0);

  return (
    <div className="space-y-6 animate-slide-up">
      {/* Header */}
      <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 p-6 relative overflow-hidden">
        <div className="absolute top-0 right-0 w-48 h-48 bg-pagx-accent/5 rounded-full blur-3xl pointer-events-none" />
        <div className="flex items-start justify-between gap-4">
          <div>
            <div className="flex items-center gap-2 mb-2">
              <span className="text-2xl">🔮</span>
              <h2 className="text-xl font-black text-white">Bangladesh 2035 Scenario Simulator</h2>
            </div>
            <p className="text-slate-400 text-sm leading-relaxed max-w-2xl">
              AI-modeled long-term futures comparing inaction versus anticipatory governance.
              Based on current climate data from <span className="text-pagx-accent font-semibold">{districtData.region}</span>.
            </p>
          </div>
          <div className="text-right flex-shrink-0">
            <div className="text-[10px] text-slate-500 uppercase tracking-wider mb-1">ROI of Action</div>
            <div className="text-3xl font-black text-pagx-accent counter">+{roiPct}%</div>
          </div>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {[
          { label: 'Lives Protected', value: savedLives.toLocaleString(), sub: 'people saved', icon: '❤️', color: 'text-red-400' },
          { label: 'Economic Savings', value: `${savedMoney.toLocaleString()} Cr`, sub: 'BDT preserved', icon: '💰', color: 'text-pagx-accent' },
          { label: 'Recovery Faster', value: `${timeGain} months`, sub: 'sooner recovery', icon: '⚡', color: 'text-pagx-blue' },
          { label: 'Resilience Gain', value: `+${(scB.resilience_score || 0) - (scA.resilience_score || 0)} pts`, sub: 'resilience index', icon: '🛡️', color: 'text-pagx-purple' },
        ].map(kpi => (
          <div key={kpi.label} className="bg-pagx-surface/60 border border-pagx-border rounded-2xl p-4 hover:border-pagx-border/80 transition">
            <div className="flex items-center gap-2 mb-2">
              <span className="text-xl">{kpi.icon}</span>
              <span className="text-[10px] text-slate-500 uppercase tracking-wider font-semibold">{kpi.label}</span>
            </div>
            <div className={`text-2xl font-black counter ${kpi.color}`}>{kpi.value}</div>
            <div className="text-[10px] text-slate-500 mt-1">{kpi.sub}</div>
          </div>
        ))}
      </div>

      {/* Comparison Header */}
      <div className="flex flex-col md:flex-row gap-4 mb-2">
        <div className="flex-1 flex items-center gap-3 bg-red-950/20 border border-red-800/30 rounded-xl p-4">
          <span className="text-2xl flex-shrink-0">🔴</span>
          <div>
            <div className="text-sm font-bold text-red-400">Scenario A: No Action</div>
            <div className="text-[10px] text-slate-500">Status quo — reactive disaster response only</div>
          </div>
        </div>
        <div className="flex-1 flex items-center gap-3 bg-pagx-accentGlow border border-pagx-accent/30 rounded-xl p-4">
          <span className="text-2xl flex-shrink-0">🟢</span>
          <div>
            <div className="text-sm font-bold text-pagx-accent">Scenario B: Anticipatory Action</div>
            <div className="text-[10px] text-slate-500">PAG-X AI-driven early response activated</div>
          </div>
        </div>
      </div>

      {/* All metric comparisons */}
      <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 divide-y divide-pagx-border overflow-hidden">
        {METRICS.map(m => {
          const vA = scA[m.key] || 0;
          const vB = scB[m.key] || 0;
          return (
            <div key={m.key} className={`p-5 transition-colors cursor-pointer ${activeMetric === m.key ? 'bg-pagx-accentGlow/30' : 'hover:bg-pagx-border/10'}`}
              onClick={() => setActiveMetric(activeMetric === m.key ? null : m.key)}>
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-2">
                  <span className="text-lg">{m.icon}</span>
                  <span className="text-sm font-bold text-white">{m.label}</span>
                </div>
                <span className="text-[10px] text-slate-500 hidden md:block">{m.desc}</span>
              </div>
              <DeltaBar
                labelA="No Action" valA={vA}
                labelB="Early Action" valB={vB}
                unit={m.unit}
                lowerIsBetter={m.lowerIsBetter}
                formatFn={m.formatFn}
              />
              {activeMetric === m.key && (
                <div className="mt-3 bg-pagx-bg rounded-xl p-3 border border-pagx-border/50 animate-fade-in">
                  <p className="text-xs text-slate-400 leading-relaxed">{m.desc}. The Scenario B value represents outcomes when PAG-X anticipatory alerts trigger pre-positioning, evacuations, and infrastructure protection 72+ hours before disaster impact.</p>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}

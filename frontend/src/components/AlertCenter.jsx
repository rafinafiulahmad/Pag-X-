// frontend/src/components/AlertCenter.jsx
import React, { useState, useEffect, useRef } from 'react';

const CHANNEL_ICONS = { sms: '📱', dashboard: '💻', ussd: '📟', radio: '📻' };
const LEVEL_STYLES = {
  Critical: 'text-red-400 bg-red-950/40 border-red-800/40',
  High: 'text-orange-400 bg-orange-950/40 border-orange-800/40',
  Moderate: 'text-yellow-400 bg-yellow-950/40 border-yellow-800/40',
  Low: 'text-emerald-400 bg-emerald-950/40 border-emerald-800/40',
};

function SoundWave({ active }) {
  const bars = [3, 6, 4, 8, 5, 7, 3, 9, 4, 6, 2, 7, 5];
  return (
    <div className="flex items-center gap-0.5 h-8">
      {bars.map((h, i) => (
        <div key={i} className={`w-1 rounded-full transition-all duration-300 ${active ? 'bg-red-500' : 'bg-pagx-border'}`}
          style={{
            height: active ? `${h * 3}px` : '4px',
            animationDelay: `${i * 0.08}s`,
            animation: active ? `soundBar 0.8s ease-in-out ${i * 0.08}s infinite alternate` : 'none',
          }} />
      ))}
      <style>{`
        @keyframes soundBar {
          from { transform: scaleY(0.4); }
          to { transform: scaleY(1); }
        }
      `}</style>
    </div>
  );
}

export default function AlertCenter({ districtData }) {
  const [alerts, setAlerts] = useState([]);
  const [speaking, setSpeaking] = useState(false);
  const synthRef = useRef(null);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    if (typeof window !== 'undefined' && window.speechSynthesis) {
      synthRef.current = window.speechSynthesis;
    }
    fetchAlerts();
  }, []);

  async function fetchAlerts() {
    try {
      const res = await fetch('/api/alerts');
      if (res.ok) setAlerts(await res.json());
    } catch (e) { console.error('Alerts fetch failed', e); }
  }

  function handleSpeak() {
    if (!synthRef.current || !districtData) return;
    if (speaking) { synthRef.current.cancel(); setSpeaking(false); return; }

    const script = districtData?.aigc?.bangla_citizen_advisory || '';
    if (!script) return;

    const utt = new SpeechSynthesisUtterance(script);
    const voices = synthRef.current.getVoices();
    const bnVoice = voices.find(v => v.lang.startsWith('bn') || v.lang.includes('BD'));
    if (bnVoice) utt.voice = bnVoice;
    utt.lang = 'bn-BD';
    utt.rate = 0.85;
    utt.pitch = 1.0;
    utt.onend = () => setSpeaking(false);
    utt.onerror = () => setSpeaking(false);
    setSpeaking(true);
    synthRef.current.speak(utt);
  }

  useEffect(() => () => { if (synthRef.current) synthRef.current.cancel(); }, []);

  const filteredAlerts = filter === 'all' ? alerts : alerts.filter(a => a.risk_level === filter);
  const aigc = districtData?.aigc || {};

  return (
    <div className="space-y-6 animate-slide-up">
      {/* Bangla Voice Terminal */}
      {districtData && (
        <div className="rounded-2xl border border-red-800/30 bg-red-950/10 p-6 relative overflow-hidden">
          <div className="absolute top-0 right-0 w-32 h-32 bg-red-500/5 rounded-full blur-3xl" />
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-2">
              <span className="text-xl">🔊</span>
              <div>
                <h3 className="text-sm font-bold text-white">বাংলা ভয়েস সতর্কতা (Bangla Voice Alert)</h3>
                <p className="text-[10px] text-slate-500">AI-generated emergency broadcast · Radio / Public Mic</p>
              </div>
            </div>
            <span className={`text-[10px] font-bold px-2.5 py-1 rounded-full border ${LEVEL_STYLES[districtData.risk_level] || LEVEL_STYLES.Low}`}>
              {districtData.risk_level}
            </span>
          </div>

          {aigc.bangla_citizen_advisory ? (
            <>
              <div className="bg-pagx-bg border border-pagx-border rounded-xl p-5 mb-4 relative">
                <p className="text-base text-white leading-loose font-sans">{aigc.bangla_citizen_advisory}</p>
              </div>

              {/* Emergency Alert text */}
              {aigc.emergency_alert && (
                <div className="bg-red-950/30 border border-red-800/30 rounded-xl p-4 mb-4">
                  <div className="text-[10px] text-red-400 font-semibold uppercase tracking-wider mb-1">📡 Broadcast Alert</div>
                  <p className="text-sm text-red-200 font-semibold">{aigc.emergency_alert}</p>
                </div>
              )}

              <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
                <SoundWave active={speaking} />
                <div className="flex flex-wrap gap-3 justify-end w-full sm:w-auto">
                  <button onClick={fetchAlerts}
                    className="flex-1 sm:flex-none px-4 py-2 text-xs text-slate-400 bg-pagx-bg border border-pagx-border rounded-xl hover:text-slate-200 transition">
                    🔄 Refresh
                  </button>
                  <button onClick={handleSpeak}
                    className={`flex-1 sm:flex-none px-5 py-2 text-xs font-bold rounded-xl transition flex items-center justify-center gap-2 ${
                      speaking
                        ? 'bg-slate-800 border border-slate-700 text-red-400'
                        : 'bg-red-600 hover:bg-red-500 text-white shadow-[0_0_15px_rgba(239,68,68,0.3)]'
                    }`}>
                    {speaking ? '⏹️ Stop Alert' : '🔊 Play Bangla Alert (TTS)'}
                  </button>
                </div>
              </div>
            </>
          ) : (
            <p className="text-slate-500 text-sm text-center py-4">No alert generated — trigger a demo scenario first.</p>
          )}
        </div>
      )}

      {/* Action Plans */}
      {districtData && (aigc.ngo_action_plan || aigc.government_action_plan) && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {aigc.ngo_action_plan && (
            <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 p-5">
              <h4 className="text-sm font-bold text-white mb-3 flex items-center gap-2">🤝 NGO Action Plan</h4>
              <ul className="space-y-2">
                {aigc.ngo_action_plan.map((step, i) => (
                  <li key={i} className="flex items-start gap-2 text-xs text-slate-300">
                    <span className="text-pagx-accent font-bold flex-shrink-0 mt-0.5">{i+1}.</span>
                    <span className="leading-relaxed">{step}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}
          {aigc.government_action_plan && (
            <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 p-5">
              <h4 className="text-sm font-bold text-white mb-3 flex items-center gap-2">🏛️ Government Action Plan</h4>
              <ul className="space-y-2">
                {aigc.government_action_plan.map((step, i) => (
                  <li key={i} className="flex items-start gap-2 text-xs text-slate-300">
                    <span className="text-pagx-blue font-bold flex-shrink-0 mt-0.5">{i+1}.</span>
                    <span className="leading-relaxed">{step}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}

      {/* Alerts Log */}
      <div className="rounded-2xl border border-pagx-border bg-pagx-surface/40 overflow-hidden">
        <div className="flex items-center justify-between px-5 py-3.5 border-b border-pagx-border">
          <div className="flex items-center gap-2">
            <span className="text-sm">📋</span>
            <span className="text-sm font-bold text-white">Alert Dispatch Log</span>
            <span className="text-[10px] bg-pagx-border text-slate-400 px-2 py-0.5 rounded-full">{filteredAlerts.length}</span>
          </div>
          <div className="flex gap-1">
            {['all','Critical','High','Moderate'].map(f => (
              <button key={f} onClick={() => setFilter(f)}
                className={`text-[10px] px-2.5 py-1 rounded-lg transition font-semibold ${
                  filter === f ? 'bg-pagx-accent text-slate-950' : 'bg-pagx-bg border border-pagx-border text-slate-400 hover:text-slate-200'
                }`}>
                {f === 'all' ? 'All' : f}
              </button>
            ))}
          </div>
        </div>

        <div className="max-h-72 overflow-y-auto divide-y divide-pagx-border/50">
          {filteredAlerts.length > 0 ? filteredAlerts.map(alert => (
            <div key={alert.id} className="px-5 py-4 hover:bg-pagx-border/10 transition-colors">
              <div className="flex items-start justify-between gap-4">
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-1.5 flex-wrap">
                    <span className="text-xs font-bold text-slate-100">{alert.region}</span>
                    <span className={`text-[9px] font-bold px-2 py-0.5 rounded-full border ${LEVEL_STYLES[alert.risk_level] || LEVEL_STYLES.Low}`}>
                      {alert.risk_level}
                    </span>
                    <span className="text-[9px] text-slate-500">{alert.disaster_type}</span>
                  </div>
                  <p className="text-xs text-slate-400 leading-relaxed truncate">{alert.alert_text}</p>
                </div>
                <div className="flex-shrink-0 text-right">
                  <div className="text-xs text-slate-500 mb-1">
                    {CHANNEL_ICONS[alert.channel] || '📡'} {alert.channel}
                  </div>
                  <div className="text-[10px] text-slate-600 font-mono">
                    {new Date(alert.sent_at).toLocaleTimeString()}
                  </div>
                </div>
              </div>
            </div>
          )) : (
            <div className="text-center text-slate-500 text-sm py-10">
              No alerts in log — trigger a demo to generate events
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

// frontend/src/components/MapView.jsx
import React, { useEffect, useRef, useState } from 'react';
import { DISTRICTS, DISTRICT_COORDS } from '../data/districts';

const HAZARD_COLORS = {
  Flood: '#3b82f6',
  Cyclone: '#ef4444',
  Drought: '#f97316',
  Heatwave: '#eab308',
  'River Erosion': '#8b5cf6',
  Default: '#10b981',
};

function getLevelColor(level) {
  return { Critical: '#ef4444', High: '#f97316', Moderate: '#eab308', Low: '#10b981', Safe: '#06b6d4' }[level] || '#10b981';
}

const HAZARD_ICONS = { Flood: '🌊', Cyclone: '🌀', Drought: '☀️', Heatwave: '🔥', 'River Erosion': '🏔️' };

export default function MapView({ districtsData, activeDistrict, onSelectDistrict }) {
  const mapRef = useRef(null);
  const mapInstance = useRef(null);
  const layerGroup = useRef(null);

  // Search input state
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);

  useEffect(() => {
    if (!window.L || mapInstance.current) return;
    const L = window.L;
    const map = L.map(mapRef.current, {
      center: [23.68, 90.35],
      zoom: 7,
      zoomControl: true,
      attributionControl: false,
      preferCanvas: true,
    });
    L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_nolabels/{z}/{x}/{y}{r}.png', { maxZoom: 18 }).addTo(map);
    // District name labels layer
    L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_only_labels/{z}/{x}/{y}{r}.png', { maxZoom: 18 }).addTo(map);

    mapInstance.current = map;
    layerGroup.current = L.layerGroup().addTo(map);
  }, []);

  useEffect(() => {
    if (!mapInstance.current || !layerGroup.current || !window.L) return;
    const L = window.L;
    layerGroup.current.clearLayers();

    districtsData.forEach(d => {
      const coord = DISTRICT_COORDS[d.name];
      if (!coord) return;
      const isSelected = activeDistrict === d.name;
      const isCritical = d.risk_level === 'Critical';
      const color = getLevelColor(d.risk_level);
      const hazardIcon = HAZARD_ICONS[d.primary_disaster] || '⚠️';
      const score = Math.round(d.overall_score || 0);

      // Outer glow ring
      L.circle([coord.lat, coord.lon], {
        radius: isCritical ? 55000 : isSelected ? 48000 : 32000,
        color, fillColor: color,
        fillOpacity: isSelected ? 0.15 : 0.08,
        weight: isSelected ? 2.5 : 1,
        dashArray: isCritical ? '6 4' : null,
      }).addTo(layerGroup.current);

      // Core marker
      const coreCircle = L.circle([coord.lat, coord.lon], {
        radius: 9000,
        color: '#ffffff',
        fillColor: color,
        fillOpacity: 0.9,
        weight: isSelected ? 3 : 1.5,
      }).addTo(layerGroup.current);

      // Rich popup
      const popupHtml = `
        <div style="min-width:200px;font-family:'Inter',sans-serif">
          <div style="border-bottom:1px solid #1e2d40;padding-bottom:8px;margin-bottom:8px">
            <div style="font-size:15px;font-weight:800;color:#fff">${coord.bn}</div>
            <div style="font-size:10px;color:#64748b;margin-top:2px">${d.name} District</div>
          </div>
          <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:6px">
            <span style="font-size:11px;color:#94a3b8">Primary Hazard</span>
            <span style="font-size:12px;font-weight:700;color:${color}">${hazardIcon} ${d.primary_disaster}</span>
          </div>
          <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px">
            <span style="font-size:11px;color:#94a3b8">Risk Level</span>
            <span style="font-size:12px;font-weight:700;color:${color}">${d.risk_level}</span>
          </div>
          <div style="background:#0d1626;border-radius:8px;padding:8px">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px">
              <span style="font-size:10px;color:#64748b">Risk Score</span>
              <span style="font-size:14px;font-weight:900;color:${color}">${score}%</span>
            </div>
            <div style="background:#1e2d40;border-radius:4px;height:4px;overflow:hidden">
              <div style="background:${color};width:${score}%;height:100%;border-radius:4px"></div>
            </div>
          </div>
          <div style="margin-top:8px;font-size:10px;color:#10b981;font-weight:600;text-align:center;cursor:pointer">
            Click to view full analysis →
          </div>
        </div>`;

      coreCircle.bindPopup(popupHtml, { className: 'pagx-popup' });

      const select = () => onSelectDistrict(d.name);
      coreCircle.on('click', select);
      L.circle([coord.lat, coord.lon], { radius: 55000, color: 'transparent', fillColor: 'transparent', fillOpacity: 0 })
        .addTo(layerGroup.current)
        .on('click', select);
    });

    // Pan to active district
    if (activeDistrict && DISTRICT_COORDS[activeDistrict]) {
      const c = DISTRICT_COORDS[activeDistrict];
      mapInstance.current.flyTo([c.lat, c.lon], 8.5, { animate: true, duration: 1.2 });
    }
  }, [districtsData, activeDistrict, onSelectDistrict]);

  // Handle district search queries
  const handleSearch = (e) => {
    const query = e.target.value;
    setSearchQuery(query);
    if (!query.trim()) {
      setSearchResults([]);
      return;
    }
    const q = query.toLowerCase();
    const matches = DISTRICTS.filter(d => 
      d.name.toLowerCase().includes(q) || 
      d.bn.includes(q) || 
      d.division.toLowerCase().includes(q)
    ).slice(0, 5); // Limit results to 5
    setSearchResults(matches);
  };

  const handleSelectSearchResult = (districtName) => {
    onSelectDistrict(districtName);
    setSearchQuery('');
    setSearchResults([]);
  };

  return (
    <div className="relative w-full h-full flex flex-col gap-4 md:block">
      <div ref={mapRef} className="w-full h-full rounded-2xl overflow-hidden shadow-inner border border-pagx-border" style={{ minHeight: 380 }} />
      
      {/* Floating Dynamic Search Panel (TASK 5) */}
      <div className="absolute top-4 right-4 z-[999] w-60 sm:w-64 glass border border-pagx-border rounded-xl shadow-2xl p-2 animate-fade-in">
        <div className="relative">
          <input
            type="text"
            value={searchQuery}
            onChange={handleSearch}
            placeholder="🔍 Search district (e.g. Kurigram, সিলেট)..."
            className="w-full bg-pagx-bg/80 border border-pagx-border rounded-lg px-3 py-1.5 pl-8 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:ring-1 focus:ring-pagx-accent transition-all duration-300"
          />
          <span className="absolute left-2.5 top-2 text-[10px] opacity-40">🔍</span>
          {searchQuery && (
            <button
              onClick={() => { setSearchQuery(''); setSearchResults([]); }}
              className="absolute right-2 top-1.5 text-xs text-slate-500 hover:text-slate-300 transition-colors"
            >
              ×
            </button>
          )}
        </div>
        {/* Search Results Dropdown */}
        {searchResults.length > 0 && (
          <div className="mt-1.5 bg-slate-950/95 border border-pagx-border rounded-lg divide-y divide-pagx-border/30 overflow-hidden shadow-2xl animate-slide-up">
            {searchResults.map(match => (
              <button
                key={match.id}
                onClick={() => handleSelectSearchResult(match.name)}
                className="w-full px-3 py-2 text-left text-xs text-slate-300 hover:bg-pagx-accentGlow hover:text-pagx-accent flex justify-between items-center transition-colors"
              >
                <span className="font-semibold">{match.bn} <span className="text-[10px] text-slate-500 font-normal">({match.name})</span></span>
                <span className="text-[9px] bg-slate-900 border border-pagx-border px-1.5 py-0.5 rounded text-slate-400">{match.division}</span>
              </button>
            ))}
          </div>
        )}
      </div>

      {/* Legends Wrapper - Relative stacking on mobile, absolute positioning on desktop */}
      <div className="flex flex-col sm:flex-row gap-4 md:block pointer-events-none">
        {/* Legend */}
        <div className="md:absolute md:bottom-4 md:left-4 glass border border-pagx-border rounded-xl p-4 md:z-[999] text-xs space-y-2 flex-1 pointer-events-auto">
          <p className="text-slate-400 font-semibold uppercase tracking-wider text-[10px]">Risk Scale</p>
          <div className="grid grid-cols-5 sm:grid-cols-1 gap-2">
            {[['Critical','#ef4444'],['High','#f97316'],['Moderate','#eab308'],['Low','#10b981'],['Safe','#06b6d4']].map(([l,c]) => (
              <div key={l} className="flex items-center gap-2">
                <span className="w-2.5 h-2.5 rounded-full flex-shrink-0" style={{background:c}} />
                <span className="text-slate-300 text-[10px] sm:text-xs">{l}</span>
              </div>
            ))}
          </div>
        </div>
        
        {/* Hazard legend */}
        <div className="md:absolute md:bottom-4 md:right-4 glass border border-pagx-border rounded-xl p-4 md:z-[999] text-xs space-y-2 flex-1 pointer-events-auto">
          <p className="text-slate-400 font-semibold uppercase tracking-wider text-[10px]">Hazard Types</p>
          <div className="grid grid-cols-5 sm:grid-cols-1 gap-2">
            {Object.entries(HAZARD_ICONS).map(([h,icon]) => (
              <div key={h} className="flex items-center gap-2">
                <span>{icon}</span>
                <span className="text-slate-300 text-[10px] sm:text-xs">{h}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

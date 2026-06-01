# PAG-X Climate Intelligence Platform
## Executive & Jury Demo Script

This document details the exact clicks, screens, and naration scripts for the 3-minute and 5-minute PAG-X platform live demonstrations.

---

## 👨‍💼 1. The 3-Minute Executive Demo Script

**Target Audience:** Competition Jury, Executive Evaluators  
**Goal:** Highlight real-time data fusing, AI warning synthesis, and high-availability mobile capabilities within 180 seconds.

### Segment 1: The Climate Digital Twin (0:00 - 0:45)
*   **Active Screen**: [LoginPage](file:///home/devil/Desktop/pag-system/frontend/src/LoginPage.jsx) ➔ [Risk Map](file:///home/devil/Desktop/pag-system/frontend/src/components/MapView.jsx)
*   **Exact Action**:
    1.  The app boots pre-filled with admin credentials. Click **Access Platform**.
    2.  The interactive, glassmorphic dark-theme dashboard opens instantly (under 110ms).
    3.  Hover cursor over the Leaflet map markers to reveal the custom `.pagx-popup` tools.
    4.  Use the top-right floating Search Bar. Type **Kurigram** and press Enter. The map pans instantly to Kurigram, highlighting its red "Critical" risk ring.
*   **Exact Narration**:  
    *"Good afternoon, distinguished judges. Welcome to PAG-X, the operational Climate Intelligence Digital Twin of Bangladesh. The interface you are seeing loaded in less than 110 milliseconds. As we explore the map canvas, you can see all 64 districts are actively mapped. Let's focus on Kurigram—a historically high-exposure northern basin. PAG-X has calculated a Critical Risk Index of 92%, driven by real-time precipitation sensors and decadal EM-DAT history."*

### Segment 2: AI Bangla Voice Advisories (0:45 - 1:30)
*   **Active Screen**: [District View Panel](file:///home/devil/Desktop/pag-system/frontend/src/components/DistrictView.jsx) ➔ [Alert Center Tab](file:///home/devil/Desktop/pag-system/frontend/src/components/AlertCenter.jsx)
*   **Exact Action**:
    1.  On the navigation tabs, click the **Alert Center** icon button.
    2.  Point the cursor to the **বাংলা ভয়েস সতর্কতা (Bangla Voice Alert)** terminal.
    3.  Click the glowing red button: **🔊 Play Bangla Alert (TTS)**.
    4.  Let the client-side text-to-speech engine read the first sentence of the Bangla broadcast script aloud.
    5.  Click **⏹️ Stop Alert** to resume narration.
*   **Exact Narration**:  
    *"Analytics alone cannot protect lives. Let's switch to the Alert Center. Instantly, PAG-X’s generative AI layer has synthesized a context-aware public advisory warning. Let's play the Bangla broadcast warning, designed to be played over local public mics and SMS networks, immediately bridging the gap between scientific forecasts and vulnerable communities."*

### Segment 3: The 2035 Future Simulator & Wrap-Up (1:30 - 3:00)
*   **Active Screen**: [Simulator Tab](file:///home/devil/Desktop/pag-system/frontend/src/components/Simulator.jsx)
*   **Exact Action**:
    1.  On the navigation tabs, click the **Simulator** tab.
    2.  Click the first metric progress bar (**Precipitation Loading / Lives Protected**) to slide open the detail panel.
    3.  Hover over the **Overall SDG Score** badge on the SDG tab briefly if time allows, otherwise point to the dynamic ROI index (+85% Preserved BDT crops).
*   **Exact Narration**:  
    *"Proactive governance requires foresight. Our Future Simulator allows decision-makers to A/B test emergency timelines: Scenario A, reactive status quo response, versus Scenario B, PAG-X anticipatory intervention. The engine projects 172,000 lives protected, BDT 105 Crore preserved, and a massive 85% return on investment. PAG-X shifts climate finance from post-disaster repair to proactive, data-driven adaptation. Thank you."*

---

## 👨‍💼 2. The 5-Minute Deep-Dive Demo Script

**Target Audience:** Technical Judges, Climate Tech Evaluators  
**Goal:** Deep-dive into technical parameters, manual override sandboxes, and UN SDG mappings.

### Segment 1: Ingestion & Spatial Override Sandbox (0:00 - 1:30)
*   **Active Screen**: [Risk Map](file:///home/devil/Desktop/pag-system/frontend/src/components/MapView.jsx) ➔ [District View Overrides](file:///home/devil/Desktop/pag-system/frontend/src/components/DistrictView.jsx)
*   **Exact Action**:
    1.  Enter the platform. Select **Sylhet** via the map interface.
    2.  Scroll down the District View sidebar to the **Manual Climate Override Form**.
    3.  Double-click the **Rainfall MM** input box. Backspace, type **480** (heavy monsoon simulation).
    4.  Double-click the **River Level M** input box. Backspace, type **9.2** (critical flash flooding).
    5.  Click the **⚡ Submit Override** button.
    6.  Observe the Circular gauges and Risk indicators instantly update to Critical (Red) in real-time.
*   **Exact Narration**:  
    *"We begin our deep-dive in the spatial overlay. When field administrators identify local physical shifts, they can immediately execute security-hardened overrides. Let's simulate a critical monsoon wave in Sylhet. We increase the rainfall to 480mm and hydrology level to 9.2 meters. Fusing these values with historical CRED exposure indexes, the multi-hazard risk engine updates to a Critical risk score in real-time."*

### Segment 2: AI Studio & NGO Logistics (1:30 - 3:00)
*   **Active Screen**: [AIGC Studio Tab](file:///home/devil/Desktop/pag-system/frontend/src/components/AigcStudio.jsx)
*   **Exact Action**:
    1.  Click the **AIGC Studio** navigation tab.
    2.  Scroll down to observe the **NGO Action Plan** and **Government Action Plan** side-by-side grids.
    3.  Hover over the specific NGO step showing water sanitation kit coordinates.
*   **Exact Narration**:  
    *"Next, we enter the AIGC Studio. Rather than generating generic summaries, PAG-X parses the overridden weather parameters to generate distinct, actionable operational workflows. The government panel details dam gates and military deployment, while the NGO panel coordinates dry food and medical aid, optimizing resource dispatch before the flood crest arrives."*

### Segment 3: UN SDG Mapping (3:00 - 4:00)
*   **Active Screen**: [SDG Dashboard](file:///home/devil/Desktop/pag-system/frontend/src/components/SDGImpact.jsx)
*   **Exact Action**:
    1.  Click the **SDG Impact** navigation tab.
    2.  Point the cursor to the glowing **UN SDG Impact Engine** header.
    3.  Hover over the radial progress bars for **SDG 1 (No Poverty)** and **SDG 13 (Climate Action)**.
*   **Exact Narration**:  
    *"Humanitarian efforts must align with global standards. The SDG Impact Engine maps early warnings directly to United Nations Sustainable Development Goals. By initiating mobile early cash transfers to prevent distress asset sales, we mathematically score progress across SDGs 1, 3, 9, 11, and 13, creating a verifiable audit trail for international climate funders."*

### Segment 4: Future ROI & Performance Wrap-Up (4:00 - 5:00)
*   **Active Screen**: [Simulator Tab](file:///home/devil/Desktop/pag-system/frontend/src/components/Simulator.jsx)
*   **Exact Action**:
    1.  Click the **Simulator** tab.
    2.  Select and expand the **Economic Loss** metric delta bar.
    3.  Hover over the final **ROI of Action** metric (+85%).
*   **Exact Narration**:  
    *"Finally, the Future Simulator calculates the economic ROI of proactive interventions. By comparing a No-Action future with early intervention, PAG-X proves that every dollar spent on anticipatory systems saves seven times that in post-disaster recovery. Lightweight and responsive, PAG-X is fully hardened, completely responsive on mobile, and ready to deploy globally. Thank you for your time."*

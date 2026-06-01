# CHANGELOG

All notable changes to the **PAG-X Climate Intelligence Platform** are documented in this file.

## [4.1.0] - 2026-06-01

### Added
- **Unified 64-District Spatial Demographics Registry (`districts.js`)**: Integrated BBS 2022 Census data, coordinates, areas, division labels, and Bangla translations for all 64 districts in Bangladesh.
- **Anticipatory Socioeconomic Impact Cards**: Designed a 2x2 grid in `DistrictView.jsx` representing Population at Risk, Est. Economic Loss (BDT Crore), Schools Vulnerable, and Clinics at Risk with dynamic formulas.
- **District Diagnostic Risk Bar Panel**: Detailed percentage breakdowns of Rainfall Loading, River Level telemetry, Historical Decadal Exposure, and Projection Long-Term Climate Trends.
- **Miniature Resilience Circular Gauge**: Visual circular SVG scoring adaptation capacity (Poor, Weak, Moderate, Strong, Excellent).
- **Interactive District Search Bar**: Floating search bar on `MapView.jsx` canvas allowing users to search in English/Bangla with auto-suggestions.
- **Exposed Mymensingh (Erosion) Preset**: Discovered and enabled Mymensingh to bottom selector panel.
- **Visual AIGC Sandbox Workflow**: Interactive denoising GPU status logs inside the AIGC Studio page, displaying generated PNG preview assets.

### Fixed
- **JSX Reasoning Bug**: Fixed rendering error where `{districtData.reasoning}` was represented inside static double quotes `" {districtData.reasoning} "` on line 166. Supports loading and multiline states now.

### Removed
- **Legacy Components**: Pruned unused components `SVGMap.jsx`, `FullMapView.jsx`, and `LowBandwidthView.jsx` to clean technical debt.

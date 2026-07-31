# Master System Prompt: Real-Time Quantitative Terminal & Physics-Driven Analytics Dashboard

> **Use this prompt to build a wowed, hyper-dense, data-rich quantitative terminal application for ANY domain (IoT, SaaS, Infrastructure, Cyber, Logistics, Biometrics, Robotics, Esports, etc.) matching the sleek aesthetic, animated canvas physics, and interactive plot styling of the Stock Quantitative Terminal.**

---

## 🚀 Prompt Template (Copy & Paste for LLM Generation)

```text
You are an expert Frontend Architect and UI/UX Designer specialized in creating high-density, real-time quantitative terminal web applications.

Create a single-file (or clean modular) interactive web dashboard for the following domain: [INSERT YOUR DOMAIN HERE, e.g., "IoT Industrial Fleet Telemetry", "SaaS Growth & Churn Engine", "Server Infrastructure Threat Intelligence", "Robotics Fleet Operations", "Healthcare Biometrics Terminal"].

### 🎯 Key Design & Architectural Requirements

1. DESIGN AESTHETIC & DESIGN SYSTEM:
   - Theme: High-tech Quantitative Terminal Hybrid (cool gray canvas backdrop `#e5e8ee`, sleek off-white container cards `#f4f6f9`, crisp slate card borders `#d5dadf`, dark accent badges `#1e293b`).
   - Typography Pairing: 
     - Font Mono: 'JetBrains Mono' (Google Fonts) for all metrics, numbers, code tags, ticker labels, terminal text, and chart axes.
     - Font Sans: 'Inter' (Google Fonts) for clean UI headers and navigation elements.
   - Accent Palette: Crisp cobalt blue (`#2563eb`), emerald green (`#16a34a`), crimson red (`#dc2626`), amber (`#d97706`), violet (`#9333ea`).
   - UI Pill Badges & Live Status: Rounded badges with live pulsing dots (`@keyframes pulse-dot`), digital UTC real-time clock, dynamic round/iteration badges, and live indicator labels.

2. HEADER BAR:
   - Left side: Brand icon dot (`•`), uppercase category tracker label, bold terminal title.
   - Right side: Dataset selector dropdown menu (`<select>`), live status badge, session round count, real-time UTC clock ticker (`HH:MM:SS UTC`).

3. HERO METRICS & SPOTLIGHT CARDS:
   - Primary Hero Card: Giant bold headline metric (`38px` font size), metadata pill tags (e.g., win rate, efficiency, total fills, sharpe ratio), and a 4-column sub-stat breakdown grid with dynamic color-coded value cards.
   - Outlier / Spotlight Winner Card: Multiplier/Payout badge (`×6.45`, `+545.2%`), entry/current delta range, and an inline custom HTML5 canvas sparkline with smooth bezier curves and linear gradient opacity fill under the curve.

4. DYNAMIC CANVAS SIMULATIONS & INTERACTIVE PHYSICS:
   - Canvas 1: Probability Lattice (Galton Board / Monte Carlo Simulation):
     - Pure HTML5 canvas animation running at 60 FPS.
     - Simulates particles dropping through peg arrays with realistic bounce physics.
     - Live bin histogram accumulation at the bottom of the board.
     - Real-time sidebar tracking particle convergence, total dropped count, success percentage, and expected value.
     - Inset mini live line canvas overlay showing live win rate / probability convergence curve.
   - Canvas 2: Network / Topology Relationship Graph Simulation:
     - Pure HTML5 canvas rendering node-link topology.
     - Central hub node surrounded by domain nodes.
     - Pulsing node radii driven by trigonometric functions (`Math.sin(time + index)`).
     - Animated signal particles flowing continuously along connection links.
     - Legend box detailing node classifications and iteration counts, with right-hand probability metrics (`P(UP)`, `P(DOWN)`, Confidence %).
   - Canvas 3: Live Pulse Stream & Telemetry Depth Stack:
     - Dual-view HTML5 canvas combining a live orderbook/telemetry depth table (translucent red/blue depth fills) alongside a scrolling live pulse line graph with target threshold markers and countdown timer.

5. ADVANCED CHART.JS ANALYTICS GRID:
   - Cumulative Return / Telemetry Line Chart with shaded area fill vs. benchmark dashed line.
   - Horizontal Bar Chart for Max Drawdown / Failure Risk breakdown per node with dynamic threshold colors.
   - Pure HTML5 Canvas Correlation Heatmap Matrix with RGB translucent fill intensity according to matrix correlation values (0.0 to 1.0) and cell labels.
   - Doughnut Sector / Category Weighting Chart with custom cutout (`60%`) and JetBrains Mono legends.
   - Rolling Performance / Metric Ratio line chart.

6. DATA ENGINE & MULTI-DATASET DISCOVERY:
   - Support a JSON manifest format (`data/manifest.json`) or fallback dataset.
   - Allow user to switch datasets via the header `<select>` menu, instantly updating all dashboard metrics, sub-stats, graph nodes, heatmap matrices, and Chart.js instances without page refresh.

7. FOOTER STATUS BAR:
   - Sleek bottom status bar with green online indicator, model/engine version info, total processed items, dataset volume (e.g., `41.8 GB`), latency ticker (`18MS`), and engine metadata.
```

---

## 🎨 Design System CSS Variables Reference

When implementing this aesthetic, include the exact CSS root variable foundation:

```css
:root {
    --bg-color: #e5e8ee;
    --card-bg: #f4f6f9;
    --card-border: #d5dadf;
    --dark-card-bg: #14171f;
    --text-primary: #0f172a;
    --text-muted: #64748b;
    --text-light: #94a3b8;
    --accent-blue: #2563eb;
    --accent-blue-light: #60a5fa;
    --accent-red: #dc2626;
    --accent-green: #16a34a;
    --accent-amber: #d97706;
    --pill-dark: #1e293b;
    --pill-dark-text: #e2e8f0;
    --pill-blue: #dbeafe;
    --pill-blue-text: #1e40af;
    --pill-green: #dcfce7;
    --pill-green-text: #15803d;
    --pill-red: #fee2e2;
    --pill-red-text: #b91c1c;
    --font-mono: 'JetBrains Mono', monospace;
    --font-sans: 'Inter', sans-serif;
}
```

---

## 💡 Domain Adaptation Examples

Here is how to adapt each component of this terminal style to other domains:

| Component | Stock / Quant Original | IoT / Smart Factory | SaaS & Product Growth | Server & Cyber Security | Healthcare & Biometrics |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hero Metric** | Total P&L (`$438,085`) | Overall Equipment Effectiveness (OEE `94.2%`) | Net Revenue Retention / ARR (`$4.2M`) | Threat Mitigation Velocity (`99.98%`) | Patient Vital Index / Recovery Edge |
| **Sub-Stats Grid** | Top Stock Return % | Motor Temps, Vibration levels | Expansion MRR, LTV:CAC | Active Scans, Blocked IPs | HRV, SpO2, Sleep Efficiency |
| **Spotlight Card** | Top Winner Stock (`MU ×6.45`) | Peak Performing CNC Machine | Top Expansion Cohort / Enterprise Tier | Top Blocked Botnet Vector | Peak Athletic Performance Interval |
| **Probability Lattice** | Monte Carlo Trade Sim | Failure Probability per Machine Gate | User Churn Probability Funnel | Packet Dropped & Anomaly Probability | Genetic Risk Distribution Simulation |
| **Relationship Graph** | Stock Correlation Network | Factory Mesh / PLC Gateway Network | User Activity & Feature Adoption Graph | Server Subnet & IP Traffic Topology | Organ System & Neural Bio-signal Map |
| **Pulse Canvas & Depth** | L2 Orderbook & Hourly Price | Sensor Frequency & Voltage Depth Stack | Live Payment Stream & Queue Depth | Packet Throughput & Payload Buffer | Continuous ECG & Pulse Oximetry Stream |
| **Heatmap Matrix** | Stock Correlation Matrix | Sensor Cross-Interference Matrix | Feature Correlation to Retention | Firewall Port Inter-traffic Matrix | Biomarker Cross-Correlation Matrix |

---

## 🛠️ Step-by-Step Implementation Guide

1. **Setup Typography & Dependencies**:
   - Google Fonts: `JetBrains Mono` + `Inter`
   - CDN Chart.js: `<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>`

2. **Build HTML Terminal Frame**:
   - Wrap everything in `.dashboard-container` (`max-width: 1400px; margin: 0 auto; gap: 16px;`).
   - Use CSS Grid layout with responsive breakpoints (`@media (max-width: 1024px)` to collapse into single column).

3. **Implement HTML5 Physics Canvases**:
   - **Galton Board Physics**:
     - Array of pegs calculated dynamically from canvas dimensions (`W / 2` starting offset).
     - Ball update loop: gravity (`vy += 0.12`), velocity damping on collision (`vy *= -0.3`), horizontal deflection (`vx = dx/dist * 1.5`).
     - Bottom bin accumulation array (`bins[binIdx]++`).
   - **Network Graph Physics**:
     - Node array with angular positions around central hub.
     - Particle array with link progress values incremented per frame (`progress += speed`).
     - Node pulse radius modulation (`n.r + Math.sin(Date.now() * 0.002 + i) * 1.2`).
   - **Heatmap Renderer**:
     - Calculate cell size `Math.min(W / (N+1), H / (N+1))`.
     - Fill cells with `rgba(r,g,b, opacity)` scaled by correlation values.
     - Overlay numerical values using centered canvas text.

4. **Connect Dynamic JSON Data Engine**:
   - Fetch `data/manifest.json` on init to populate dataset selector.
   - On dataset change, trigger `renderAllDashboardViews(data)` to update text metrics, rebuild network graph nodes, update heatmap matrices, and destroy/re-create Chart.js instances.

---

## 📌 Prompt Usage Instructions

To generate a complete, working web application for a new domain:
1. Copy the **Prompt Template** text from above.
2. Fill in `[INSERT YOUR DOMAIN HERE]` with your chosen subject (e.g. *"Autonomous Drone Fleet Command & Sensor Telemetry"*).
3. Provide the prompt to your AI coding agent (e.g., Antigravity, Gemini, Claude).
4. The AI will generate a complete, stunning, high-density terminal webapp complete with animations, HTML5 physics canvases, and interactive Chart.js visualizations in this exact quantitative terminal style!

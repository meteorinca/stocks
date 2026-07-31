# Quantitative Portfolio Simulation & Physics-Driven Analytics Terminal

> **A high-density, interactive web terminal for visualizing stock portfolio analytics, risk telemetry, and the nature of randomness through real-time HTML5 physics simulations.**

---

##  Overview

The **Quantitative Portfolio Terminal** is a modern, single-page web application designed for deep visualization of equity portfolios, market correlations, and statistical probability distributions. Built with dynamic HTML5 canvas animations, interactive Chart.js visualizations, and a sleek quantitative aesthetic, it brings market data and probability theory to life.

The application works completely client-side for static hosting on **GitHub Pages**, while offering local Python automation scripts powered by [`yfinance`](https://github.com/ranaroussi/yfinance) to fetch fresh stock data or generate new quantitative datasets anytime.

---

##  Key Features & Interactive Visuals

### 1. 🎲 Interactive HTML5 Physics Canvases
- **Probability Lattice (Galton Board / Monte Carlo Simulation)**:
  - 60 FPS particle physics engine simulating trade outcomes dropped through volatility peg arrays.
  - Demonstrates the **Law of Large Numbers** and real-time probability density convergence.
  - Live bin histogram accumulation with sidebar edge/bias indicators, landed percentage, EV calculation, and live win-rate graph.
- **Portfolio Relationship Topology Graph**:
  - Node-link network simulation visualizing asset linkages, hub node signals, and animated pulse signal flows along connection links.
  - Real-time probability outputs ($P(\text{UP})$ vs. $P(\text{DOWN})$) driven by trigonometric radius modulation.
- **Live Telemetry & Pulse Stream**:
  - Scrolling high-frequency pulse canvas with orderbook depth stacks and target threshold indicators.
- **Pure HTML5 Correlation Heatmap**:
  - Color-coded daily returns correlation matrix with RGBA opacity mapping and cell values.

### 2.  Advanced Quantitative Analytics (Chart.js)
- **Cumulative Return**: Portfolio (equal-weight) vs. **SPY (S&P 500)** benchmark with shaded area fill.
- **Max Drawdown Breakdown**: Bar chart highlighting worst drawdowns per stock with threshold color warnings.
- **Sector Allocation**: Doughnut chart breaking down portfolio composition across tech, AI infrastructure, semiconductors, healthcare, etc.
- **Rolling Sharpe Ratio**: 63-day (~3 month) rolling risk-adjusted return comparison against SPY.

### 3.  Local Data Fetching & Dataset Switcher
- **Flask WebUI (`stock_downloader.py`)**: Local web interface to download, compute metrics for, and export custom ticker baskets directly into `data/`.
- **Dynamic Dataset Manifest**: Header dropdown in `index.html` allowing instant switching between datasets without page reloads.

---

## Repository Structure

```text
stocks/
├── index.html              # Core quantitative terminal dashboard (HTML5 + JS + Canvas + Chart.js)
├── stock_downloader.py     # Local Flask WebUI to download & export yfinance stock datasets
├── quanttest.py            # CLI backtest script & static PNG chart generator (portfolio_analysis.png)
├── portfolio_data.json     # Default 10-stock quantitative dataset (MU, ON, VRT, DELL, MSFT, etc.)
├── requirements.txt        # Python dependencies (Flask, yfinance, pandas, numpy)
├── data/                   # Saved JSON datasets & manifest configuration
│   └── manifest.json       # Manifest file mapping available datasets for index.html dropdown
└── prompt.md               # Master design system prompt & domain adaptation guide
```

---

##  Quick Start & Local Data Update Workflow

### Option 1: Static Web Dashboard (GitHub Pages)

No backend required! Simply serve `index.html` using any standard HTTP server or host directly on **GitHub Pages**.

- Open `index.html` directly in your browser, or:
- Use Python's built-in HTTP server:
  ```bash
  python -m http.server 8000
  ```
  Then navigate to `http://localhost:8000`.

---

### Option 2: Refreshing Data via Local WebUI (`stock_downloader.py`)

To fetch fresher stock data or test new ticker combinations:

#### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 2. Launch the Downloader WebUI
```bash
python stock_downloader.py
```

#### 3. Fetch New Datasets
1. Open your browser and go to `http://localhost:5000`.
2. Enter your desired stock tickers (e.g. `NVDA, AAPL, TSLA, MSFT, AMD`).
3. Select the historical lookback period (e.g., 1 Year, 2 Years, 5 Years).
4. Click **⚡ Download & Export Dataset**.

The engine will:
- Fetch historical adjusted closing prices via `yfinance`.
- Compute portfolio CAGR, Sharpe Ratio, Volatility, Max Drawdown, and Correlation Matrices.
- Save the structured JSON to `data/` and automatically register it in `data/manifest.json`.

#### 4. Deploy Updates to GitHub Pages
Commit the new files in `data/` and updated `data/manifest.json` to your repository:
```bash
git add data/
git commit -m "Update stock dataset"
git push origin main
```
Your GitHub Pages site will now display the new dataset in the header dropdown menu!

---

### Option 3: Command-Line Backtest Script (`quanttest.py`)

If you prefer running backtests via command line and generating static image charts:

```bash
python quanttest.py
```

This script will:
- Print a text summary of portfolio performance vs. SPY benchmark.
- Generate a high-resolution chart saved as `portfolio_analysis.png`.
- Export `portfolio_data.json` for static web fallback.

---

##  Aesthetic & Design System

The terminal UI is designed according to the specifications in [`prompt.md`](file:///c:/Users/dontm/Documents/mojCodexstuff/ActiveGithub/stocks/prompt.md):

| Design Element | Token / Spec |
| :--- | :--- |
| **Typography** | `JetBrains Mono` for metrics & code tags; `Inter` for headers |
| **Canvas Canvas Background** | `#e5e8ee` backdrop with `#f4f6f9` rounded card containers |
| **Card Borders** | Slate border `#d5dadf` with subtle dropshadows |
| **Color Accents** | Blue (`#2563eb`), Red (`#dc2626`), Green (`#16a34a`), Dark Slate (`#1e293b`) |

>  **Domain Adaptation**: Want to use this UI for IoT sensors, SaaS growth analytics, server security, or biometrics? Check out [`prompt.md`](file:///c:/Users/dontm/Documents/mojCodexstuff/ActiveGithub/stocks/prompt.md) for master prompt templates to adapt this aesthetic to any quantitative domain!

---

##  License

Distributed under the MIT License. Feel free to fork, customize, and extend for your own quantitative projects!

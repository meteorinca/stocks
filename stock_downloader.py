"""
Stock Downloader WebUI - Local Data Fetcher & Quant Exporter
Run: python stock_downloader.py
Opens a local WebUI at http://localhost:5000 to fetch stock data for any companies via yfinance.
Generates structured JSON datasets into data/ and updates data/manifest.json for index.html static hosting.
"""

import os
import json
from datetime import datetime, timedelta
from flask import Flask, render_template_string, request, jsonify
import yfinance as yf
import pandas as pd
import numpy as np

app = Flask(__name__)

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
MANIFEST_PATH = os.path.join(DATA_DIR, 'manifest.json')
PORTFOLIO_DATA_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'portfolio_data.json')

os.makedirs(DATA_DIR, exist_ok=True)

# Ensure manifest.json exists
def get_manifest():
    if not os.path.exists(MANIFEST_PATH):
        manifest = {
            "default": "portfolio_data.json",
            "datasets": [
                {
                    "id": "default_watchlist",
                    "name": "Quant Watchlist (10 Stocks)",
                    "file": "portfolio_data.json",
                    "tickers": ["MU", "ON", "VRT", "DELL", "MSFT", "DOCN", "MLI", "GIC", "BSX", "NFLX"],
                    "created_at": datetime.now().strftime("%Y-%m-%d")
                }
            ]
        }
        with open(MANIFEST_PATH, 'w') as f:
            json.dump(manifest, f, indent=2)
        return manifest
    try:
        with open(MANIFEST_PATH, 'r') as f:
            return json.load(f)
    except Exception:
        return {"default": "portfolio_data.json", "datasets": []}

def save_manifest(manifest):
    with open(MANIFEST_PATH, 'w') as f:
        json.dump(manifest, f, indent=2)

WEBUI_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Stock Dataset Downloader WebUI</title>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #e5e8ee;
            --card-bg: #f4f6f9;
            --card-border: #d5dadf;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --accent-blue: #2563eb;
            --accent-green: #16a34a;
            --accent-red: #dc2626;
            --font-mono: 'JetBrains Mono', monospace;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: var(--font-mono);
            background: var(--bg-color);
            color: var(--text-main);
            padding: 24px;
            display: flex;
            justify-content: center;
        }

        .container {
            width: 100%;
            max-width: 800px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .card {
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.03);
        }

        .header-title {
            font-size: 20px;
            font-weight: 800;
            margin-bottom: 4px;
        }

        .header-subtitle {
            font-size: 11px;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 20px;
        }

        .form-group {
            display: flex;
            flex-direction: column;
            gap: 6px;
            margin-bottom: 16px;
        }

        label {
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            color: var(--text-main);
        }

        input[type="text"], select {
            width: 100%;
            padding: 12px 14px;
            border: 1px solid var(--card-border);
            border-radius: 8px;
            font-family: var(--font-mono);
            font-size: 14px;
            background: #ffffff;
            color: var(--text-main);
        }

        input[type="text"]:focus, select:focus {
            outline: none;
            border-color: var(--accent-blue);
        }

        .btn-submit {
            background: var(--accent-blue);
            color: #ffffff;
            border: none;
            padding: 14px;
            border-radius: 8px;
            font-family: var(--font-mono);
            font-size: 14px;
            font-weight: 700;
            cursor: pointer;
            text-transform: uppercase;
            transition: background 0.2s;
        }

        .btn-submit:hover {
            background: #1d4ed8;
        }

        .status-box {
            margin-top: 16px;
            padding: 14px;
            border-radius: 8px;
            font-size: 12px;
            display: none;
            white-space: pre-wrap;
        }

        .status-box.success { background: #dcfce7; border: 1px solid #bbf7d0; color: #15803d; }
        .status-box.error { background: #fee2e2; border: 1px solid #fecaca; color: #b91c1c; }
        .status-box.info { background: #dbeafe; border: 1px solid #bfdbfe; color: #1e40af; }

        .dataset-list {
            list-style: none;
            display: flex;
            flex-direction: column;
            gap: 8px;
            margin-top: 12px;
        }

        .dataset-item {
            background: #ffffff;
            border: 1px solid var(--card-border);
            border-radius: 8px;
            padding: 10px 14px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 12px;
        }

        .badge {
            background: #e2e8f0;
            padding: 3px 8px;
            border-radius: 4px;
            font-size: 10px;
            font-weight: 700;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1 class="header-title">⚡ STOCK DATASET DOWNLOADER</h1>
            <div class="header-subtitle">LOCAL YFINANCE FETCH ENGINE & QUANT EXPORTER</div>

            <form id="downloadForm">
                <div class="form-group">
                    <label for="tickers">Stock Tickers (comma separated)</label>
                    <input type="text" id="tickers" placeholder="e.g. NVDA, AAPL, TSLA, MSFT" value="NVDA, AAPL, MSFT, TSLA" required />
                </div>

                <div class="form-group">
                    <label for="datasetName">Dataset Name (Optional)</label>
                    <input type="text" id="datasetName" placeholder="e.g. Mega Cap Tech Basket 2026" />
                </div>

                <div class="form-group">
                    <label for="period">Historical Lookback Period</label>
                    <select id="period">
                        <option value="1y" selected>1 Year (252 Trading Days)</option>
                        <option value="6m">6 Months</option>
                        <option value="2y">2 Years</option>
                        <option value="5y">5 Years</option>
                    </select>
                </div>

                <button type="submit" class="btn-submit" id="submitBtn">⚡ DOWNLOAD & EXPORT DATASET</button>
            </form>

            <div id="statusBox" class="status-box"></div>
        </div>

        <div class="card">
            <h2 class="header-title" style="font-size: 16px;">📁 SAVED DATASETS IN DATA/</h2>
            <div class="header-subtitle">AUTOMATICALLY SYNCED WITH DATA/MANIFEST.JSON</div>
            <ul class="dataset-list" id="datasetList">
                {% for ds in manifest.datasets %}
                <li class="dataset-item">
                    <div>
                        <strong>{{ ds.name }}</strong>
                        <div style="color: var(--text-muted); font-size: 10px; margin-top:2px;">File: {{ ds.file }} · {{ ds.tickers|join(', ') }}</div>
                    </div>
                    <span class="badge">{{ ds.created_at }}</span>
                </li>
                {% endfor %}
            </ul>
        </div>
    </div>

    <script>
        document.getElementById('downloadForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const btn = document.getElementById('submitBtn');
            const status = document.getElementById('statusBox');
            btn.disabled = true;
            btn.innerText = '⏳ FETCHING YFINANCE DATA...';
            status.className = 'status-box info';
            status.style.display = 'block';
            status.innerText = 'Downloading historical prices and computing quant metrics...';

            const payload = {
                tickers: document.getElementById('tickers').value,
                dataset_name: document.getElementById('datasetName').value,
                period: document.getElementById('period').value
            };

            try {
                const res = await fetch('/api/download', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const data = await res.json();
                if (data.success) {
                    status.className = 'status-box success';
                    status.innerText = `✓ SUCCESS! Saved dataset to data/${data.file}\nUpdated data/manifest.json with ${data.tickers.length} tickers.`;
                    setTimeout(() => location.reload(), 1500);
                } else {
                    status.className = 'status-box error';
                    status.innerText = `❌ ERROR: ${data.error}`;
                }
            } catch (err) {
                status.className = 'status-box error';
                status.innerText = `❌ NETWORK ERROR: ${err.message}`;
            } finally {
                btn.disabled = false;
                btn.innerText = '⚡ DOWNLOAD & EXPORT DATASET';
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    manifest = get_manifest()
    return render_template_string(WEBUI_TEMPLATE, manifest=manifest)

@app.route('/api/download', methods=['POST'])
def api_download():
    try:
        req_data = request.json or {}
        raw_tickers = req_data.get('tickers', '')
        custom_name = req_data.get('dataset_name', '').strip()
        period = req_data.get('period', '1y')

        tickers = [t.strip().upper() for t in raw_tickers.split(',') if t.strip()]
        if not tickers:
            return jsonify({'success': False, 'error': 'No valid tickers provided.'})

        # Fetch Benchmark & Tickers
        benchmark = 'SPY'
        fetch_list = list(set(tickers + [benchmark]))

        print(f"Fetching yfinance data for {fetch_list} over {period}...")
        download_data = yf.download(fetch_list, period=period, progress=False)

        if download_data.empty:
            return jsonify({'success': False, 'error': 'yfinance returned empty data. Check ticker symbols.'})

        # Extract Close or Adj Close
        if 'Adj Close' in download_data:
            df = download_data['Adj Close']
        elif 'Close' in download_data:
            df = download_data['Close']
        else:
            df = download_data

        if isinstance(df, pd.Series):
            df = df.to_frame()

        df = df.dropna(how='all')

        # Map Ticker Data
        valid_tickers = [t for t in tickers if t in df.columns]
        if not valid_tickers:
            return jsonify({'success': False, 'error': f'None of requested tickers {tickers} found in yfinance results.'})

        # Sector Map
        sectors = {}
        for t in valid_tickers:
            try:
                info = yf.Ticker(t).info
                sectors[t] = info.get('sector', 'General Equity')
            except Exception:
                sectors[t] = 'General Equity'

        # Quant Calculations
        weights = np.ones(len(valid_tickers)) / len(valid_tickers)
        port_ret = (df[valid_tickers].pct_change() * weights).sum(axis=1)
        bench_ret = df[benchmark].pct_change() if benchmark in df.columns else port_ret * 0.5

        port_cum = (1 + port_ret).cumprod()
        bench_cum = (1 + bench_ret).cumprod()

        def calc_metrics(ret, cum, b_ret=None):
            ret_clean = ret.dropna()
            tot = cum.iloc[-1] - 1 if len(cum) > 0 else 0
            cagr = (cum.iloc[-1]) ** (252 / len(ret_clean)) - 1 if len(ret_clean) > 0 else 0
            vol = ret_clean.std() * np.sqrt(252) if len(ret_clean) > 0 else 0
            sharpe = (ret_clean.mean() * 252) / (ret_clean.std() * np.sqrt(252)) if ret_clean.std() > 0 else 0
            
            downside = ret_clean[ret_clean < 0]
            down_std = downside.std() * np.sqrt(252) if len(downside) > 0 else 1e-6
            sortino = (ret_clean.mean() * 252) / down_std if down_std > 0 else 0
            
            max_dd = ((cum / cum.expanding().max()) - 1).min() if len(cum) > 0 else 0
            var_95 = np.percentile(ret_clean, 5) if len(ret_clean) > 0 else 0
            below_var = ret_clean[ret_clean <= var_95]
            cvar_95 = below_var.mean() if len(below_var) > 0 else var_95
            
            beta = 1.0
            if b_ret is not None and b_ret.std() > 0:
                cov = np.cov(ret_clean, b_ret.dropna())
                if cov.shape == (2, 2) and cov[1, 1] > 0:
                    beta = float(cov[0, 1] / cov[1, 1])
                    
            return {
                'total_return': float(np.nan_to_num(tot)),
                'cagr': float(np.nan_to_num(cagr)),
                'volatility': float(np.nan_to_num(vol)),
                'sharpe': float(np.nan_to_num(sharpe)),
                'sortino': float(np.nan_to_num(sortino)),
                'max_drawdown': float(np.nan_to_num(max_dd)),
                'var_95': float(np.nan_to_num(var_95)),
                'cvar_95': float(np.nan_to_num(cvar_95)),
                'beta': float(np.nan_to_num(beta))
            }

        portfolio_metrics = calc_metrics(port_ret, port_cum, bench_ret)
        benchmark_metrics = calc_metrics(bench_ret, bench_cum, bench_ret)

        stock_drawdowns = {}
        stock_metrics = {}
        returns_dict = {}
        
        for t in valid_tickers:
            s_ret = df[t].pct_change().fillna(0)
            returns_dict[t] = [float(np.nan_to_num(v)) for v in s_ret.tolist()]
            s_cum = (1 + s_ret).cumprod()
            dd = ((s_cum / s_cum.expanding().max()) - 1).min()
            stock_drawdowns[t] = float(np.nan_to_num(dd))
            stock_metrics[t] = calc_metrics(s_ret, s_cum, bench_ret)

        if benchmark in df.columns:
            returns_dict[benchmark] = [float(np.nan_to_num(v)) for v in bench_ret.fillna(0).tolist()]

        corr_matrix = df[valid_tickers].pct_change().corr().fillna(0)

        dates_str = df.index.strftime('%Y-%m-%d').tolist()

        prices_dict = {}
        for t in valid_tickers + ([benchmark] if benchmark in df.columns else []):
            prices_dict[t] = [float(np.nan_to_num(v)) for v in df[t].tolist()]

        export_data = {
            'tickers': valid_tickers,
            'sectors': sectors,
            'dates': dates_str,
            'prices': prices_dict,
            'returns': returns_dict,
            'portfolio_cum': [float(np.nan_to_num(v)) for v in port_cum.tolist()],
            'benchmark_cum': [float(np.nan_to_num(v)) for v in bench_cum.tolist()],
            'portfolio_metrics': portfolio_metrics,
            'benchmark_metrics': benchmark_metrics,
            'stock_metrics': stock_metrics,
            'stock_drawdowns': stock_drawdowns,
            'correlation_matrix': corr_matrix.values.tolist(),
            'correlation_tickers': list(corr_matrix.columns)
        }

        # Filename generation
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        first_tickers = "_".join(valid_tickers[:3])
        filename = f"{first_tickers}_{stamp}.json"
        target_path = os.path.join(DATA_DIR, filename)

        with open(target_path, 'w') as f:
            json.dump(export_data, f, indent=2)

        # Update Manifest
        manifest = get_manifest()
        ds_name = custom_name if custom_name else f"{', '.join(valid_tickers[:4])} ({period.upper()})"
        new_ds = {
            "id": f"dataset_{stamp}",
            "name": ds_name,
            "file": f"data/{filename}",
            "tickers": valid_tickers,
            "created_at": datetime.now().strftime("%Y-%m-%d")
        }
        manifest['datasets'].insert(0, new_ds)
        save_manifest(manifest)

        return jsonify({
            'success': True,
            'file': filename,
            'tickers': valid_tickers,
            'dataset': new_ds
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("Starting Stock Downloader WebUI on http://localhost:5000 ...")
    app.run(host='0.0.0.0', port=5000, debug=True)

"""
Quant Watchlist Backtest - July 2026
Run this script to generate all backtest statistics and visualizations.
For GitHub Pages, set PRELOAD_DATA = True to export JSON for static hosting.
"""

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import json
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# CONFIGURATION
# ============================================================
TICKERS = ['MU', 'ON', 'VRT', 'DELL', 'MSFT', 'DOCN', 'MLI', 'GIC', 'BSX', 'NFLX']
BENCHMARK = 'SPY'
START_DATE = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
END_DATE = datetime.now().strftime('%Y-%m-%d')
PRELOAD_DATA = True  # Set to True to export JSON for GitHub Pages
OUTPUT_JSON = 'portfolio_data.json'

# ============================================================
# DATA FETCHING
# ============================================================
print(f"Fetching data from {START_DATE} to {END_DATE}...")
data = {}
for ticker in TICKERS + [BENCHMARK]:
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(start=START_DATE, end=END_DATE)
        if not hist.empty:
            data[ticker] = hist['Close']
            print(f"  ✓ {ticker}: {len(hist)} days")
        else:
            print(f"  ✗ {ticker}: No data")
    except Exception as e:
        print(f"  ✗ {ticker}: {e}")

# Create DataFrame with aligned dates
df = pd.DataFrame(data)
df = df.dropna()

if df.empty:
    print("Error: No data retrieved. Check tickers and internet connection.")
    exit()

# ============================================================
# PORTFOLIO CALCULATIONS
# ============================================================
# Equal-weight portfolio
weights = np.ones(len(TICKERS)) / len(TICKERS)
portfolio_returns = (df[TICKERS].pct_change() * weights).sum(axis=1)
benchmark_returns = df[BENCHMARK].pct_change()

# Cumulative returns
portfolio_cum = (1 + portfolio_returns).cumprod()
benchmark_cum = (1 + benchmark_returns).cumprod()

# Performance metrics
def calculate_metrics(returns, cum_returns, b_returns=None):
    ret_clean = returns.dropna()
    total_return = cum_returns.iloc[-1] - 1 if len(cum_returns) > 0 else 0
    cagr = (cum_returns.iloc[-1]) ** (252 / len(ret_clean)) - 1 if len(ret_clean) > 0 else 0
    volatility = ret_clean.std() * np.sqrt(252) if len(ret_clean) > 0 else 0
    sharpe = (ret_clean.mean() * 252) / (ret_clean.std() * np.sqrt(252)) if ret_clean.std() > 0 else 0
    
    downside = ret_clean[ret_clean < 0]
    down_std = downside.std() * np.sqrt(252) if len(downside) > 0 else 1e-6
    sortino = (ret_clean.mean() * 252) / down_std if down_std > 0 else 0
    
    max_drawdown = ((cum_returns / cum_returns.expanding().max()) - 1).min() if len(cum_returns) > 0 else 0
    var_95 = np.percentile(ret_clean, 5) if len(ret_clean) > 0 else 0
    below_var = ret_clean[ret_clean <= var_95]
    cvar_95 = below_var.mean() if len(below_var) > 0 else var_95
    
    beta = 1.0
    if b_returns is not None and b_returns.std() > 0:
        cov = np.cov(ret_clean, b_returns.dropna())
        if cov.shape == (2, 2) and cov[1, 1] > 0:
            beta = float(cov[0, 1] / cov[1, 1])
            
    return {
        'total_return': float(np.nan_to_num(total_return)),
        'cagr': float(np.nan_to_num(cagr)),
        'volatility': float(np.nan_to_num(volatility)),
        'sharpe': float(np.nan_to_num(sharpe)),
        'sortino': float(np.nan_to_num(sortino)),
        'max_drawdown': float(np.nan_to_num(max_drawdown)),
        'var_95': float(np.nan_to_num(var_95)),
        'cvar_95': float(np.nan_to_num(cvar_95)),
        'beta': float(np.nan_to_num(beta))
    }

portfolio_metrics = calculate_metrics(portfolio_returns, portfolio_cum, benchmark_returns)
benchmark_metrics = calculate_metrics(benchmark_returns, benchmark_cum, benchmark_returns)

# Individual stock metrics and drawdowns
stock_drawdowns = {}
stock_metrics = {}
returns_dict = {}

for ticker in TICKERS:
    s_ret = df[ticker].pct_change().fillna(0)
    returns_dict[ticker] = [float(np.nan_to_num(v)) for v in s_ret.tolist()]
    cum = (1 + s_ret).cumprod()
    dd = ((cum / cum.expanding().max()) - 1).min()
    stock_drawdowns[ticker] = float(np.nan_to_num(dd))
    stock_metrics[ticker] = calculate_metrics(s_ret, cum, benchmark_returns)

if BENCHMARK in df.columns:
    returns_dict[BENCHMARK] = [float(np.nan_to_num(v)) for v in benchmark_returns.fillna(0).tolist()]

# Correlation matrix
corr_matrix = df[TICKERS].pct_change().corr().fillna(0)

# Sector mapping
SECTORS = {
    'MU': 'Semiconductors',
    'ON': 'Semiconductors',
    'VRT': 'AI Infrastructure',
    'DELL': 'AI Infrastructure',
    'MSFT': 'Cloud Software',
    'DOCN': 'Cloud Software',
    'MLI': 'Industrials',
    'GIC': 'Industrials',
    'BSX': 'Medical Devices',
    'NFLX': 'Consumer Discretionary'
}

# ============================================================
# PRINT RESULTS
# ============================================================
print("\n" + "="*60)
print("PORTFOLIO PERFORMANCE SUMMARY")
print("="*60)
print(f"{'Metric':<25} {'Portfolio':>15} {'SPY':>15}")
print("-"*60)
print(f"{'Total Return':<25} {portfolio_metrics['total_return']:>14.2%} {benchmark_metrics['total_return']:>14.2%}")
print(f"{'CAGR (Annualized)':<25} {portfolio_metrics['cagr']:>14.2%} {benchmark_metrics['cagr']:>14.2%}")
print(f"{'Volatility':<25} {portfolio_metrics['volatility']:>14.2%} {benchmark_metrics['volatility']:>14.2%}")
print(f"{'Sharpe Ratio':<25} {portfolio_metrics['sharpe']:>14.2f} {benchmark_metrics['sharpe']:>14.2f}")
print(f"{'Max Drawdown':<25} {portfolio_metrics['max_drawdown']:>14.2%} {benchmark_metrics['max_drawdown']:>14.2%}")
print("="*60)

# ============================================================
# VISUALIZATIONS
# ============================================================
fig = plt.figure(figsize=(16, 14))

# 1. Cumulative Return Chart
ax1 = plt.subplot(3, 2, 1)
ax1.plot(portfolio_cum.index, portfolio_cum, label='Portfolio (Equal-Weight)', linewidth=2, color='#2E86C1')
ax1.plot(benchmark_cum.index, benchmark_cum, label='SPY Benchmark', linewidth=2, color='#E74C3C', linestyle='--')
ax1.axhline(y=1, color='gray', linestyle='-', alpha=0.3)
ax1.set_title('Cumulative Return: Portfolio vs SPY', fontsize=12, fontweight='bold')
ax1.set_ylabel('Cumulative Return')
ax1.legend(loc='upper left')
ax1.grid(True, alpha=0.3)
ax1.set_ylim(bottom=0.5)

# 2. Correlation Heatmap
ax2 = plt.subplot(3, 2, 2)
cax = ax2.imshow(corr_matrix.values, cmap='RdYlGn_r', vmin=-0.5, vmax=1.0)
fig.colorbar(cax, ax=ax2, shrink=0.8)
ax2.set_xticks(range(len(TICKERS)))
ax2.set_yticks(range(len(TICKERS)))
ax2.set_xticklabels(TICKERS, rotation=45, ha='right')
ax2.set_yticklabels(TICKERS)
for i in range(len(TICKERS)):
    for j in range(len(TICKERS)):
        val = corr_matrix.values[i, j]
        ax2.text(j, i, f"{val:.2f}", ha='center', va='center', color='black', fontsize=8)
ax2.set_title('Correlation Heatmap (Daily Returns)', fontsize=12, fontweight='bold')

# 3. Individual Drawdown Bar Chart
ax3 = plt.subplot(3, 2, 3)
tickers_sorted = sorted(stock_drawdowns.items(), key=lambda x: x[1])
colors = ['#E74C3C' if x[1] < -0.3 else '#F39C12' if x[1] < -0.2 else '#2ECC71' for x in tickers_sorted]
ax3.barh([x[0] for x in tickers_sorted], [x[1] for x in tickers_sorted], color=colors)
ax3.axvline(x=0, color='black', linewidth=0.5)
ax3.set_title('Worst Drawdown by Stock', fontsize=12, fontweight='bold')
ax3.set_xlabel('Maximum Drawdown (%)')
ax3.set_xlim(-0.55, 0.05)
ax3.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.0%}'))

# 4. Sector Pie Chart
ax4 = plt.subplot(3, 2, 4)
sector_counts = pd.Series(SECTORS).value_counts()
colors_sector = ['#3498DB', '#2ECC71', '#E74C3C', '#F39C12', '#9B59B6']
wedges, texts, autotexts = ax4.pie(sector_counts.values, labels=sector_counts.index,
                                    autopct='%1.0f%%', colors=colors_sector[:len(sector_counts)],
                                    startangle=90, explode=[0.02]*len(sector_counts))
ax4.set_title('Sector Weightings', fontsize=12, fontweight='bold')

# 5. Rolling Sharpe Ratio (3-month window)
ax5 = plt.subplot(3, 2, 5)
window = 63  # ~3 months
rolling_sharpe_port = portfolio_returns.rolling(window).apply(
    lambda x: (x.mean() * 252) / (x.std() * np.sqrt(252)) if x.std() > 0 else 0
)
rolling_sharpe_bench = benchmark_returns.rolling(window).apply(
    lambda x: (x.mean() * 252) / (x.std() * np.sqrt(252)) if x.std() > 0 else 0
)
ax5.plot(rolling_sharpe_port.index, rolling_sharpe_port, label='Portfolio', color='#2E86C1', linewidth=2)
ax5.plot(rolling_sharpe_bench.index, rolling_sharpe_bench, label='SPY', color='#E74C3C', linestyle='--', linewidth=2)
ax5.axhline(y=0, color='gray', linestyle='-', alpha=0.3)
ax5.set_title('Rolling Sharpe Ratio (63-day window)', fontsize=12, fontweight='bold')
ax5.set_ylabel('Sharpe Ratio')
ax5.legend(loc='upper left')
ax5.grid(True, alpha=0.3)

# 6. Monthly Returns Heatmap
ax6 = plt.subplot(3, 2, 6)
monthly_returns = df[TICKERS + [BENCHMARK]].resample('ME').apply(lambda x: (1 + x.pct_change()).prod() - 1)
monthly_returns_clean = monthly_returns.dropna()
if not monthly_returns_clean.empty:
    months = monthly_returns_clean.index.strftime('%b %Y')
    ticker_list = TICKERS + [BENCHMARK]
    heatmap_data = monthly_returns_clean[ticker_list].T.values
    im = ax6.imshow(heatmap_data, cmap='RdYlGn', center=0)
    fig.colorbar(im, ax=ax6, shrink=0.6)
    ax6.set_xticks(range(len(months)))
    ax6.set_xticklabels(months, rotation=45, ha='right')
    ax6.set_yticks(range(len(ticker_list)))
    ax6.set_yticklabels(ticker_list)
    ax6.set_title('Monthly Returns Heatmap', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('portfolio_analysis.png', dpi=150, bbox_inches='tight')
plt.show()

# ============================================================
# EXPORT JSON FOR GITHUB PAGES
# ============================================================
if PRELOAD_DATA:
    export_data = {
        'tickers': TICKERS,
        'sectors': SECTORS,
        'dates': df.index.strftime('%Y-%m-%d').tolist(),
        'prices': {t: [float(np.nan_to_num(v)) for v in df[t].tolist()] for t in TICKERS + [BENCHMARK]},
        'returns': returns_dict,
        'portfolio_cum': [float(np.nan_to_num(v)) for v in portfolio_cum.tolist()],
        'benchmark_cum': [float(np.nan_to_num(v)) for v in benchmark_cum.tolist()],
        'portfolio_metrics': portfolio_metrics,
        'benchmark_metrics': benchmark_metrics,
        'stock_metrics': stock_metrics,
        'stock_drawdowns': stock_drawdowns,
        'correlation_matrix': corr_matrix.values.tolist(),
        'correlation_tickers': list(corr_matrix.columns)
    }

    with open(OUTPUT_JSON, 'w') as f:
        json.dump(export_data, f, indent=2)

    print(f"\n✓ Data exported to {OUTPUT_JSON} for GitHub Pages static hosting.")

print("\n" + "="*60)
print("Analysis complete! Check portfolio_analysis.png for visualizations.")
print("="*60)

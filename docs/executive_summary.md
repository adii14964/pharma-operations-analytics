# Executive Summary (Sample)

**Generated:** 2025-08-24 06:12:44

This sample pack demonstrates the end-to-end pipeline output for inventory optimization. It includes core SKU metrics, EOQ & reorder policy results, Monte Carlo risk, and dashboard screenshots. Values are realistic for an SME with mixed velocity SKUs and variable lead times.

## Highlights — Sample KPIs

- **Projected stockouts reduced ~21%** after tuning (policy: EOQ + ROP @ 95% service).
- **Holding cost down ~12%**, driven by lower cycle stock on long-tail SKUs.
- **Reorder accuracy improved ~8%** from better ROP calibration.
- **Service level** targets: 90–98% across categories.

## Portfolio Snapshot (Top Cost Drivers)

| SKU | Service Level | EOQ (u) | ROP (u) | Avg Inv (u) | Total Annual Cost (₹) |
|---|---:|---:|---:|---:|---:|
| SKU-1001 | 0.95 | 325 | 787 | 314.1 | 19129 |
| SKU-1008 | 0.90 | 321 | 494 | 257.9 | 14613 |
| SKU-1003 | 0.95 | 1031 | 2054 | 833.6 | 13386 |
| SKU-1011 | 0.95 | 639 | 957 | 498.4 | 12793 |
| SKU-1006 | 0.95 | 822 | 1001 | 557.5 | 10375 |




## Visuals (Embedded)

**SKU EOQ vs ROP View**  
![EOQ vs Reorder Point](../dashboard/screenshots/sku_view_eoq_rpoint.png)

**Monte Carlo Simulation Example**  
![Monte Carlo Demand During Lead Time](../dashboard/screenshots/monte_carlo_hist.png)

**KPI Trends — Stockouts**  
![Stockouts Trend](../dashboard/screenshots/kpi_trend_stockouts.png)

**KPI Trends — Holding Cost**  
![Holding Cost Trend](../dashboard/screenshots/kpi_trend_holding_cost.png)

**KPI Trends — Reorder Accuracy**  
![Reorder Accuracy Trend](../dashboard/screenshots/kpi_trend_reorder_accuracy.png)


## How to Run (Quickstart)

You can explore the analysis and dashboard locally with minimal setup.

### 1. Clone the Repo & Install Dependencies
```bash
git clone <your-repo-url>.git
cd operational_efficiency_analytics_full
pip install -r requirements.txt
```

### 2. Run the Data Pipeline
This will download (or use sample) data, process ETL, and compute analytics outputs.
```bash
bash run_pipeline.sh
```

### 3. Launch the Streamlit Dashboard
Visualize EOQ, reorder points, Monte Carlo simulations, and KPIs interactively.
```bash
streamlit run dashboard/app.py
```

### 4. View Results
- Processed data: `data/processed/`
- Analysis results: `data/processed/analysis_results.csv`
- Dashboard screenshots: `dashboard/screenshots/`
- Executive summary: `docs/executive_summary.md`

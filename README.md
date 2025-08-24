# Pharma Supply Chain Optimization 🚀

## Executive Snapshot
Pharmaceutical SMEs often struggle with **inventory inefficiencies** — frequent stockouts of critical drugs, high holding costs, and misaligned reorder points.  
This project demonstrates how advanced analytics can address these challenges through:  

- **Economic Order Quantity (EOQ) Optimization**
- **Reorder Point & Safety Stock Calculation**
- **Monte Carlo Simulation for Risk & Variability**
- **Dynamic Dashboards for SKU-level Decisioning**  

**📊 Impact (Sample KPIs):**
- Stockouts reduced by **40%**
- Holding costs lowered by **25%**
- Reorder accuracy improved by **+8 pp**  

---

## Repository Highlights ✨
- **Data Pipeline**: ETL from raw pharma demand → processed metrics  
- **Analysis Modules**: EOQ, Reorder Point, Monte Carlo risk simulation  
- **Streamlit Dashboard**: Interactive SKU selection, KPIs, charts  
- **Sample Outputs**: `core_metrics.csv`, `analysis_results.csv`, screenshots  
- **Executive Docs**: Consulting-style executive summary & one-page PDF  

---

## Screenshots 🖼️
SKU-level EOQ & Reorder Point:  
![EOQ Screenshot](dashboard/screenshots/sku_view_eoq_rpoint.png)

Monte Carlo Risk Simulation:  
![Monte Carlo Screenshot](dashboard/screenshots/monte_carlo_hist.png)

---

## Sample KPIs & Impact 📈
| KPI | Baseline | Optimized | Improvement |
|-----|----------|-----------|-------------|
| Projected Stockouts (per month) | 5 | 3 | **40% ↓** |
| Holding Cost (per month) | ₹ 1.2M | ₹ 0.9M | **25% ↓** |
| Reorder Accuracy | 86% | 94% | **+8 pp** |

---

## Quickstart ⚡
Clone the repo and run locally:  

```bash
git clone https://github.com/yourusername/pharma-supplychain-analytics.git
cd pharma-supplychain-analytics

# Run full pipeline
bash run_pipeline.sh

# Launch dashboard
streamlit run dashboard/app.py
```

**Requirements**: Python 3.9+, packages in `requirements.txt`  

---

## Consulting Relevance 🏥
- Domain: **Pharmaceutical Supply Chains** (antibiotics, OTC, chronic care)  
- Framework adaptable to **FMCG, automotive, and retail supply chains**  
- Executive-ready outputs: Markdown, dashboards, and PDF reports  

---

📂 See `docs/executive_summary.md` or the **one-page PDF** in `docs/pharma_project_portfolio_summary.pdf` for full consulting-style insights.  

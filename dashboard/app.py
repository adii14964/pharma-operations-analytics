import streamlit as st
import pandas as pd
from src.analysis.eoQ import compute_eoq, reorder_point
from src.analysis.montecarlo import simulate_inventory
metrics = pd.read_csv('data/processed/core_metrics.csv')
st.title('Operational Efficiency Analytics')
sku = st.selectbox('Select SKU', metrics['sku'].unique())
selected = metrics[metrics['sku']==sku].iloc[0]
st.write('Average daily demand:', selected['avg_daily_demand'])
EOQ = compute_eoq(D=selected['avg_daily_demand']*365, S=50, H=2)
st.write('EOQ:', EOQ)
R = reorder_point(mu_LT=7,sigma_LT=2,daily_demand=selected['avg_daily_demand'])
st.write('Reorder Point:', R)
sim_results = simulate_inventory(daily_mu=selected['avg_daily_demand'], daily_sigma=2, lead_mu=7, lead_sigma=2, reorder_point=R, order_qty=EOQ, n_days=30, n_runs=50)
st.write(sim_results)
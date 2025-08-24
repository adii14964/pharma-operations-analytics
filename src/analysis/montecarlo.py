import numpy as np
import pandas as pd
def simulate_inventory(daily_mu, daily_sigma, lead_mu, lead_sigma, reorder_point, order_qty, n_days=365, n_runs=100):
    results = []
    for _ in range(n_runs):
        inv = order_qty*2
        stockouts = 0
        holding = 0
        for _ in range(n_days):
            demand = max(0,np.random.normal(daily_mu,daily_sigma))
            inv -= demand
            if inv<0:
                stockouts+=1
                inv=0
            holding+=inv
            if inv<=reorder_point:
                lt = max(1,int(np.random.normal(lead_mu,lead_sigma)))
                inv+=order_qty
        results.append({'stockouts':stockouts,'holding_cost':holding})
    return pd.DataFrame(results).agg(['mean','std'])
import pandas as pd
from src.analysis.montecarlo import simulate_inventory
def test_simulate():
    res = simulate_inventory(10,3,7,2,50,200,n_days=10,n_runs=5)
    assert isinstance(res,pd.DataFrame)
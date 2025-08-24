import pandas as pd
from pathlib import Path
RAW_DIR = Path('data/raw')
PROCESSED_DIR = Path('data/processed')
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
def process_sales_inventory(sales_file, inventory_file):
    sales = pd.read_csv(sales_file, parse_dates=['date'])
    inventory = pd.read_csv(inventory_file, parse_dates=['date'])
    daily_demand = sales.groupby(['sku','date']).agg({'quantity':'sum'}).reset_index()
    avg_daily = daily_demand.groupby('sku')['quantity'].mean().rename('avg_daily_demand')
    inv = inventory.groupby('sku')['on_hand_qty'].last()
    doh = (inv / avg_daily).rename('DOH')
    metrics = pd.concat([avg_daily, inv, doh], axis=1).reset_index()
    metrics.to_csv(PROCESSED_DIR/'core_metrics.csv', index=False)
    return metrics

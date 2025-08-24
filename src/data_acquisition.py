import os
from pathlib import Path
def fetch_kaggle_dataset(slug: str, dest_dir='data/raw'):
    """Download dataset via Kaggle API."""
    from kaggle.api.kaggle_api_extended import KaggleApi
    api = KaggleApi()
    api.authenticate()
    Path(dest_dir).mkdir(parents=True, exist_ok=True)
    api.dataset_download_files(slug, path=dest_dir, unzip=True)
if __name__ == '__main__':
    fetch_kaggle_dataset('datablist/sample-sales-data')
#!/usr/bin/env bash
python src/data_acquisition.py
python src/data_processing.py
streamlit run dashboard/app.py
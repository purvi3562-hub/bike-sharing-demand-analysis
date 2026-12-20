# Bike Sharing Demand Analysis & Forecasting

## Project Overview
This project analyses hourly bike-sharing data from 2011–2012 to identify patterns in rental demand and predict the number of bike rentals using machine learning.

A Streamlit dashboard was also developed to explore the data and estimate bike demand under different conditions.

**Live Dashboard:** https://bike-sharing-demand-analysis-n6zcddyj8oyb8glyndqpgs.streamlit.app/

## Dataset
- Source: [UCI Bike Sharing Dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)
- Period: 2011–2012
- Records: 17,379 hourly observations

## Tools & Technologies
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- Plotly

## Project Workflow
1. Data collection and preparation
2. Data cleaning and feature engineering
3. Exploratory Data Analysis (EDA)
4. Machine learning model development and evaluation
5. Interactive dashboard development

## Key Findings
- Bike demand is highest during the evening commute, around 5 PM.
- Working days show morning and evening demand peaks.
- Weekend demand is generally higher during the afternoon.
- Clear weather is associated with higher rental demand.
- Temperature and time of day are important demand-related features.

## Model Performance

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Baseline | 170.51 | 226.03 | -0.0782 |
| Linear Regression | 136.23 | 181.38 | 0.3056 |
| Random Forest | **47.44** | **72.67** | **0.8886** |

Random Forest performed best among the models tested.

## Repository Files
- `Bike_Sharing_Demand_Project.ipynb` – Project analysis and modelling
- `bikes_clean.csv` – Cleaned dataset
- `bike_demand_model_compressed.pkl` – Trained model
- `app.py` – Streamlit dashboard application
- `requirements.txt` – Required Python libraries

## How to Run Locally

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

## Limitations
- The dataset contains historical data from 2011–2012.
- Some hourly observations are missing.
- The model's performance may differ on newer data.
- Certain predictor inputs are fixed in the dashboard.

## Dataset Reference
Fanaee-T, H. (2013). *Bike Sharing Dataset*. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894

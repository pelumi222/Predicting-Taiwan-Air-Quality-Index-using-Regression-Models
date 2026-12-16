# Predicting Taiwan Air Quality Index using Regression Models

A group project that predicts the hourly Air Quality Index (AQI) in Taiwan from pollutant and wind readings. It compares three regression models: Linear Regression, Random Forest and XGBoost.

It estimates the AQI for the same hour as the readings, so it is not a forecast.

## Team 33

- Oyewo Oluwapelumi
- Ambika Karki
- Naresh Khadka
- Olawale Abube

## Files

- `air_quality_code.ipynb` has the whole project: cleaning, charts, train-test split, cross-validation, model training and feature importance
- `requirements.txt` lists the packages

## Data

The data comes from Kaggle (Lo, 2024). It is too large for GitHub, so download `air_quality.csv` from the link at the bottom.

Our run used the most recent part of the file: 627,394 rows from 28 October 2023 to 31 August 2024. The full file goes back to 2016, so running the notebook on all of it will give different results.

To use the same period as us, change the line that loads the data to:

```python
df = pd.read_csv('air_quality.csv', low_memory=False, nrows=627393)
```

## Running it

1. Open [Google Colab](https://colab.research.google.com) and upload `air_quality_code.ipynb`.
2. Upload `air_quality.csv` to the Colab files panel and wait for the upload to finish.
3. Choose Runtime > Run all.

If a package is missing, upload `requirements.txt` as well and run this in a cell:

```
!pip install -r requirements.txt
```

## Method

- **Cleaning:** changed dates and readings from text, removed 136 rows with no date or AQI, and dropped columns that were mostly empty or gave the answer away.
- **Features:** 14 in total. Eight hourly pollutant readings, five pollutant averages and wind speed.
- **Split:** by date. The first 80% of the hours are for training and the rest, from 1 July 2024, are for testing.
- **Missing readings:** filled with the median of the training data.

## Results

Average scores from 5-fold time-series cross-validation on the training data:

| Model | R² | MAE | RMSE |
|---|---|---|---|
| Linear Regression | 0.859 | 4.675 | 7.556 |
| Random Forest | 0.998 | 0.106 | 1.007 |
| XGBoost | 0.987 | 0.773 | 2.288 |

## Limitations

- The scores are very high partly because the pollutant averages are used as inputs, and the AQI is calculated from averages like these.
- The data covers only 10 months, and the test period is July and August, when the air is cleaner.
- Some AQI values of -1 were left in the data.
- The models were not tuned.

## Data source

Lo, T.-W. (2024) *Taiwan Air Quality Index Data 2016~2024*. Available at: https://www.kaggle.com/datasets/taweilo/taiwan-air-quality-data-20162024 (Accessed: 15 December 2026).

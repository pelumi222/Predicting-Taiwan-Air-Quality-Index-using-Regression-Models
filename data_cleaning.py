import pandas as pd

df = pd.read_csv("/Users/codex/Documents/Predicting-Taiwan-Air-Quality-Index-using-Regression-Models/data/air_quality.csv")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
raw_df = df.copy(deep = True)

print(df.head())
print(df.tail())

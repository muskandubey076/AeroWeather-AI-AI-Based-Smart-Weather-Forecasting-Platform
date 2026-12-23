import pandas as pd
import numpy as np
df= pd.read_csv('weather_data.csv ')
print(df.head())
print(df.info())
print(df.isnull().sum())
df=df.ffill()
print(df.isnull().sum())
temp_col='Avg Temperature'
df['Next_Day_Temp'] = df[temp_col].shift(-1)
df=df.dropna()
print(df[[temp_col,'Next_Day_Temp']].head())
df.to_csv('cleaned_weather_data.csv', index=False)

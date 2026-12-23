import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
df=pd.read_csv('cleaned_weather_data.csv')
features= ['Avg Temperature']
X = df[features]
y = df['Next_Day_Temp']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Training data size: {X_train.shape[0]}")
print(f"Test data size: {X_test.shape[0]}")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print(f"Mean Absolute Error (MAE): {mae:.2f} degree celsius")
print(f"R^2 Score (Accuracy): {r2 * 100:.2f}%")
joblib.dump(model, 'weather_model.pkl')

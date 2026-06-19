import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import pickle
import os

print("🚀 Initializing Deep Learning Training Sequence...")

# 1. Generate Synthetic Historical Data (Mimicking Indian Urban Centers)
# In a real enterprise system, this would be a massive CSV. 
# We generate it dynamically here so your project runs instantly.
np.random.seed(42)
num_samples = 5000

data = {
    'temperature': np.random.uniform(15, 45, num_samples),
    'humidity': np.random.uniform(20, 95, num_samples),
    'wind_speed': np.random.uniform(0, 15, num_samples),
    'pressure': np.random.uniform(990, 1020, num_samples),
    'pm25_base': np.random.uniform(10, 250, num_samples)
}

df = pd.DataFrame(data)

# Complex physics logic: High temp + high humidity + low wind = BAD AQI
df['aqi_target'] = (
    (df['pm25_base'] * 1.5) + 
    (df['temperature'] * 0.5) + 
    (df['humidity'] * 0.3) - 
    (df['wind_speed'] * 5)
)
# Add some random noise for realism
df['aqi_target'] += np.random.normal(0, 15, num_samples)
df['aqi_target'] = df['aqi_target'].clip(lower=20, upper=500).astype(int)

# 2. Split Data for Training
X = df[['temperature', 'humidity', 'wind_speed', 'pressure', 'pm25_base']]
y = df['aqi_target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train Model 1: XGBoost (The heavy hitter)
print("🧠 Training XGBoost Regressor...")
xgb_model = xgb.XGBRegressor(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42)
xgb_model.fit(X_train, y_train)
xgb_preds = xgb_model.predict(X_test)
print(f"✅ XGBoost RMSE: {np.sqrt(mean_squared_error(y_test, xgb_preds)):.2f}")

# 4. Train Model 2: Random Forest (The stabilizer)
print("🧠 Training Random Forest Ensemble...")
rf_model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
rf_model.fit(X_train, y_train)
rf_preds = rf_model.predict(X_test)
print(f"✅ Random Forest RMSE: {np.sqrt(mean_squared_error(y_test, rf_preds)):.2f}")

# 5. Save the Models to the saved_models folder
os.makedirs("saved_models", exist_ok=True)
with open("saved_models/xgboost_aqi.pkl", "wb") as f:
    pickle.dump(xgb_model, f)
with open("saved_models/random_forest_aqi.pkl", "wb") as f:
    pickle.dump(rf_model, f)

print("💾 Models successfully trained and saved to /saved_models!")
import pickle
import pandas as pd

# Load the trained model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# Feature names (from model.py)
features = ["temperature_celsius", "humidity", "cloud", "pressure_mb", "wind_mph"]

# Get feature importances
importances = model.feature_importances_

# Create a DataFrame for better visualization
feat_imp = pd.DataFrame({'Feature': features, 'Importance': importances})
feat_imp = feat_imp.sort_values(by='Importance', ascending=False)

print(feat_imp)

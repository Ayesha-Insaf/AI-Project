import pandas as pd
import pickle
import numpy as np

df = pd.read_csv('GlobalWeatherRepository.csv')
model = pickle.load(open('model.pkl', 'rb'))

results = []
cities = df.drop_duplicates('location_name')

for _, row in cities.iterrows():
    input_data = np.array([[row['temperature_celsius'], row['humidity'], row['cloud'], row['pressure_mb'], row['wind_mph']]])
    pred = model.predict(input_data)[0]
    results.append({'name': row['location_name'], 'pred': pred})

res_df = pd.DataFrame(results)

# Classification thresholds from app.py
# light: 0.05 to 0.1
# moderate: 0.1 to 0.2
# heavy: >= 0.2

light = res_df[(res_df['pred'] >= 0.05) & (res_df['pred'] < 0.1)].head(2)
moderate = res_df[(res_df['pred'] >= 0.1) & (res_df['pred'] < 0.2)].head(2)
heavy = res_df[res_df['pred'] >= 0.2].head(2)
none = res_df[res_df['pred'] < 0.05].head(2)

print("LIGHT:", light['name'].tolist())
print("MODERATE:", moderate['name'].tolist())
print("HEAVY:", heavy['name'].tolist())
print("NONE:", none['name'].tolist())

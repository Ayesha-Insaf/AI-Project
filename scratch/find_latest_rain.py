import pandas as pd
import pickle
import numpy as np

df = pd.read_csv('GlobalWeatherRepository.csv')
model = pickle.load(open('model.pkl', 'rb'))

results = []
# Group by location and get the LAST entry for each
latest_data = df.groupby('location_name').tail(1)

for _, row in latest_data.iterrows():
    input_data = np.array([[row['temperature_celsius'], row['humidity'], row['cloud'], row['pressure_mb'], row['wind_mph']]])
    pred = model.predict(input_data)[0]
    results.append({'name': row['location_name'], 'pred': pred})

res_df = pd.DataFrame(results)

heavy = res_df[res_df['pred'] >= 0.2].head(3)
moderate = res_df[(res_df['pred'] >= 0.1) & (res_df['pred'] < 0.2)].head(3)
light = res_df[(res_df['pred'] >= 0.05) & (res_df['pred'] < 0.1)].head(3)
none = res_df[res_df['pred'] < 0.05].head(3)

print("HEAVY:", heavy['name'].tolist())
print("MODERATE:", moderate['name'].tolist())
print("LIGHT:", light['name'].tolist())
print("NONE:", none['name'].tolist())

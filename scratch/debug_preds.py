import pandas as pd
import pickle
import numpy as np

df = pd.read_csv('GlobalWeatherRepository.csv')
model = pickle.load(open('model.pkl', 'rb'))

names = ['Port Royal', 'Hanoi', 'San Salvador', 'Conakry', 'Islamabad', 'Kabul']
results = []

for name in names:
    city_stats = df[df['location_name'] == name].iloc[-1]
    input_data = np.array([[city_stats['temperature_celsius'], city_stats['humidity'], city_stats['cloud'], city_stats['pressure_mb'], city_stats['wind_mph']]])
    pred = model.predict(input_data)[0]
    results.append({'name': name, 'pred': pred})

print(pd.DataFrame(results))

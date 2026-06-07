import pandas as pd
import pickle
import numpy as np

df = pd.read_csv('GlobalWeatherRepository.csv')
model = pickle.load(open('model.pkl', 'rb'))

cities = ['Port Royal', 'Hanoi', 'Vientiane', 'Islamabad', 'Kabul']
results = []

for name in cities:
    city_data = df[df['location_name'] == name]
    # Find the row with maximum rainfall for this city
    city_max_rain_row = city_data.loc[city_data['precip_mm'].idxmax()]
    
    input_data = np.array([[city_max_rain_row['temperature_celsius'], city_max_rain_row['humidity'], city_max_rain_row['cloud'], city_max_rain_row['pressure_mb'], city_max_rain_row['wind_mph']]])
    pred = model.predict(input_data)[0]
    results.append({'name': name, 'pred': pred})

print(pd.DataFrame(results))

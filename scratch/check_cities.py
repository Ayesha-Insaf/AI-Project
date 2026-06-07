import pandas as pd

df = pd.read_csv('GlobalWeatherRepository.csv')

cities = [
    'Islamabad', 'Paris', 'London', 'Dublin', 'Hanoi', 'Amsterdam',
    'Sofia', 'Kuala Lumpur', 'New Delhi', 'Brussels', 'Tokyo', 'Berlin',
    'New York', 'Sydney', 'Rome', 'Amman', 'Cairo', 'Dubai',
    'Istanbul', 'Conakry'
]

print("=== City name check ===")
for c in cities:
    found = c in df['location_name'].values
    print(f"  {c}: {'FOUND' if found else 'NOT FOUND'}")

print("\n=== Partial matches for missing cities ===")
for c in cities:
    if c not in df['location_name'].values:
        matches = df[df['location_name'].str.contains(c.split()[0], case=False, na=False)]['location_name'].unique()
        print(f"  '{c}' similar names in CSV: {list(matches[:5])}")

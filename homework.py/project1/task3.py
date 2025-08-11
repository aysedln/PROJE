# Import pandas
import pandas as pd

# Load the data
df = pd.read_csv('country.csv')

# Select countries with population MORE than 10 million
# 10 million = 10,000,000
countries_over_10m = df[df['Population'] > 10000000]

# Sort them by population (biggest first) to see them better
countries_over_10m = countries_over_10m.sort_values('Population', ascending=False)

# Show all countries with population over 10 million
print("COUNTRIES WITH POPULATION OVER 10 MILLION")
print("=" * 60)

count = 1
for i, row in countries_over_10m.iterrows():
    country_name = row['Country'].strip()
    population = row['Population']
    print(f"{count:3d}. {country_name:35} | {population:>15,}")
    count += 1

print(f"\n SUMMARY:")
print(f" Total countries with population > 10M: {len(countries_over_10m)}")
print(f" Total countries in dataset: {len(df)}")
print(f" Percentage: {len(countries_over_10m)/len(df)*100:.1f}%")

# Save the results
countries_over_10m.to_csv('countries_over_10_million.csv', index=False)
print(f" Results saved to 'countries_over_10_million.csv'")
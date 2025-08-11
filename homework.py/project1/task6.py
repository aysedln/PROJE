# Import pandas
import pandas as pd

# Load the data
df = pd.read_csv('country.csv')

# Sort countries by population (highest first)
countries_by_population = df.sort_values('Population', ascending=False)

# Choose the TOP 10 countries with most population
top_10_countries = countries_by_population.head(10)

# Show the top 10 countries
print(" TOP 10 COUNTRIES WITH MOST POPULATION")
print("=" * 60)

rank = 1
for i, row in top_10_countries.iterrows():
    country_name = row['Country'].strip()
    population = row['Population']
    region = row['Region'].strip()
    print(f"{rank:2d}. {country_name:25} | {population:>15,} | {region}")
    rank += 1

print(f"\n SUMMARY:")
print(f" Most populated country: {top_10_countries.iloc[0]['Country'].strip()}")
print(f" Its population: {top_10_countries.iloc[0]['Population']:,}")
print(f" Total population of top 10: {top_10_countries['Population'].sum():,}")

# Save the results
top_10_countries.to_csv('top_10_most_populated_countries.csv', index=False)
print(f" Results saved to 'top_10_most_populated_countries.csv'")
# Import pandas
import pandas as pd

# Load the data
df = pd.read_csv('country.csv')

# Sort countries from MOST to LEAST populated
# ascending=False means biggest first
countries_ranked = df.sort_values('Population', ascending=False)

# Show all countries ranked from most to least populated
print(" COUNTRIES RANKED BY POPULATION (Most to Least)")
print("=" * 65)

rank = 1
for i, row in countries_ranked.iterrows():
    country_name = row['Country'].strip()
    population = row['Population']
    print(f"{rank:3d}. {country_name:35} | {population:>15,}")
    rank += 1

# Save the ranked results
countries_ranked.to_csv('countries_ranked_most_to_least.csv', index=False)
print(f"\n Results saved to 'countries_ranked_most_to_least.csv'")
print(f" Total countries ranked: {len(countries_ranked)}")
# Import pandas
import pandas as pd

# Load the data
df = pd.read_csv('country.csv')

# Sort countries by GDP per capita from LOWEST to HIGHEST
# ascending=True means smallest first
countries_ranked = df.sort_values('GDP ($ per capita)', ascending=True)

# Show all countries ranked by GDP per capita (lowest to highest)
print(" COUNTRIES RANKED BY GDP PER CAPITA (Lowest to Highest)")
print("=" * 70)

rank = 1
for i, row in countries_ranked.iterrows():
    country_name = row['Country'].strip()
    gdp_per_capita = row['GDP ($ per capita)']
    print(f"{rank:3d}. {country_name:35} | ${gdp_per_capita:>10,}")
    rank += 1

# Save the ranked results
countries_ranked.to_csv('countries_ranked_by_gdp.csv', index=False)
print(f"\n Results saved to 'countries_ranked_by_gdp.csv'")
print(f" Total countries ranked: {len(countries_ranked)}")
# Import pandas
import pandas as pd

# Load the data
df = pd.read_csv('country.csv')

# Filter countries with GDP per capita OVER 10,000
# GDP ($ per capita) > 10000
rich_countries = df[df['GDP ($ per capita)'] > 10000]

# Sort them by GDP per capita (highest first) to see them better
rich_countries = rich_countries.sort_values('GDP ($ per capita)', ascending=False)

# Show all countries with GDP per capita over 10,000
print(" COUNTRIES WITH GDP PER CAPITA OVER $10,000")
print("=" * 70)

count = 1
for i, row in rich_countries.iterrows():
    country_name = row['Country'].strip()
    gdp_per_capita = row['GDP ($ per capita)']
    population = row['Population']
    region = row['Region'].strip()
    print(f"{count:2d}. {country_name:25} | ${gdp_per_capita:>6,} | Pop: {population:>10,} | {region}")
    count += 1

print(f"\n SUMMARY:")
print(f" Countries with GDP > $10,000: {len(rich_countries)}")
print(f" Total countries in dataset: {len(df)}")
print(f" Percentage of rich countries: {len(rich_countries)/len(df)*100:.1f}%")
print(f" Richest country: {rich_countries.iloc[0]['Country'].strip()}")
print(f" Its GDP per capita: ${rich_countries.iloc[0]['GDP ($ per capita)']:,}")

# Save the results
rich_countries.to_csv('countries_gdp_over_10000.csv', index=False)
print(f" Results saved to 'countries_gdp_over_10000.csv'")
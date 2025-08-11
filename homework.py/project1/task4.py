# Import pandas
import pandas as pd

# Load the data
df = pd.read_csv('country.csv')

# Rank countries by literacy (highest first)
# ascending=False means highest literacy first
countries_ranked = df.sort_values('Literacy (%)', ascending=False)

# Select the TOP 5 countries with highest literacy
top_5_literacy = countries_ranked.head(5)

# Show the top 5 countries
print(" TOP 5 COUNTRIES BY LITERACY RATE")
print("=" * 50)

rank = 1
for i, row in top_5_literacy.iterrows():
    country_name = row['Country'].strip()
    literacy_rate = row['Literacy (%)']
    population = row['Population']
    print(f"{rank}. {country_name:25} | {literacy_rate:>6}% | Pop: {population:>10,}")
    rank += 1

print(f"\n SUMMARY:")
print(f" Highest literacy rate: {countries_ranked['Literacy (%)'].max()}%")
print(f" Average literacy rate: {df['Literacy (%)'].mean():.1f}%")

# Save the top 5 results
top_5_literacy.to_csv('top_5_literacy_countries.csv', index=False)
print(f" Top 5 saved to 'top_5_literacy_countries.csv'")

# BONUS: Show all countries ranked by literacy (if you want to see the full list)
print(f"\n🎓 ALL COUNTRIES RANKED BY LITERACY (showing first 10):")
print("-" * 60)
for i in range(10):
    row = countries_ranked.iloc[i]
    country_name = row['Country'].strip()
    literacy_rate = row['Literacy (%)']
    print(f"{i+1:2d}. {country_name:30} | {literacy_rate:>6}%")
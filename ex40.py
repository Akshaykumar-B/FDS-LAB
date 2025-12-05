import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("soccer_players.csv")

print("First 5 rows of dataset:")
print(df.head())

top_scorers = df.sort_values(by="goals", ascending=False).head(5)
print("\nTop 5 players with highest goals:")
print(top_scorers[['name', 'goals']])

top_salary = df.sort_values(by="salary", ascending=False).head(5)
print("\nTop 5 players with highest salaries:")
print(top_salary[['name', 'salary']])

average_age = df['age'].mean()
print(f"\nAverage Age of Players: {average_age:.2f}")

older_players = df[df['age'] > average_age]
print("\nPlayers above average age:")
print(older_players['name'].tolist())

position_counts = df['position'].value_counts()

plt.bar(position_counts.index, position_counts.values)
plt.title("Distribution of Players by Position")
plt.xlabel("Position")
plt.ylabel("Number of Players")
plt.grid(True, axis='y')
plt.show()

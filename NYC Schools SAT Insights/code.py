import pandas as pd
import matplotlib.pyplot as plt

schools = pd.read_csv('schools.csv')


best_math_schools = schools[schools['average_math'] >= 640][['school_name', 'average_math']]
best_math_schools = best_math_schools.sort_values(by='average_math', ascending=False)
print("Best Math Schools:")
print(best_math_schools)


schools['total_SAT'] = schools['average_math'] + schools['average_reading'] + schools['average_writing']

top_10_schools = schools[['school_name', 'total_SAT']].sort_values(
    by='total_SAT', ascending=False
).head(10)
print("\nTop 10 Performing Schools:")
print(top_10_schools)

top_10_schools.plot(
    x='school_name',
    y='total_SAT',
    kind='bar',
    color='skyblue',
    rot=45,
    figsize=(10,6),
    title='Top 10 NYC Schools by Total SAT'
)
plt.ylabel('Total SAT Score')
plt.show()


borough_stats = schools.groupby('borough').agg(
    num_schools=('school_name', 'count'),
    average_SAT=('total_SAT', 'mean'),
    std_SAT=('total_SAT', 'std')
).reset_index()

largest_std_dev = borough_stats.sort_values(by='std_SAT', ascending=False).head(1)
largest_std_dev[['average_SAT', 'std_SAT']] = largest_std_dev[['average_SAT', 'std_SAT']].round(2)

print("\nBorough with Largest SAT Std Dev:")
print(largest_std_dev)

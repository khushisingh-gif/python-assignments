# Assignment 15: Find the median using a dataset
import pandas as pd

df = pd.DataFrame({
    "Name":  ["Asha", "Ravi", "Meena", "Kiran", "Sita"],
    "Marks": [78, 85, 92, 67, 85],
})

print(df)
print("\nMedian of Marks (pandas):", df["Marks"].median())

# Without library: sort and pick the middle value
marks = sorted(df["Marks"].tolist())
n = len(marks)
median = marks[n // 2] if n % 2 else (marks[n // 2 - 1] + marks[n // 2]) / 2
print("Median of Marks (manual):", median)

# Assignment 14: Find the mean using a dataset
import pandas as pd

df = pd.DataFrame({
    "Name":  ["Asha", "Ravi", "Meena", "Kiran", "Sita"],
    "Marks": [78, 85, 92, 67, 85],
})

print(df)
print("\nMean of Marks (pandas):", df["Marks"].mean())

# Without library: sum / count
marks = df["Marks"].tolist()
print("Mean of Marks (manual):", sum(marks) / len(marks))

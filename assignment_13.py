# Assignment 13: Creation and loading of different datasets
import pandas as pd

# 1. Create a dataset from a dictionary
data = {
    "Name":  ["Asha", "Ravi", "Meena", "Kiran", "Sita"],
    "Age":   [20, 21, 19, 22, 20],
    "Marks": [78, 85, 92, 67, 85],
}
df = pd.DataFrame(data)
print("Dataset created from a dictionary:")
print(df)

# 2. Save it as CSV and JSON
df.to_csv("students.csv", index=False)
df.to_json("students.json", orient="records")

# 3. Load the datasets back
print("\nLoaded from CSV:")
print(pd.read_csv("students.csv"))
print("\nLoaded from JSON:")
print(pd.read_json("students.json"))

# Assignment 16: Find the mode using a dataset
import pandas as pd
from statistics import mode

df = pd.DataFrame({
    "Name":  ["Asha", "Ravi", "Meena", "Kiran", "Sita"],
    "Marks": [78, 85, 92, 67, 85],
})

print(df)
print("\nMode of Marks (pandas):", df["Marks"].mode()[0])
print("Mode of Marks (statistics module):", mode(df["Marks"].tolist()))

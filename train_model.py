import pandas as pd

df = pd.read_csv("Student Placement Dataset/train.csv")

# Remove Student_ID
df.drop("Student_ID", axis=1, inplace=True)

# Convert target column
df["Placement_Status"] = df["Placement_Status"].map({
    "Placed": 1,
    "Not Placed": 0
})

print(df.head())
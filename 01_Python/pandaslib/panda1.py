#14/12/2026--swapnaja madam
import pandas as pd

# Create DataFrame
data = {
    "Name": ["Amit", "Rahul", "Priya"],
    "Age": [20, 21, 19],
    "Marks": [85, 90, 95]
}

df = pd.DataFrame(data)

# Display data
print(df)

# Save CSV file
df.to_csv("students.csv", index=False)

# Read CSV file
df = pd.read_csv("students.csv")

print("\nCSV DATA:")
print(df)

# Display first rows
print(df.head())

# Display last rows
print(df.tail())

# Filter data
print(df[df["Marks"] > 85])

# Sort data
print(df.sort_values("Marks"))

# Add column
df["Grade"] = ["B", "A", "A"]

# Delete column
df = df.drop("Age", axis=1)

# Save updated CSV
df.to_csv("updated_students.csv", index=False)


print("---statistical summary---")
#statistical summary
print(df.describe())


print("---unique value---")
#find unique value
print((df["Name"].unique()))


print("---filter the products based on Marks>70---")
high_mark=df[df["Marks"]>70]
print(high_mark)


print("----sort by marks----")
sorted_df=df.sort_values(
    by="Marks",
    ascending=False
)
print(sorted_df)

print("----sort on multiple columns----")
sor_df=df.sort_values(
    by=["Name","Marks"],
    ascending=[True,False]
)
print(sor_df)
import pandas as pd

# 40. Create DataFrame
data = {
    "Name": ["Arun", "Banu", "Charan", "Divya", "Esha", "Farhan"],
    "Python": [80, 65, 90, 55, 75, 88],
    "Java": [75, 70, 85, 60, 80, 90],
    "ML": [85, 60, 95, 65, 70, 92],
    "Attendance": [90, 80, 95, 70, 85, 92]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 41. Display first three records
print("\nFirst Three Records:")
print(df.head(3))

# 42. Number of rows and columns
print("\nShape:", df.shape)

# 43. Average marks in each subject
print("\nAverage Marks:")
print(df[["Python", "Java", "ML"]].mean())

# 44. Student with highest ML marks
print("\nHighest ML Marks:")
print(df.loc[df["ML"].idxmax()])

# 45. Students scoring more than 75 in Python
print("\nPython Marks Greater Than 75:")
print(df[df["Python"] > 75])

# 46. Add Total column
df["Total"] = df[["Python", "Java", "ML"]].sum(axis=1)

# 47. Add Average column
df["Average"] = df[["Python", "Java", "ML"]].mean(axis=1)

# 48. Sort by Average in descending order
df = df.sort_values(by="Average", ascending=False)

print("\nSorted DataFrame:")
print(df)

# 49. Export to CSV
df.to_csv("student_marks.csv", index=False)

print("\nDataFrame exported successfully.")
df.to_csv("Part-D-Pandas/student_results.csv", index=False)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set project paths
BASE_DIR = Path(__file__).resolve().parent

PLOT_DIR = BASE_DIR / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)

# Load the dataset
df = pd.read_csv(BASE_DIR / "data" / "StudentsPerformance.csv")

print(df)

#52. Find the total number of rows and columns
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

#53. Display column names and data types
print("Column Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

#54. Identify missing values in each column
print("Missing Values:")
print(df.isnull().sum())

#55. Identify and remove duplicate records
print("Number of Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape After Removing Duplicates:", df.shape)

#56. Calculate mean, median, mode and standard deviation
numeric_columns = df.select_dtypes(include=np.number)

print("Mean:")
print(numeric_columns.mean())

print("\nMedian:")
print(numeric_columns.median())

print("\nMode:")
print(numeric_columns.mode().iloc[0])

print("\nStandard Deviation:")
print(numeric_columns.std())

#57. Handle missing values using suitable methods
for col in df.columns:

    if pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(df[col].median())

    else:
        df[col] = df[col].fillna(df[col].mode()[0])

print("Missing Values After Handling:")
print(df.isnull().sum())


#58. Generate at least two histograms
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(df["math score"], bins=15, edgecolor="black")
plt.title("Distribution of Math Scores")
plt.xlabel("Math Score")
plt.ylabel("Frequency")

plt.subplot(1, 2, 2)
plt.hist(df["reading score"], bins=15, edgecolor="black")
plt.title("Distribution of Reading Scores")
plt.xlabel("Reading Score")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig(PLOT_DIR / "histograms.png")
plt.close()


#59. Generate at least two box plots
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
sns.boxplot(y=df["math score"])
plt.title("Box Plot of Math Scores")

plt.subplot(1, 2, 2)
sns.boxplot(y=df["reading score"])
plt.title("Box Plot of Reading Scores")

plt.tight_layout()
plt.savefig(PLOT_DIR / "boxplots.png")
plt.close()


#60. Generate a correlation heatmap
plt.figure(figsize=(8, 6))

correlation = df.select_dtypes(
    include=np.number
).corr()

sns.heatmap(correlation,
            annot=True,
            cmap="coolwarm",
            fmt=".2f")

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(PLOT_DIR / "correlation_heatmap.png")
plt.close()


#61. Generate at least two scatter plots
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.scatter(df["math score"], df["reading score"])
plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.title("Math vs Reading Scores")

plt.subplot(1, 2, 2)
plt.scatter(df["reading score"], df["writing score"])
plt.xlabel("Reading Score")
plt.ylabel("Writing Score")
plt.title("Reading vs Writing Scores")

plt.tight_layout()
plt.savefig(PLOT_DIR / "scatterplots.png")
plt.close()


#62. Identify outliers in numerical columns
numeric_columns = df.select_dtypes(include=np.number)

for col in numeric_columns.columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) |
                  (df[col] > upper)]

    print("\nColumn:", col)
    print("Number of Outliers:", len(outliers))
    print(outliers[col].tolist())


#63. Save the cleaned dataset as a new CSV file
df.to_csv(BASE_DIR / "cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")

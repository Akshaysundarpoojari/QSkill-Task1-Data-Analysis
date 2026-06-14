import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV file
df = pd.read_csv("students.csv")

print("Student Dataset")
print(df)

# Average Marks
avg_marks = df["Marks"].mean()
print("\nAverage Marks:", avg_marks)

# Highest Marks
highest = df["Marks"].max()
print("Highest Marks:", highest)

# Lowest Marks
lowest = df["Marks"].min()
print("Lowest Marks:", lowest)

# Bar Chart
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.savefig("bar_chart.png")
plt.show()

# Scatter Plot
plt.figure(figsize=(8,5))
plt.scatter(df["StudyHours"], df["Marks"])
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.savefig("scatter_plot.png")
plt.show()

# Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(
    df[["Age","Marks","StudyHours"]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png")
plt.show()
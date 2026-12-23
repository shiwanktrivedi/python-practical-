# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student_{i}" for i in range(1, 21)],
    "Python": [78,85,67,92,56,73,88,61,79,95,69,82,74,90,58,77,84,63,87,71],
    "Maths":  [72,80,70,89,60,75,91,65,78,94,68,83,76,88,62,79,86,66,90,73],
    "DBMS":   [81,78,72,95,59,77,85,64,82,91,70,84,79,93,61,80,88,68,86,75],
    "Java":   [75,82,69,90,57,74,89,62,80,96,71,85,77,92,60,78,87,65,88,72],
    "English":[84,79,75,91,63,80,87,68,83,93,74,86,81,90,65,82,89,70,85,76]
}
df = pd.DataFrame(data)
subjects = ["Python", "Maths", "DBMS", "Java", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = pd.cut(df["Percentage"],
    bins=[-1, 39, 49, 59, 69, 100],
    labels=["F", "D", "C", "B", "A"])

averages = df[subjects].mean()
print("Subject averages:")
print(averages.round(2))
print("\nGrade distribution:")
print(df["Grade"].value_counts().sort_index())

# 1. Bar chart of subject averages
plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values, label="Average marks")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

# 2. Pie chart of grade distribution
grade_counts = df["Grade"].value_counts().sort_index()
plt.figure(figsize=(7, 5))
explode = [0.08 if value == grade_counts.max() else 0 for value in grade_counts]
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# 3. Histogram of overall percentages
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nCharts saved: subject_averages.png, grade_distribution.png, percentage_histogram.png")

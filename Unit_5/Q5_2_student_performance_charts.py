# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 5
# Question Number: 5.2

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "student_marks.csv"

subjects = ["Python", "Maths", "English", "DBMS", "Computer Networks"]
names = [f"Student_{i:02d}" for i in range(1, 26)]
rows = []
for i, name in enumerate(names):
    marks = [
        55 + (i * 7) % 46,
        50 + (i * 9) % 51,
        60 + (i * 5) % 41,
        48 + (i * 11) % 53,
        52 + (i * 13) % 49
    ]
    rows.append([name] + marks)

df = pd.DataFrame(rows, columns=["Student"] + subjects)
df.to_csv(csv_path, index=False)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(value):
    if value >= 90:
        return "A"
    elif value >= 75:
        return "B"
    elif value >= 60:
        return "C"
    elif value >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("--- SUBJECT AVERAGES ---")
print(averages.round(2))
print("\n--- STUDENT RESULTS ---")
print(df.to_string(index=False))
print("\n--- GRADE DISTRIBUTION ---")
print(grade_counts)

# Chart 1: grouped-style subject average bar chart
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(averages.index, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks by Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "subject_average_bar.png", dpi=300)
plt.close(fig)

# Chart 2: grade distribution pie chart with the largest slice exploded
fig, ax = plt.subplots(figsize=(7, 6))
largest = int(grade_counts.values.argmax())
explode = [0.12 if i == largest else 0 for i in range(len(grade_counts))]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Student Grade Distribution")
ax.legend(grade_counts.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig(folder / "grade_distribution_pie.png", dpi=300)
plt.close(fig)

# Chart 3: overall percentage histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Overall Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close(fig)

print("\nSaved high-resolution charts:")
print("subject_average_bar.png")
print("grade_distribution_pie.png")
print("percentage_histogram.png")

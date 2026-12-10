# ✅ 📌 SECTION A — Load Data from SQLite

 #(نقرأ الجداول اللي جهزناها: students + courses)

 # =============================================================
# SECTION A — Load data for EDA
# =============================================================
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DB_PATH = "/content/campus_companion.db"

conn = sqlite3.connect(DB_PATH)

students = pd.read_sql_query("SELECT * FROM students", conn)
courses = pd.read_sql_query("SELECT * FROM courses", conn)

conn.close()

print("Students:", students.shape)
print("Courses:", courses.shape)
students.head()





"""
✅ 📌 SECTION B — Basic Overview

(ملخص أولي للداتا)
"""

# =============================================================
# SECTION B — Basic Info
# =============================================================

print("=== Students Info ===")
print(students.info())
print(students.describe())

print("\n=== Courses Info ===")
print(courses.info())
print(courses.describe())




"""
✅ 📌 SECTION C — Distribution of Exam Scores

"""

# =============================================================
# SECTION C — Distribution of Exam Scores
# =============================================================

plt.figure(figsize=(10,5))
sns.histplot(students['exam_anxiety_score'], kde=True)
plt.title("Distribution of Exam Anxiety Score")
plt.show()

plt.figure(figsize=(10,5))
sns.histplot(courses['importance'].map({"Low":1,"Medium":2,"High":3}), kde=True)
plt.title("Distribution of Course Importance")
plt.show()



import os

print("Folders/files in /content:")
print(os.listdir("/content"))



import os
print(os.listdir("/content/student_data"))



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# المسار الصحيح
csv_path = "/content/student_data/enhanced_student_habits_performance_dataset/enhanced_student_habits_performance_dataset.csv"

# قراءة الملف الأصلي
original_df = pd.read_csv(csv_path)

plt.figure(figsize=(8,5))
sns.boxplot(data=original_df, x='gender', y='exam_anxiety_score')
plt.title("Exam Anxiety Score by Gender")
plt.show()



"""
✅ 📌 SECTION E — Scatterplot: Study Hours vs Stress

(مهم جدا لأنه يوضّح علاقة السلوك بالأداء)

"""

# =============================================================
# SECTION E — Study Hours vs Stress Level
# =============================================================

plt.figure(figsize=(8,5))
sns.scatterplot(data=students, x='study_hours', y='stress_level')
plt.title("Study Hours vs Stress Level")
plt.show()



"""

✅  SECTION F — Heatmap للكورليشن


"""

# =============================================================
# SECTION F — Correlation Heatmap
# =============================================================
numeric_students = students.select_dtypes(include=['int64','float64'])

plt.figure(figsize=(12,7))
sns.heatmap(numeric_students.corr(), annot=False, cmap='viridis')
plt.title("Correlation Heatmap (Students)")
plt.show()





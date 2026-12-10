"""
Honest evaluation of the performance-level model.

Why this script exists
----------------------
In 03_ml_model_original.py the target label (Poor / Average / Good) is computed from
the SAME four columns that are then used as model inputs. The model therefore just
re-learns our own formula, and the ~99% accuracy it reports says nothing about
real-world prediction.

Here the label comes from the real `exam_score` column (terciles), and the
model only sees the four behavioural features.

Usage:  python scripts/04_honest_evaluation.py data/enhanced_student_habits_performance_dataset.csv
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay

path = sys.argv[1] if len(sys.argv) > 1 else "data/enhanced_student_habits_performance_dataset.csv"
df = pd.read_csv(path)

FEATURES = ["study_hours_per_day", "motivation_level", "stress_level", "exam_anxiety_score"]
d = df[FEATURES + ["exam_score"]].dropna()

# 1) Original (leaky) label, reproduced for comparison
score = (d.study_hours_per_day * 0.4 + d.motivation_level * 0.4
         - d.stress_level * 0.1 - d.exam_anxiety_score * 0.1)
leaky = pd.qcut(score, [0, .33, .66, 1], labels=["Poor", "Average", "Good"])

# 2) Honest label from the real exam score
honest = pd.qcut(d.exam_score, [0, .33, .66, 1], labels=["Poor", "Average", "Good"])

def run(label, name):
    Xtr, Xte, ytr, yte = train_test_split(d[FEATURES], label, test_size=0.2,
                                          random_state=42, stratify=label)
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42).fit(Xtr, ytr)
    pred = model.predict(Xte)
    print(f"\n=== {name} ===")
    print("Accuracy:", round(accuracy_score(yte, pred) * 100, 2), "%")
    print(classification_report(yte, pred))
    return model, yte, pred

run(leaky, "Original label (built from the input features -> leakage)")
model, yte, pred = run(honest, "Honest label (from real exam_score)")

ConfusionMatrixDisplay.from_predictions(yte, pred, cmap="Blues")
plt.title("Confusion matrix - label from real exam_score")
plt.tight_layout(); plt.savefig("results/confusion_matrix_honest.png", dpi=150); plt.close()

pd.Series(model.feature_importances_, index=FEATURES).sort_values().plot.barh()
plt.title("Feature importance (honest model)")
plt.tight_layout(); plt.savefig("results/feature_importance.png", dpi=150); plt.close()

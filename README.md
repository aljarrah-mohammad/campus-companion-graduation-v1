> 📌 **This is the original graduation version (team project, Yarmouk University).**
> It is kept unchanged for reference. The redeveloped version, with many new features, is here:
> https://github.com/aljarrah-mohammad/campus-companion

# 🎓 Campus Companion — AI-Powered Study Planner

A data-science graduation project (B.Sc. Computer Information Systems, Yarmouk University, team of 4) that analyses student habits and builds a **Streamlit** web app for managing courses and generating study roadmaps.

**Stack:** Python · Pandas · Scikit-learn · SQLite · Streamlit · Plotly · Matplotlib / Seaborn

---

## Problem

University students juggle many courses, assignments and exams, and most plan their study time manually without considering difficulty, priority or their own stress and motivation. Campus Companion explores how student habits and psychological factors relate to performance, and wraps the result in a simple planning tool.

## What is in this repository

| Part | Description |
|---|---|
| **Data analysis** | EDA on 80,000 student records (31 attributes): distributions, correlations, heatmaps |
| **Rule-based AI engine** | Min-max normalisation and weighted formulas that compute a *difficulty score* and a *performance score* per student |
| **ML model** | Random Forest classifier for performance level (Poor / Average / Good) |
| **Web app** | Streamlit app with registration / login, course manager, study roadmaps, analytics, notes, downloadable report |
| **Design docs** | Use-case diagram, ER design, flowchart (from the project report) |

## App screenshots

| Login | Course manager |
|---|---|
| ![Login](images/app_login.png) | ![Course manager](images/app_course_manager.png) |

| Study roadmaps | AI center |
|---|---|
| ![Roadmaps](images/app_roadmaps.png) | ![AI center](images/app_ai_center.png) |

## Use-case diagram

![Use cases](images/use_case_diagram.jpg)

## Data

**Student Habits and Academic Performance Dataset** (Kaggle): 80,000 records, 31 attributes. The dataset is **synthetic**, so findings describe this dataset and should not be read as conclusions about real students. See [`data/README.md`](data/README.md) for how to download it.

## Key findings from EDA

![Correlation heatmap](images/correlation_heatmap_4_factors.png)

- Motivation level and exam anxiety are strongly negatively correlated (**r ≈ −0.92**). With synthetic data this is probably an artefact of how the data was generated.
- Study hours and stress level show near-zero correlation with the other factors.

## Model evaluation — and an honest note

The original notebook (`scripts/03_ml_model_original.py`) builds the target label (*Poor / Average / Good*) from a weighted formula over **the same four features** the model then receives as input. The Random Forest simply re-learns that formula, which is why it scores ≈ **99.6 %**. That number does **not** show real predictive power.

`scripts/04_honest_evaluation.py` fixes this by labelling students from the real `exam_score` column (terciles) and keeping the same four features as input:

| Setup | Accuracy |
|---|---|
| Label built from the input features (leakage) | ≈ 99.6 % |
| Label from real `exam_score` (3 classes, chance ≈ 33 %) | **≈ 42.3 %** |

Study hours, motivation, stress and anxiety alone are therefore weak predictors of exam performance in this dataset.

| Confusion matrix | Feature importance |
|---|---|
| ![CM](results/confusion_matrix_honest.png) | ![FI](results/feature_importance.png) |

## Limitations

- Dataset is synthetic.
- The "AI Summary" and "System Tutor Chat" in the app are **rule-based placeholders**, not a language model.
- Passwords are stored as plain text in SQLite. This is acceptable for a demo only and would need hashing (e.g. bcrypt) before real use.
- The report also describes smart deadline reminders and career-based recommendations; they are **not** implemented in the final app.
- Scripts `01`–`03` were written in Google Colab and read a `campus_companion.db` file created there (paths such as `/content/...` need adjusting).

## Future work

Password hashing, a real ML-driven recommender, deadline reminders, career-goal matching, evaluation on real student data.

## How to run

```bash
git clone https://github.com/aljarrah-mohammad/campus-companion.git
cd campus-companion
pip install -r requirements.txt

# Web app
streamlit run app/app.py

# Honest model evaluation (after downloading the dataset into data/)
python scripts/04_honest_evaluation.py data/enhanced_student_habits_performance_dataset.csv
```

## Repository structure

```
app/        Streamlit application
scripts/    EDA, rule-based engine, ML scripts, honest evaluation
images/     Screenshots, diagrams, heatmaps
results/    Output of the honest evaluation
data/       Dataset instructions (CSV not included)
```

## Author

**Mohammad Radwan Aljarrah** — Data Analytics trainee · [LinkedIn](https://www.linkedin.com/in/mohammed-aljarrah-27a622243) · aljarrahmohamad7@gmail.com

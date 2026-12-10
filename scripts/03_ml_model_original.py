# =============================================================
# AI STEP A1 — Create performance_level (NO exam_score)
# =============================================================


students['performance_score'] = (
    students['study_hours'] * 0.4 +
    students['motivation_level'] * 0.4 -
    students['stress_level'] * 0.1 -
    students['exam_anxiety_score'] * 0.1
)


def performance_label(score):
    if score >= students['performance_score'].quantile(0.66):
        return "Good"
    elif score >= students['performance_score'].quantile(0.33):
        return "Average"
    else:
        return "Poor"

students['performance_level'] = students['performance_score'].apply(performance_label)

print(students['performance_level'].value_counts())



# =============================================================
# AI STEP A2 — Prepare dataset for ML
# =============================================================

ml_df = students[[
    'study_hours',
    'motivation_level',
    'stress_level',
    'exam_anxiety_score',
    'performance_level'
]].dropna()

print("ML dataset shape:", ml_df.shape)
display(ml_df.head())




# =============================================================
# AI STEP A3 — Encoding & Train/Test Split
# =============================================================

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


ml_data = ml_df.copy()


label_encoder = LabelEncoder()
ml_data['performance_level_encoded'] = label_encoder.fit_transform(
    ml_data['performance_level']
)


X = ml_data[[
    'study_hours',
    'motivation_level',
    'stress_level',
    'exam_anxiety_score'
]]

y = ml_data['performance_level_encoded']


X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training set size:", X_train.shape)
print("Testing set size:", X_test.shape)




# =============================================================
# AI STEP A4 — Train Model & Evaluation
# =============================================================

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    max_depth=10
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(" Model Accuracy:", round(accuracy * 100, 2), "%")
print("\n Classification Report:\n")
print(classification_report(
    y_test,
    y_pred,
    target_names=label_encoder.classes_
))



# =============================================================
# AI STEP A5 — Smart Recommendation Engine
# =============================================================

def generate_recommendations(student_row, predicted_level):
    recommendations = []

    if predicted_level == "Poor":
        recommendations.append(" Academic performance is low. Immediate improvement is recommended.")
        recommendations.append(" Increase daily study hours gradually.")
        recommendations.append(" Focus on one subject at a time.")
        recommendations.append(" Reduce exam anxiety using relaxation techniques.")
        recommendations.append(" Consider tutoring or academic support.")

    elif predicted_level == "Average":
        recommendations.append(" Academic performance is average.")
        recommendations.append(" Improve time management skills.")
        recommendations.append(" Increase study hours slightly before exams.")
        recommendations.append(" Practice active learning techniques.")
        recommendations.append(" Set short-term academic goals.")

    elif predicted_level == "Good":
        recommendations.append(" Academic performance is good.")
        recommendations.append(" Maintain current study habits.")
        recommendations.append(" Challenge yourself with advanced topics.")
        recommendations.append(" Keep stress levels balanced.")
        recommendations.append(" Prepare early for assessments.")

    return recommendations




#######################################
# test on one students 
############################

sample_index = 0
sample_student = X_test.iloc[sample_index]
predicted_label = label_encoder.inverse_transform([y_pred[sample_index]])[0]

print(" Predicted Performance Level:", predicted_label)
print("\n Recommendations:")
for r in generate_recommendations(sample_student, predicted_label):
    print("-", r)

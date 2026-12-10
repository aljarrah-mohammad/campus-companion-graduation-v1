#  Smart AI Engine


"""
🔥 AI Engine – Student Difficulty & Performance Score

هاي المرحلة بتعمل:
🔸 تحليل مستوى الطالب العام
🔸 حساب مؤشر الصعوبة
🔸 حساب مؤشر الأداء
🔸 تجهيز نتيجة تُستخدم في كل الأنظمة اللي بعدين

🎉 إذا جاهز، بكبسلك الآن الكود كامل للـ AI Engine مع شرح سطر بسطر

الكود رح يكون:

تحميل البيانات

Normalization

حساب Student Difficulty Score

حساب Student Performance Score

تصنيف الطالب (Low, Medium, High Difficulty)

تصنيف الأداء (Excellent, Good, Average, Poor)

"""



#✅ المرحلة 1: تجهيز البيئة وقراءة بيانات الطلاب من قاعدة البيانات

import sqlite3
import pandas as pd

# connect to database
conn = sqlite3.connect("/content/campus_companion.db")

students = pd.read_sql_query("SELECT * FROM students", conn)

conn.close()

students.head()



students.describe()



#  المرحلة 3: Min-Max Normalization

from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

features = ['study_hours', 'motivation_level', 'stress_level', 'exam_anxiety_score']

students_scaled = students.copy()
students_scaled[features] = scaler.fit_transform(students[features])

students_scaled.head()





# المرحلة 4: حساب Student Difficulty Score


students_scaled['difficulty_score'] = (
    students_scaled['exam_anxiety_score'] * 0.35 +
    students_scaled['stress_level'] * 0.30 +
    (1 - students_scaled['motivation_level']) * 0.20 +
    (1 - students_scaled['study_hours']) * 0.15
)



# المرحلة 5: حساب Student Performance Score

students_scaled['performance_score'] = (
    students_scaled['study_hours'] * 0.40 +
    students_scaled['motivation_level'] * 0.30 +
    (1 - students_scaled['stress_level']) * 0.15 +
    (1 - students_scaled['exam_anxiety_score']) * 0.15
)


#  المرحلة 6: تصنيف الطلاب حسب الذكاء الاصطناعي

def classify_difficulty(score):
    if score >= 0.66:
        return "High Difficulty"
    elif score >= 0.33:
        return "Medium Difficulty"
    else:
        return "Low Difficulty"

students_scaled['difficulty_level'] = students_scaled['difficulty_score'].apply(classify_difficulty)


  # performance level

def classify_performance(score):
    if score >= 0.75:
        return "Excellent"
    elif score >= 0.50:
        return "Good"
    elif score >= 0.25:
        return "Average"
    else:
        return "Poor"

students_scaled['performance_level'] = students_scaled['performance_score'].apply(classify_performance)


# المرحلة 7: عرض عينة من النتائج

students_scaled[['name','major','difficulty_level','performance_level']].head(20)





"""
والنتائج اللي ظهرت إلها معنى منطقي جدًا:

في طلاب High Difficulty → عندهم قلق عالي + تحفيز قليل + ساعات دراسة قليلة.

في طلاب Low Difficulty → تحفيز عالي + فشار قليل + ساعات دراسة منيحة.

في طلاب Good Performance → متوقع يحصلوا علامات قوية.

في طلاب Poor/ Average → الخطة الذكية رح تساعدهم أكثر.

🔥 هذا الجدول هو الأساس لكل الذكاء الاصطناعي اللي جاي.

🎯 شو معناها بالنسبة للـ AI؟

هسا النظام صار قادر يفهم الطالب:

وضعه النفسي

مستوى توتره

قدرته على الدراسة

الدافع الداخلي

هل يحتاج ضغط قليل؟ ولا يحتاج دعم؟

كم ساعة لازم نخصص له؟

كيف نولّد خطة مناسبة؟

كل هاد رح يدخل بالخطة الذكية اللي رح نبنيها.



"""





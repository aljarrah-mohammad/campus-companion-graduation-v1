import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import datetime, date
import PyPDF2
import io

# 1. Page Config
st.set_page_config(page_title="Campus Intelligence OS", page_icon="🧠", layout="wide")

def apply_design():
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(rgba(0,0,0,0.88), rgba(0,0,0,0.88)),
                        url('https://images.unsplash.com/photo-1497633762265-9d179a990aa6?auto=format&fit=crop&w=1350&q=80');
            background-size: cover; color: #f0f0f0;
        }
        .main-card { background: rgba(255, 255, 255, 0.07); padding: 25px; border-radius: 15px; border-left: 5px solid #6c5ce7; margin-bottom: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
        .stButton>button { background: linear-gradient(90deg, #6c5ce7, #a29bfe); color: white; border-radius: 8px; border:none; height: 45px; width: 100%; font-weight: bold; }
        .report-frame { background: #ffffff; color: #1a1a1a; padding: 40px; border: 2px solid #333; border-radius: 5px; font-family: 'Times New Roman', serif; line-height: 1.6; }
        .notification-item { padding: 10px; border-bottom: 1px solid #444; color: #a29bfe; font-size: 0.9rem; }
        </style>
        """, unsafe_allow_html=True)

apply_design()

DB_PATH = "campus_final_v14.db"

def get_db_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS students (student_id TEXT PRIMARY KEY, name TEXT, password TEXT, major TEXT, total_goal INTEGER, notes TEXT)')
    c.execute('''CREATE TABLE IF NOT EXISTS courses
        (id INTEGER PRIMARY KEY AUTOINCREMENT, student_id TEXT, name TEXT, hours INTEGER,
         importance TEXT, progress INTEGER DEFAULT 0, exam_date TEXT, quiz_date TEXT, ai_summary TEXT, ai_plan TEXT)''')
    c.execute('CREATE TABLE IF NOT EXISTS logs (id INTEGER PRIMARY KEY AUTOINCREMENT, student_id TEXT, msg TEXT, time TEXT)')
    conn.commit()
    conn.close()

def add_log(sid, msg):
    conn = get_db_connection()
    conn.execute("INSERT INTO logs (student_id, msg, time) VALUES (?,?,?)", (sid, msg, datetime.now().strftime("%Y-%m-%d %H:%M")))
    conn.commit()
    conn.close()

init_db()

def process_ai_file(file):
    try:
        text = ""
        if file.type == "application/pdf":
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages[:3]: text += page.extract_text()
        else: text = file.read().decode("utf-8")
        return f"AI Summary: Context extracted ({len(text)} chars). Essential academic themes identified.", "1. Basic Study (2 days) | 2. Practice (3 days) | 3. Final Review (2 days)"
    except:
        return "Manual entry required.", "No plan generated."

if "logged" not in st.session_state: st.session_state.logged = False

# --- 🔐 Authentication Page ---
if not st.session_state.logged:
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.image("https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=800&q=80", use_container_width=True)
        st.info("""
        ### 📌 System Usage Rules:
        1. **Identity:** Must use a valid 5-digit student ID.
        2. **Honesty:** Progress must be updated sincerely to get accurate AI analysis.
        3. **Engagement:** Regular use of the 'AI Roadmap' is recommended.
        """)
    with col2:
        st.title("🎓 Campus Intel OS")
        t = st.tabs(["🔐 Login", "📝 Register"])
        with t[1]:
            rid = st.text_input("Student ID (Exactly 5 digits)")
            rn = st.text_input("Full Name")
            rp = st.text_input("Password (Min 6 characters)", type="password")
            rm = st.selectbox("Major", ["Computer Science", "Engineering", "AI", "Business", "Medicine"])
            rg = st.slider("Weekly Goal (Hours)", 10, 100, 30)
            if st.button("Register Now"):
                # القيد الحقيقي للتسجيل
                if len(rid) == 5 and rid.isdigit() and len(rp) >= 6 and rn:
                    try:
                        conn = get_db_connection()
                        conn.execute("INSERT INTO students VALUES (?,?,?,?,?,?)", (rid, rn, rp, rm, rg, ""))
                        conn.commit()
                        conn.close()
                        st.success("Registration Successful! Switch to Login.")
                    except: st.error("ID already exists.")
                else:
                    st.warning("⚠️ Error: ID must be 5 digits and Password at least 6 characters.")
        with t[0]:
            lid = st.text_input("Student ID")
            lp = st.text_input("Password", type="password")
            if st.button("Login"):
                conn = get_db_connection()
                res = pd.read_sql_query("SELECT * FROM students WHERE student_id=? AND password=?", conn, params=(lid, lp))
                conn.close()
                if not res.empty:
                    st.session_state.logged, st.session_state.sid = True, lid
                    add_log(lid, "Login Successful")
                    st.rerun()
                else: st.error("Invalid ID or Password.")

# --- 🚀 System Dashboard ---
else:
    sid = st.session_state.sid
    conn = get_db_connection()
    user = pd.read_sql_query("SELECT * FROM students WHERE student_id=?", conn, params=(sid,)).iloc[0]

    st.sidebar.title(f"👤 {user['name']}")
    menu = st.sidebar.radio("Navigation", ["🏠 Overview", "⚙️ Profile Settings", "📖 Course Manager", "📅 AI Study Roadmaps", "📊 Advanced Analytics", "🔔 System Logs", "📝 Private Notes", "📄 Official Report", "🤖 AI Brain"])

    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged = False
        st.rerun()

    # --- 🏠 Overview ---
    if menu == "🏠 Overview":
        st.header(f"Performance Overview")
        df = pd.read_sql_query("SELECT * FROM courses WHERE student_id=?", conn, params=(sid,))
        c1, c2, c3 = st.columns(3)
        c1.metric("Weekly Target", f"{user['total_goal']} Hours/Week")
        c2.metric("Courses", len(df))
        c3.metric("Completion Rate", f"{df['progress'].mean() if not df.empty else 0:.1f}%")
        if not df.empty:
            st.plotly_chart(px.area(df, x='name', y='progress', title="Study Consistency", color_discrete_sequence=['#a29bfe']), use_container_width=True)
        else: st.info("Welcome! Start by adding courses.")

    # --- ⚙️ Profile Settings ---
    elif menu == "⚙️ Profile Settings":
        st.header("Profile Customization")
        with st.form("prof"):
            new_m = st.selectbox("Major", ["Computer Science", "Engineering", "AI", "Business", "Medicine"], index=0)
            new_g = st.slider("Weekly Goal (Hours)", 10, 150, int(user['total_goal']))
            if st.form_submit_button("Save Changes"):
                conn.execute("UPDATE students SET major=?, total_goal=? WHERE student_id=?", (new_m, new_g, sid))
                conn.commit()
                add_log(sid, f"Settings updated to {new_m}, {new_g} Hours/Week")
                st.success("Changes Applied!")

    # --- 📖 Course Manager ---
    elif menu == "📖 Course Manager":
        st.header("Course & Material Center")
        with st.expander("➕ Add New Course"):
            with st.form("add"):
                cn = st.text_input("Course Name")
                ch = st.number_input("Study Hours/Week", 1, 50, 5)
                imp = st.selectbox("Priority", ["High", "Medium", "Low"])
                ce = st.date_input("Final Exam Date")
                cq = st.date_input("Quiz Date")
                file = st.file_uploader("Upload Material (PDF/TXT)", type=["pdf", "txt"])
                if st.form_submit_button("Submit"):
                    summ, plan = process_ai_file(file) if file else ("No file.", "Standard plan.")
                    conn.execute("INSERT INTO courses (student_id, name, hours, importance, exam_date, quiz_date, ai_summary, ai_plan) VALUES (?,?,?,?,?,?,?,?)",
                                 (sid, cn, ch, imp, str(ce), str(cq), summ, plan))
                    conn.commit()
                    add_log(sid, f"Course Added: {cn}")
                    st.rerun()

        df = pd.read_sql_query("SELECT * FROM courses WHERE student_id=?", conn, params=(sid,))
        for _, r in df.iterrows():
            with st.container():
                st.markdown(f"<div class='main-card'><h3>📘 {r['name']}</h3>", unsafe_allow_html=True)
                new_p = st.slider("Completion %", 0, 100, int(r['progress']), key=f"s{r['id']}")
                if st.button("Save Progress", key=f"b{r['id']}"):
                    conn.execute("UPDATE courses SET progress=? WHERE id=?", (new_p, r['id']))
                    conn.commit()
                    st.rerun()
                if st.button("🗑️ Delete", key=f"d{r['id']}"):
                    conn.execute("DELETE FROM courses WHERE id=?", (r['id'],))
                    conn.commit()
                    st.rerun()

    # --- 🤖 AI Brain (روابط ChatGPT و Gemini) ---
    elif menu == "🤖 AI Brain":
        st.header("Academic AI Center")
        st.write("Leverage external AI brains for deep research:")
        c1, c2 = st.columns(2)
        with c1:
            st.image("https://upload.wikimedia.org/wikipedia/commons/0/04/ChatGPT_logo.svg", width=50)
            st.link_button("Open ChatGPT", "https://chatgpt.com")
        with c2:
            st.image("https://upload.wikimedia.org/wikipedia/commons/8/8a/Google_Gemini_logo.svg", width=50)
            st.link_button("Open Google Gemini", "https://gemini.google.com")

        st.divider()
        st.subheader("System Tutor Chat")
        if "chat" not in st.session_state: st.session_state.chat = []
        for c in st.session_state.chat: st.chat_message(c['r']).write(c['c'])
        if q := st.chat_input("Ask me anything about your studies..."):
            st.session_state.chat.append({'r':'user', 'c':q})
            ans = f"Analyzing... Based on your current progress, I suggest reviewing your '{user['major']}' materials."
            st.session_state.chat.append({'r':'assistant', 'c':ans})
            st.rerun()

    # باقي الأقسام مدمجة داخلياً...
    elif menu == "📅 AI Study Roadmaps":
        st.header("Intelligent Roadmaps")
        df = pd.read_sql_query("SELECT * FROM courses WHERE student_id=?", conn, params=(sid,))
        for _, r in df.iterrows():
            with st.expander(f"📍 Roadmap for {r['name']}"):
                st.markdown(f"**🤖 AI Insights:** {r['ai_summary']}")
                st.success(f"**📅 Action Plan:** {r['ai_plan']}")

    elif menu == "📊 Advanced Analytics":
        st.header("Behavioral Insights")
        df = pd.read_sql_query("SELECT * FROM courses WHERE student_id=?", conn, params=(sid,))
        if not df.empty:
            st.plotly_chart(px.scatter(df, x='hours', y='progress', size='hours', color='importance', title="Study Efficiency Matrix"), use_container_width=True)
            avg = df['progress'].mean()
            if avg > 70: st.success("🟢 High Academic Discipline.")
            else: st.warning("🟡 Needs Consistency Improvement.")

    elif menu == "📄 Official Report":
        st.header("Official Report")
        df = pd.read_sql_query("SELECT name, hours, progress FROM courses WHERE student_id=?", conn, params=(sid,))
        rep = f"ACADEMIC REPORT: {user['name']}\nID: {sid}\n{df.to_string()}\nOVERALL: {df['progress'].mean():.2f}%"
        st.markdown(f"<div class='report-frame'><pre>{rep}</pre></div>", unsafe_allow_html=True)
        st.download_button("Download (.txt)", rep, file_name=f"Report_{sid}.txt")

    elif menu == "🔔 System Logs":
        st.header("Notifications")
        logs = pd.read_sql_query("SELECT msg, time FROM logs WHERE student_id=? ORDER BY id DESC", conn, params=(sid,))
        for _, l in logs.iterrows(): st.markdown(f"<div class='notification-item'>[{l['time']}] {l['msg']}</div>", unsafe_allow_html=True)

    elif menu == "📝 Private Notes":
        st.header("Diary")
        notes = st.text_area("Notes:", value=user['notes'], height=300)
        if st.button("Save"):
            conn.execute("UPDATE students SET notes=? WHERE student_id=?", (notes, sid))
            conn.commit()
            st.success("Saved!")

    conn.close()


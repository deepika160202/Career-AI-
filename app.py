"""
app.py - AI Powered Career Guidance & Skill Recommendation System
Tech Stack: Python, Pandas, NumPy, Scikit-learn, Streamlit
Dark Theme | Email Login | Fixed Skill Roadmap Links
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report
import os
import sys
import re

# ── PAGE CONFIG ─────────────────────────────────────────────
st.set_page_config(
    page_title="CareerAI – Career Guidance System",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""
if "user_email" not in st.session_state:
    st.session_state["user_email"] = ""

# ─────────────────────────────────────────────────────────────
# AUTH FUNCTIONS
# ─────────────────────────────────────────────────────────────
def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def signup(email, password, display_name=""):
    try:
        df = pd.read_csv("users.csv")
    except:
        df = pd.DataFrame(columns=["username", "password", "email", "display_name"])

    # backward compat: add missing columns
    for col in ["email", "display_name"]:
        if col not in df.columns:
            df[col] = ""

    # check by email if available, else username
    if email and email in df.get('email', pd.Series(dtype=str)).values:
        return "Email already registered ❌"
    if not display_name and email:
        display_name = email.split("@")[0]

    new_user = pd.DataFrame([[display_name, password, email, display_name]],
                            columns=['username', 'password', 'email', 'display_name'])
    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv("users.csv", index=False)
    return "Account created successfully ✅"

def login(email_or_user, password):
    try:
        df = pd.read_csv("users.csv")
    except:
        return False, ""

    for col in ["email", "display_name"]:
        if col not in df.columns:
            df[col] = ""

    # Try email login first
    user = df[(df['email'] == email_or_user) & (df['password'] == password)]
    if user.empty:
        # Fallback: username login
        user = df[(df['username'] == email_or_user) & (df['password'] == password)]

    if not user.empty:
        row = user.iloc[0]
        display = row.get('display_name', '') or row.get('username', email_or_user)
        email = row.get('email', '')
        return True, display, email
    return False, "", ""

# 🔥 AUTO LOGIN (REMEMBER ME)
if not st.session_state["logged_in"]:
    if os.path.exists("remember.txt"):
        with open("remember.txt", "r") as f:
            lines = f.read().strip().split("\n")
            if lines and lines[0]:
                st.session_state["logged_in"] = True
                st.session_state["username"] = lines[0]
                st.session_state["user_email"] = lines[1] if len(lines) > 1 else ""

# ─────────────────────────────────────────────────────────────
# DARK THEME CSS
# ─────────────────────────────────────────────────────────────
DARK_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: #e2e8f0;
}
h1, h2, h3 { font-family: 'Syne', sans-serif; }

.stApp {
    background: #0a0e1a !important;
    background-image: radial-gradient(ellipse at 20% 50%, rgba(99,102,241,0.07) 0%, transparent 60%),
                      radial-gradient(ellipse at 80% 20%, rgba(139,92,246,0.07) 0%, transparent 60%) !important;
}
.main { background: transparent !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f1629 0%, #0a0e1a 100%) !important;
    border-right: 1px solid rgba(99,102,241,0.2) !important;
}
[data-testid="stSidebar"] * { color: #c7d2fe !important; }

/* ── Selectbox / Input ── */
.stSelectbox > div > div,
.stTextInput > div > div > input,
.stNumberInput > div > div > input {
    background: #1a2035 !important;
    border: 1px solid rgba(99,102,241,0.35) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
}
.stSelectbox label, .stSlider label,
.stTextInput label, .stNumberInput label {
    color: #a5b4fc !important;
    font-weight: 500;
}

/* ── Slider ── */
[data-testid="stSlider"] > div { color: #a5b4fc !important; }

/* ── Radio ── */
.stRadio label { color: #c7d2fe !important; }
.stRadio [data-testid="stMarkdownContainer"] p { color: #c7d2fe !important; }

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    padding: 0.6rem 2rem !important;
    width: 100% !important;
    transition: all 0.3s !important;
    box-shadow: 0 0 18px rgba(99,102,241,0.3) !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 0 28px rgba(139,92,246,0.5) !important;
}

/* Link buttons */
.stLinkButton > a {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.2rem !important;
    text-decoration: none !important;
    transition: all 0.3s !important;
}
.stLinkButton > a:hover { opacity: 0.85 !important; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: #0f1629 !important;
    border-radius: 12px !important;
    padding: 4px !important;
    border: 1px solid rgba(99,102,241,0.2) !important;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    color: #7c85c8 !important;
    border-radius: 8px !important;
}
.stTabs [aria-selected="true"] {
    color: #e2e8f0 !important;
    background: rgba(99,102,241,0.2) !important;
}

/* ── Multiselect ── */
.stMultiSelect > div > div {
    background: #1a2035 !important;
    border: 1px solid rgba(99,102,241,0.35) !important;
    border-radius: 10px !important;
}
.stMultiSelect span { color: #e2e8f0 !important; }

/* ── Expander ── */
.streamlit-expanderHeader {
    background: #1a2035 !important;
    border: 1px solid rgba(99,102,241,0.25) !important;
    border-radius: 10px !important;
    color: #c7d2fe !important;
}
.streamlit-expanderContent {
    background: #111827 !important;
    border: 1px solid rgba(99,102,241,0.15) !important;
}

/* ── Dataframe ── */
.stDataFrame { background: #0f1629 !important; }
iframe { border-radius: 12px !important; }

/* ── Alerts ── */
.stSuccess { background: rgba(16,185,129,0.1) !important; border-color: #10b981 !important; color: #6ee7b7 !important; }
.stError   { background: rgba(239,68,68,0.1)  !important; border-color: #ef4444 !important; color: #fca5a5 !important; }
.stInfo    { background: rgba(99,102,241,0.1)  !important; border-color: #6366f1 !important; color: #a5b4fc !important; }
.stWarning { background: rgba(245,158,11,0.1) !important; border-color: #f59e0b !important; color: #fcd34d !important; }

/* ── HR ── */
hr { border-color: rgba(99,102,241,0.2) !important; }

/* ── Checkbox ── */
.stCheckbox label { color: #c7d2fe !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0e1a; }
::-webkit-scrollbar-thumb { background: #4f46e5; border-radius: 3px; }

/* ── Custom components ── */
.top-banner {
    background: linear-gradient(135deg, #1a1040 0%, #0f1629 50%, #1a1040 100%);
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 20px;
    padding: 32px 40px;
    text-align: center;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.top-banner::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(ellipse at center, rgba(99,102,241,0.08) 0%, transparent 60%);
    pointer-events: none;
}
.top-banner h1 { color: #e2e8f0; font-size: 2.4rem; margin-bottom: 8px; }
.top-banner p  { color: #a5b4fc; font-size: 1.05rem; }

.metric-card {
    background: linear-gradient(135deg, #1a2035 0%, #0f1629 100%);
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 4px 24px rgba(99,102,241,0.1);
}
.metric-card h2 { color: #a5b4fc; font-size: 2rem; margin: 0; }
.metric-card p  { color: #7c85c8; margin: 4px 0 0; font-size: 0.9rem; }

.career-card {
    background: linear-gradient(135deg, #1a2035 0%, #0f1629 100%);
    border: 1px solid rgba(99,102,241,0.35);
    border-radius: 20px;
    padding: 28px;
    margin: 16px 0;
    box-shadow: 0 8px 32px rgba(99,102,241,0.15);
}

.skill-badge {
    display: inline-block;
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 0.8rem;
    margin: 3px;
    font-weight: 500;
}

.course-card {
    background: #1a2035;
    border: 1px solid rgba(99,102,241,0.2);
    border-left: 4px solid #6366f1;
    border-radius: 12px;
    padding: 16px;
    margin: 8px 0;
}

.section-header {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #c7d2fe;
    border-bottom: 2px solid rgba(99,102,241,0.5);
    padding-bottom: 8px;
    margin: 24px 0 16px;
}

.roadmap-step {
    display: flex;
    align-items: flex-start;
    margin: 10px 0;
    padding: 12px 16px;
    background: #1a2035;
    border-radius: 10px;
    border-left: 3px solid rgba(99,102,241,0.6);
}
</style>
"""

# ─────────────────────────────────────────────────────────────
# LOGIN PAGE
# ─────────────────────────────────────────────────────────────
LOGIN_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
    background: linear-gradient(135deg, #0d0815 0%, #1a1328 50%, #0d0815 100%) !important;
    color: #e8dff5 !important;
}
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0d0815 0%, #1a1328 50%, #0d0815 100%) !important;
    background-image: 
        radial-gradient(ellipse at 30% 40%, rgba(155,140,196,0.12) 0%, transparent 55%),
        radial-gradient(ellipse at 80% 70%, rgba(181,163,208,0.08) 0%, transparent 55%),
        radial-gradient(ellipse at 50% 50%, rgba(139,108,180,0.05) 0%, transparent 60%) !important;
}
[data-testid="stHeader"] { display: none !important; }
[data-testid="stSidebar"] { display: none !important; }

.stTextInput > div > div > input {
    background: rgba(30,25,45,0.8) !important;
    border: 1.5px solid rgba(155,140,196,0.6) !important;
    border-radius: 14px !important;
    color: #e8dff5 !important;
    padding: 14px 18px !important;
    font-size: 0.95rem !important;
    transition: all 0.3s !important;
}
.stTextInput > div > div > input:focus {
    border-color: #b5a3d0 !important;
    box-shadow: 0 0 0 4px rgba(181,163,208,0.3) !important;
    background: rgba(30,25,45,0.95) !important;
}
.stTextInput > div > div > input::placeholder {
    color: rgba(232,223,245,0.4) !important;
}
.stTextInput label { color: #c5b5e0 !important; font-weight: 600 !important; font-size: 0.92rem !important; }

.stRadio [data-testid="stMarkdownContainer"] p { color: #d4c5e0 !important; }
.stRadio label { color: #d4c5e0 !important; font-weight: 500 !important; }
.stCheckbox label { color: #c5b5e0 !important; font-size: 0.88rem !important; font-weight: 500 !important; }

.stButton > button {
    background: linear-gradient(135deg, #8b7ba3 0%, #9b8cc4 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 14px !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    padding: 0.8rem !important;
    width: 100% !important;
    box-shadow: 0 8px 24px rgba(155,140,196,0.4) !important;
    transition: all 0.3s !important;
    letter-spacing: 0.3px;
}
.stButton > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 36px rgba(181,163,208,0.6) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* Tab styling */
.stRadio > div { 
    display: flex; 
    gap: 32px; 
    margin-bottom: 20px;
}
.stRadio [role="radiogroup"] {
    display: flex !important;
    gap: 32px !important;
}

/* Google-style divider */
.or-divider {
    display: flex; align-items: center; gap: 12px;
    color: #4b5563; font-size: 0.82rem; margin: 20px 0 20px;
    font-weight: 500;
}
.or-divider::before, .or-divider::after {
    content: ''; flex: 1;
    height: 1px; background: rgba(99,102,241,0.25);
}

.login-card {
    background: rgba(20,15,35,0.9);
    border: 1.5px solid rgba(155,140,196,0.4);
    border-radius: 28px;
    padding: 44px 40px;
    box-shadow: 0 25px 80px rgba(0,0,0,0.8), 0 0 60px rgba(155,140,196,0.15);
    backdrop-filter: blur(10px);
}

hr { border-color: rgba(99,102,241,0.2) !important; }
.stSuccess { background: rgba(16,185,129,0.12) !important; color: #6ee7b7 !important; border-color: #10b981 !important; border-radius: 12px !important; }
.stError   { background: rgba(239,68,68,0.12) !important;  color: #fca5a5 !important; border-color: #ef4444 !important; border-radius: 12px !important; }
.stInfo    { background: rgba(99,102,241,0.12) !important; color: #a5b4fc !important; border-color: #6366f1 !important; border-radius: 12px !important; }
.stWarning { background: rgba(245,158,11,0.12) !important; color: #fcd34d !important; border-color: #f59e0b !important; border-radius: 12px !important; }
</style>
"""

if not st.session_state["logged_in"]:
    st.markdown(LOGIN_CSS, unsafe_allow_html=True)

    _, center_col, _ = st.columns([1, 1.5, 1])

    with center_col:
        # Logo + brand
        st.markdown("""
        <div style='text-align:center; margin: 60px 0 40px; animation: fadeIn 0.8s ease-in;'>
            <h1 style='font-family:Syne,sans-serif; color:#ffffff;
                       font-size:3.2rem; margin:0; letter-spacing:-1px; font-weight:800;'>CareerAI</h1>
            <p style='color:#b5a3d0; font-size:1.1rem; margin:12px 0 0; font-weight:500; letter-spacing:0.3px;'>
                AI-Powered Career Guidance
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div class='login-card'>", unsafe_allow_html=True)

        tab_choice = st.radio(
            "", ["Sign In", "Create Account"],
            horizontal=True, label_visibility="collapsed"
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # ── LOGIN FORM ───────────────────────────────────────
        if tab_choice == "Sign In":
            email_input = st.text_input("📧 Email address", placeholder="you@gmail.com", key="signin_email")
            pass_input  = st.text_input("🔒 Password", type="password", placeholder="••••••••", key="signin_pass")
            remember    = st.checkbox("Keep me signed in", key="signin_remember")

            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button("Sign In →", use_container_width=True):
                if not email_input or not pass_input:
                    st.error("Please fill in all fields.")
                elif not is_valid_email(email_input):
                    st.error("Please enter a valid email address.")
                else:
                    result = login(email_input, pass_input)
                    if result[0]:
                        _, display_name, email = result
                        st.session_state["logged_in"] = True
                        st.session_state["username"]   = display_name
                        st.session_state["user_email"] = email
                        if remember:
                            with open("remember.txt", "w") as f:
                                f.write(f"{display_name}\n{email}")
                        st.rerun()
                    else:
                        st.error("Incorrect email or password ❌")

        # ── SIGNUP FORM ──────────────────────────────────────
        else:
            new_name  = st.text_input("👤 Full Name", placeholder="Aryan Sharma", key="signup_name")
            new_email = st.text_input("📧 Email address", placeholder="you@gmail.com", key="signup_email")
            new_pass  = st.text_input("🔒 Create Password", type="password", placeholder="Min. 6 characters", key="signup_pass")

            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button("Create Account →", use_container_width=True):
                if not new_email or not new_pass or not new_name:
                    st.warning("Please fill in all fields.")
                elif not is_valid_email(new_email):
                    st.error("Please enter a valid email address.")
                elif len(new_pass) < 6:
                    st.warning("Password must be at least 6 characters.")
                else:
                    msg = signup(new_email, new_pass, new_name)
                    if "✅" in msg:
                        st.success(msg)
                        st.info("Account created! You can now sign in. 🚀")
                    else:
                        st.error(msg)

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("""
        <p style='text-align:center; color:#8b7ba8; font-size:0.75rem; margin-top:28px; line-height:1.5;'>
            By continuing you agree to CareerAI's<br><span style="color:#b5a3d0;">Terms of Service</span> & <span style="color:#b5a3d0;">Privacy Policy</span>
        </p>
        """, unsafe_allow_html=True)

    st.stop()


# ─────────────────────────────────────────────────────────────
# SKILL INFO DICTIONARY
# ─────────────────────────────────────────────────────────────
skill_info = {

# ---------------- WEB ----------------
"HTML5 & CSS3 Basics": {
    "desc": "Foundation of web pages using HTML for structure and CSS for styling.",
    "link": "https://www.geeksforgeeks.org/html-tutorial/",
    "yt": "https://www.youtube.com/watch?v=qz0aGYrrlhU"
},
"JavaScript Fundamentals": {
    "desc": "Adds interactivity to websites using variables, functions, and DOM.",
    "link": "https://www.geeksforgeeks.org/javascript/",
    "yt": "https://www.youtube.com/watch?v=W6NZfCO5SIk"
},
"Git & GitHub": {
    "desc": "Version control system to track code and collaborate.",
    "link": "https://www.geeksforgeeks.org/git-tutorial/",
    "yt": "https://www.youtube.com/watch?v=RGOj5yH7evk"
},
"React.js / Vue.js": {
    "desc": "JavaScript frameworks for building interactive UIs.",
    "link": "https://www.geeksforgeeks.org/reactjs/",
    "yt": "https://www.youtube.com/watch?v=bMknfKXIFA8"
},
"Node.js & Express": {
    "desc": "Backend runtime and framework for building APIs.",
    "link": "https://www.geeksforgeeks.org/nodejs/",
    "yt": "https://www.youtube.com/watch?v=Oe421EPjeBE"
},
"REST APIs": {
    "desc": "Designing and consuming REST-based web services.",
    "link": "https://www.geeksforgeeks.org/rest-api-introduction/",
    "yt": "https://www.youtube.com/watch?v=7YcW25PHnAA"
},
"Responsive Design": {
    "desc": "Making websites work across all screen sizes.",
    "link": "https://www.geeksforgeeks.org/responsive-web-design/",
    "yt": "https://www.youtube.com/watch?v=srvUrASNj0s"
},
"TypeScript": {
    "desc": "Typed superset of JavaScript for large-scale apps.",
    "link": "https://www.geeksforgeeks.org/typescript/",
    "yt": "https://www.youtube.com/watch?v=BwuLxPH8IDs"
},
"Next.js": {
    "desc": "React framework for server-side rendering and static sites.",
    "link": "https://www.geeksforgeeks.org/nextjs/",
    "yt": "https://www.youtube.com/watch?v=mTz0GXj8NN0"
},
"Docker & CI/CD": {
    "desc": "Containerization and automated deployment pipelines.",
    "link": "https://www.geeksforgeeks.org/docker/",
    "yt": "https://www.youtube.com/watch?v=fqMOX6JJhGo"
},
"Web Security": {
    "desc": "Protecting web applications from XSS, CSRF, injections.",
    "link": "https://www.geeksforgeeks.org/web-security/",
    "yt": "https://www.youtube.com/watch?v=WlmKwIe9z1Q"
},

# ---------------- DATA SCIENCE ----------------
"Python Basics": {
    "desc": "Foundational Python for data manipulation and scripting.",
    "link": "https://www.geeksforgeeks.org/python-tutorial/",
    "yt": "https://www.youtube.com/watch?v=_uQrJ0TkZlc"
},
"NumPy & Pandas": {
    "desc": "Libraries for numerical computing and data analysis.",
    "link": "https://www.geeksforgeeks.org/numpy-tutorial/",
    "yt": "https://www.youtube.com/watch?v=vmEHCJofslg"
},
"Statistics & Probability": {
    "desc": "Core mathematical concepts for data science.",
    "link": "https://www.geeksforgeeks.org/statistics/",
    "yt": "https://www.youtube.com/watch?v=sxQaBpKfDRk"
},
"Data Visualization (Matplotlib, Seaborn)": {
    "desc": "Creating graphs and charts to understand data patterns.",
    "link": "https://www.geeksforgeeks.org/data-visualization-with-python/",
    "yt": "https://www.youtube.com/watch?v=0P7QnIQDBJY"
},
"Machine Learning (Scikit-learn)": {
    "desc": "Using ML algorithms for prediction and classification.",
    "link": "https://www.geeksforgeeks.org/machine-learning/",
    "yt": "https://www.youtube.com/watch?v=7eh4d6sabA0"
},
"SQL & Databases": {
    "desc": "Managing and querying structured data using SQL.",
    "link": "https://www.geeksforgeeks.org/sql/",
    "yt": "https://www.youtube.com/watch?v=HXV3zeQKqGY"
},
"Deep Learning (TensorFlow/PyTorch)": {
    "desc": "Neural network frameworks for complex ML tasks.",
    "link": "https://www.geeksforgeeks.org/deep-learning-tutorial/",
    "yt": "https://www.youtube.com/watch?v=tPYj3fFJGjk"
},
"Big Data (Spark)": {
    "desc": "Processing massive datasets using Apache Spark.",
    "link": "https://www.geeksforgeeks.org/apache-spark/",
    "yt": "https://www.youtube.com/watch?v=GFC2gOL1p9k"
},
"Model Deployment": {
    "desc": "Deploying ML models to production via APIs.",
    "link": "https://www.geeksforgeeks.org/model-deployment/",
    "yt": "https://www.youtube.com/watch?v=IbuhB4MBQPY"
},

# ---------------- CYBER ----------------
"Networking Basics (TCP/IP)": {
    "desc": "How internet protocols and network layers work.",
    "link": "https://www.geeksforgeeks.org/computer-network-tutorials/",
    "yt": "https://www.youtube.com/watch?v=qiQR5rTSshw"
},
"Linux OS": {
    "desc": "Linux commands, filesystem, and administration.",
    "link": "https://www.geeksforgeeks.org/linux-tutorial/",
    "yt": "https://www.youtube.com/watch?v=wBp0Rb-ZJak"
},
"Cryptography Fundamentals": {
    "desc": "Encryption, hashing, and secure communications.",
    "link": "https://www.geeksforgeeks.org/cryptography/",
    "yt": "https://www.youtube.com/watch?v=AQDCe585Lnc"
},
"Ethical Hacking": {
    "desc": "Testing systems for vulnerabilities legally.",
    "link": "https://www.geeksforgeeks.org/ethical-hacking/",
    "yt": "https://www.youtube.com/watch?v=3Kq1MIfTWCE"
},
"Penetration Testing": {
    "desc": "Simulating cyber attacks to find system weaknesses.",
    "link": "https://www.geeksforgeeks.org/penetration-testing/",
    "yt": "https://www.youtube.com/watch?v=2TofunAI6fU"
},
"Firewalls & IDS/IPS": {
    "desc": "Security systems that monitor and control network traffic.",
    "link": "https://www.geeksforgeeks.org/firewalls-in-computer-network/",
    "yt": "https://www.youtube.com/watch?v=kDEX1HXybrU"
},
"Malware Analysis": {
    "desc": "Studying malicious software behavior.",
    "link": "https://www.geeksforgeeks.org/malware-and-its-types/",
    "yt": "https://www.youtube.com/watch?v=JtJ1n0zH5gQ"
},
"SOC Operations": {
    "desc": "Security operations center for monitoring threats.",
    "link": "https://www.geeksforgeeks.org/security-operations-center-soc/",
    "yt": "https://www.youtube.com/watch?v=0b8Rk9Zf0kQ"
},
"Cloud Security": {
    "desc": "Protecting cloud-based systems and data.",
    "link": "https://www.geeksforgeeks.org/cloud-security/",
    "yt": "https://www.youtube.com/watch?v=R7M8zIbgZow"
},

# ---------------- MOBILE ----------------
"Java / Kotlin Basics": {
    "desc": "Programming languages used in Android development.",
    "link": "https://www.geeksforgeeks.org/kotlin-programming-language/",
    "yt": "https://www.youtube.com/watch?v=eIrMbAQSU34"
},
"Android Studio Setup": {
    "desc": "Setting up the official Android IDE.",
    "link": "https://www.geeksforgeeks.org/android-studio/",
    "yt": "https://www.youtube.com/watch?v=0zx_eFyHRU0"
},
"UI Layouts": {
    "desc": "Designing app screens using layouts.",
    "link": "https://www.geeksforgeeks.org/android-ui-layouts/",
    "yt": "https://www.youtube.com/watch?v=fis26HvvDII"
},
"Flutter / React Native": {
    "desc": "Frameworks for cross-platform app development.",
    "link": "https://www.geeksforgeeks.org/flutter-tutorial/",
    "yt": "https://www.youtube.com/watch?v=VPvVD8t02U8"
},
"REST API Integration": {
    "desc": "Connecting app with backend services.",
    "link": "https://www.geeksforgeeks.org/rest-api-introduction/",
    "yt": "https://www.youtube.com/watch?v=7YcW25PHnAA"
},
"SQLite / Firebase": {
    "desc": "Databases for mobile apps.",
    "link": "https://www.geeksforgeeks.org/firebase-realtime-database/",
    "yt": "https://www.youtube.com/watch?v=9kRgVxULbag"
},
"App Performance Optimization": {
    "desc": "Improving app speed, memory usage and battery.",
    "link": "https://www.geeksforgeeks.org/android-app-performance/",
    "yt": "https://www.youtube.com/watch?v=8Sj-_VNnJI"
},
"Play Store Publishing": {
    "desc": "Steps to deploy an app on Google Play Store.",
    "link": "https://www.geeksforgeeks.org/how-to-publish-an-android-app-on-google-play-store/",
    "yt": "https://www.youtube.com/watch?v=5GHT4QtotE4"
},
"AR Features": {
    "desc": "Augmented reality features in mobile apps.",
    "link": "https://www.geeksforgeeks.org/augmented-reality/",
    "yt": "https://www.youtube.com/watch?v=hF7jAK_OM7U"
},

# ---------------- ML ----------------
"Python & Math Foundations": {
    "desc": "Python programming with math for ML.",
    "link": "https://www.geeksforgeeks.org/python-for-machine-learning/",
    "yt": "https://www.youtube.com/watch?v=_uQrJ0TkZlc"
},
"Linear Algebra": {
    "desc": "Vectors, matrices — the backbone of ML algorithms.",
    "link": "https://www.geeksforgeeks.org/linear-algebra-for-machine-learning/",
    "yt": "https://www.youtube.com/watch?v=fNk_zzaMoSs"
},
"Probability & Statistics": {
    "desc": "Distributions, Bayes theorem, hypothesis testing.",
    "link": "https://www.geeksforgeeks.org/probability-and-statistics/",
    "yt": "https://www.youtube.com/watch?v=sxQaBpKfDRk"
},
"Scikit-learn": {
    "desc": "Python ML library for classification, regression, clustering.",
    "link": "https://www.geeksforgeeks.org/learning-model-building-scikit-learn/",
    "yt": "https://www.youtube.com/watch?v=0Lt9w-BxKFQ"
},
"Feature Engineering": {
    "desc": "Selecting and transforming features for better model performance.",
    "link": "https://www.geeksforgeeks.org/feature-engineering/",
    "yt": "https://www.youtube.com/watch?v=8JcFZzWz8Yw"
},
"Model Evaluation Metrics": {
    "desc": "Accuracy, precision, recall used to evaluate models.",
    "link": "https://www.geeksforgeeks.org/metrics-for-machine-learning-model/",
    "yt": "https://www.youtube.com/watch?v=85dtiMz9tSo"
},
"Deep Learning": {
    "desc": "Neural networks for image, speech, NLP tasks.",
    "link": "https://www.geeksforgeeks.org/deep-learning-tutorial/",
    "yt": "https://www.youtube.com/watch?v=tPYj3fFJGjk"
},
"MLOps & Model Serving": {
    "desc": "Deploying, monitoring and scaling ML in production.",
    "link": "https://www.geeksforgeeks.org/mlops/",
    "yt": "https://www.youtube.com/watch?v=IbuhB4MBQPY"
},
"Transformers & LLMs": {
    "desc": "Advanced deep learning models for NLP tasks.",
    "link": "https://www.geeksforgeeks.org/transformer-neural-network/",
    "yt": "https://www.youtube.com/watch?v=TQQlZhbC5ps"
},

# ---------------- UI/UX ----------------
"Design Principles": {
    "desc": "Balance, contrast, alignment, hierarchy in design.",
    "link": "https://www.geeksforgeeks.org/principles-of-design/",
    "yt": "https://www.youtube.com/watch?v=ykn4awhb4XA"
},
"Color Theory": {
    "desc": "How colors interact and create emotion in UI.",
    "link": "https://www.geeksforgeeks.org/color-theory/",
    "yt": "https://www.youtube.com/watch?v=l1SC2XmkiQE"
},
"Typography Basics": {
    "desc": "Fonts, spacing, and readability in design.",
    "link": "https://www.geeksforgeeks.org/typography/",
    "yt": "https://www.youtube.com/watch?v=sByzHoiYR7M"
},
"Figma / Adobe XD": {
    "desc": "Industry-standard UI design and prototyping tools.",
    "link": "https://www.geeksforgeeks.org/figma-tutorial/",
    "yt": "https://www.youtube.com/watch?v=FTFaQWZBqQ8"
},
"User Research Methods": {
    "desc": "Interviews, surveys, usability testing.",
    "link": "https://www.geeksforgeeks.org/user-research-in-ux-design/",
    "yt": "https://www.youtube.com/watch?v=7_sFVYfatXY"
},
"Wireframing": {
    "desc": "Low-fidelity sketches of app layout.",
    "link": "https://www.geeksforgeeks.org/wireframing/",
    "yt": "https://www.youtube.com/watch?v=8-vTd7GRk-w"
},
"Prototyping & Testing": {
    "desc": "Building interactive mockups and A/B testing.",
    "link": "https://www.geeksforgeeks.org/prototyping-in-software-engineering/",
    "yt": "https://www.youtube.com/watch?v=lvT8s8SrnM8"
},
"Design Systems": {
    "desc": "Scalable component libraries for consistent UI.",
    "link": "https://www.geeksforgeeks.org/design-systems/",
    "yt": "https://www.youtube.com/watch?v=EK-pHkc5EL4"
},
"Accessibility (WCAG)": {
    "desc": "Making digital products usable for everyone.",
    "link": "https://www.geeksforgeeks.org/web-accessibility/",
    "yt": "https://www.youtube.com/watch?v=-ao_Kc_8rpE"
},

# ---------------- CLOUD ----------------
"Cloud Computing Concepts": {
    "desc": "IaaS, PaaS, SaaS and cloud deployment models.",
    "link": "https://www.geeksforgeeks.org/cloud-computing/",
    "yt": "https://www.youtube.com/watch?v=M988_fsOSWo"
},
"Linux Administration": {
    "desc": "Managing Linux servers and processes.",
    "link": "https://www.geeksforgeeks.org/linux-tutorial/",
    "yt": "https://www.youtube.com/watch?v=wBp0Rb-ZJak"
},
"Networking Basics": {
    "desc": "TCP/IP, DNS, HTTP and networking protocols.",
    "link": "https://www.geeksforgeeks.org/computer-network-tutorials/",
    "yt": "https://www.youtube.com/watch?v=qiQR5rTSshw"
},
"AWS / Azure / GCP": {
    "desc": "The three major cloud platforms and their services.",
    "link": "https://www.geeksforgeeks.org/amazon-web-services/",
    "yt": "https://www.youtube.com/watch?v=M988_fsOSWo"
},
"Docker & Kubernetes": {
    "desc": "Container runtime and orchestration platform.",
    "link": "https://www.geeksforgeeks.org/docker-tutorial/",
    "yt": "https://www.youtube.com/watch?v=fqMOX6JJhGo"
},
"Infrastructure as Code": {
    "desc": "Automating infrastructure with Terraform, Ansible.",
    "link": "https://www.geeksforgeeks.org/infrastructure-as-code/",
    "yt": "https://www.youtube.com/watch?v=POPP2WTJ8es"
},
"Cloud Architecture Design": {
    "desc": "Designing scalable, resilient cloud systems.",
    "link": "https://www.geeksforgeeks.org/cloud-architecture/",
    "yt": "https://www.youtube.com/watch?v=a9__D53WsUs"
},
"Cost Optimization": {
    "desc": "Reducing cloud spend without sacrificing performance.",
    "link": "https://www.geeksforgeeks.org/cloud-cost-optimization/",
    "yt": "https://www.youtube.com/watch?v=6JMvVjB3RgM"
},
"Multi-cloud Strategy": {
    "desc": "Using multiple cloud vendors for redundancy.",
    "link": "https://www.geeksforgeeks.org/multi-cloud/",
    "yt": "https://www.youtube.com/watch?v=J_GdK1lVzaQ"
},

# ---------------- BUSINESS ANALYST ----------------
"Business Communication": {
    "desc": "Professional communication in business contexts.",
    "link": "https://www.geeksforgeeks.org/business-communication/",
    "yt": "https://www.youtube.com/watch?v=HAnw168huqA"
},
"Excel & Data Analysis": {
    "desc": "Pivot tables, VLOOKUP, charts in Excel.",
    "link": "https://www.geeksforgeeks.org/ms-excel/",
    "yt": "https://www.youtube.com/watch?v=Vl0H-qTclOg"
},
"Problem Solving Methods": {
    "desc": "Root cause analysis, 5W1H, Pareto analysis.",
    "link": "https://www.geeksforgeeks.org/problem-solving/",
    "yt": "https://www.youtube.com/watch?v=0b4gFxq-PGE"
},
"Requirements Engineering": {
    "desc": "Gathering, analyzing, and documenting requirements.",
    "link": "https://www.geeksforgeeks.org/software-requirement/",
    "yt": "https://www.youtube.com/watch?v=u8_RQFMM7-A"
},
"UML Diagrams": {
    "desc": "Use cases, class diagrams, sequence diagrams.",
    "link": "https://www.geeksforgeeks.org/unified-modeling-language-uml-introduction/",
    "yt": "https://www.youtube.com/watch?v=6XrL5jXmTwM"
},
"SQL for Business": {
    "desc": "Business-focused querying and reporting in SQL.",
    "link": "https://www.geeksforgeeks.org/sql/",
    "yt": "https://www.youtube.com/watch?v=HXV3zeQKqGY"
},
"Agile & Scrum": {
    "desc": "Iterative software development methodology.",
    "link": "https://www.geeksforgeeks.org/agile-development-models/",
    "yt": "https://www.youtube.com/watch?v=9TycLR0TqFA"
},
"Stakeholder Management": {
    "desc": "Engaging and communicating with project stakeholders.",
    "link": "https://www.geeksforgeeks.org/stakeholder-management/",
    "yt": "https://www.youtube.com/watch?v=3Xb-3iMHyFk"
},
"BI Tools (Tableau/Power BI)": {
    "desc": "Dashboards and visual analytics for business.",
    "link": "https://www.geeksforgeeks.org/tableau-tutorial/",
    "yt": "https://www.youtube.com/watch?v=TPMlZxRRaBQ"
},

# ---------------- DATABASE ----------------
"DBMS Concepts": {
    "desc": "Database architecture, ACID properties, normalization.",
    "link": "https://www.geeksforgeeks.org/dbms/",
    "yt": "https://www.youtube.com/watch?v=kBdlM6hNDAE"
},
"SQL Basics": {
    "desc": "SELECT, JOIN, GROUP BY — SQL fundamentals.",
    "link": "https://www.geeksforgeeks.org/sql/",
    "yt": "https://www.youtube.com/watch?v=HXV3zeQKqGY"
},
"ER Diagrams": {
    "desc": "Entity-relationship modeling for databases.",
    "link": "https://www.geeksforgeeks.org/introduction-of-er-model/",
    "yt": "https://www.youtube.com/watch?v=xsg9BDiwiJE"
},
"MySQL / PostgreSQL": {
    "desc": "Popular relational database systems.",
    "link": "https://www.geeksforgeeks.org/mysql-tutorial/",
    "yt": "https://www.youtube.com/watch?v=7S_tz1z_5bA"
},
"Query Optimization": {
    "desc": "Improving database query performance.",
    "link": "https://www.geeksforgeeks.org/query-optimization-in-relational-algebra/",
    "yt": "https://www.youtube.com/watch?v=4Lz9lR7sCqE"
},
"Backup & Recovery": {
    "desc": "Ensuring data safety and disaster recovery.",
    "link": "https://www.geeksforgeeks.org/database-backup-and-recovery/",
    "yt": "https://www.youtube.com/watch?v=5l3o6x5cW3Q"
},
"NoSQL (MongoDB, Redis)": {
    "desc": "Non-relational databases for flexible data models.",
    "link": "https://www.geeksforgeeks.org/mongodb-tutorial/",
    "yt": "https://www.youtube.com/watch?v=-bt_y4Loofg"
},
"Database Security": {
    "desc": "Protecting databases from SQL injection, unauthorized access.",
    "link": "https://www.geeksforgeeks.org/database-security/",
    "yt": "https://www.youtube.com/watch?v=ciNHn38EyRc"
},
"Replication & Sharding": {
    "desc": "Horizontal scaling and high-availability patterns.",
    "link": "https://www.geeksforgeeks.org/database-sharding/",
    "yt": "https://www.youtube.com/watch?v=hdxdhCpgYo8"
},

# ---------------- DEVOPS ----------------
"Linux & Shell Scripting": {
    "desc": "Automating tasks with bash scripts.",
    "link": "https://www.geeksforgeeks.org/shell-scripting-in-linux/",
    "yt": "https://www.youtube.com/watch?v=GtovwKDemnI"
},
"Git & Version Control": {
    "desc": "Branching, merging, rebasing with Git.",
    "link": "https://www.geeksforgeeks.org/git-tutorial/",
    "yt": "https://www.youtube.com/watch?v=RGOj5yH7evk"
},
"Docker": {
    "desc": "Containerization tool for packaging applications.",
    "link": "https://www.geeksforgeeks.org/docker-tutorial/",
    "yt": "https://www.youtube.com/watch?v=fqMOX6JJhGo"
},
"Jenkins / GitHub Actions": {
    "desc": "Automation tools for CI/CD pipelines.",
    "link": "https://www.geeksforgeeks.org/jenkins-tutorial/",
    "yt": "https://www.youtube.com/watch?v=FX322RVNGj4"
},
"Kubernetes": {
    "desc": "Container orchestration and cluster management.",
    "link": "https://www.geeksforgeeks.org/kubernetes/",
    "yt": "https://www.youtube.com/watch?v=X48VuDVv0do"
},
"Site Reliability Engineering": {
    "desc": "Applying software engineering to IT operations.",
    "link": "https://www.geeksforgeeks.org/site-reliability-engineering/",
    "yt": "https://www.youtube.com/watch?v=uTEL8Ff1Zvk"
},
"Monitoring (Prometheus, Grafana)": {
    "desc": "Tools for tracking system performance.",
    "link": "https://www.geeksforgeeks.org/prometheus-monitoring/",
    "yt": "https://www.youtube.com/watch?v=h4Sl21AKiDg"
},
"Security DevOps": {
    "desc": "Integrating security into DevOps workflows (DevSecOps).",
    "link": "https://www.geeksforgeeks.org/devsecops/",
    "yt": "https://www.youtube.com/watch?v=nrhxNNH5lt0"
},
}


# ─────────────────────────────────────────────────────────────
# ADD PROJECT ROOT TO PATH & IMPORT MODULES
# ─────────────────────────────────────────────────────────────
sys.path.append(os.path.dirname(__file__))
from model_train import load_data, encode_data, train_models, save_artifacts, predict_career
from recommendations import get_roadmap, get_courses, get_salary

# ─────────────────────────────────────────────────────────────
# APPLY DARK THEME CSS
# ─────────────────────────────────────────────────────────────
st.markdown(DARK_CSS, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# LOAD / TRAIN MODELS
# ─────────────────────────────────────────────────────────────
@st.cache_resource
def initialize_models():
    df = load_data("career_dataset.csv")
    df_encoded, le_dict = encode_data(df)
    lr_model, rf_model, results = train_models(df_encoded, le_dict)
    save_artifacts(lr_model, rf_model, le_dict)
    return df, df_encoded, le_dict, lr_model, rf_model, results

df, df_encoded, le_dict, lr_model, rf_model, results = initialize_models()


# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding:20px 0 10px;'>
        <div style='font-size:3rem; filter:drop-shadow(0 0 12px rgba(99,102,241,0.6));'>🎯</div>
        <h2 style='font-family:Syne,sans-serif; color:#e2e8f0; margin:8px 0 4px;'>CareerAI</h2>
        <p style='color:#6366f1; font-size:0.82rem;'>AI-Powered Career Guidance</p>
    </div>
    <hr style='border-color:rgba(99,102,241,0.2);'>
    """, unsafe_allow_html=True)

    # ── User Card ────────────────────────────────────────────
    username_display = st.session_state.get("username", "User")
    user_email_display = st.session_state.get("user_email", "")
    initials = "".join([p[0].upper() for p in username_display.split()[:2]]) or username_display[:2].upper()

    st.markdown(f"""
    <div style='background:linear-gradient(135deg,#1a2035,#0f1629);
                border:1px solid rgba(99,102,241,0.3); border-radius:14px;
                padding:12px 14px; display:flex; align-items:center;
                gap:10px; margin-bottom:12px;'>
        <div style='width:38px; height:38px; border-radius:50%;
                    background:linear-gradient(135deg,#6366f1,#8b5cf6);
                    color:white; display:flex; align-items:center; justify-content:center;
                    font-weight:bold; font-size:0.85rem; flex-shrink:0;
                    box-shadow:0 0 12px rgba(99,102,241,0.4);'>
            {initials}
        </div>
        <div style='overflow:hidden;'>
            <p style='margin:0; font-size:0.88rem; font-weight:600; color:#e2e8f0;
                      white-space:nowrap; overflow:hidden; text-overflow:ellipsis;'>
                {username_display}
            </p>
            <p style='margin:0; font-size:0.72rem; color:#6366f1;
                      white-space:nowrap; overflow:hidden; text-overflow:ellipsis;'>
                {"● " + user_email_display if user_email_display else "● Online"}
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Navigation ───────────────────────────────────────────
    page = st.radio(
        "📌 Navigate",
        ["🔮 Career Predictor", "📚 Course Recommender",
         "🗺️ Skill Roadmap", "📊 Model Analytics", "📡 Live Dashboard"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    # ── Model Accuracy ───────────────────────────────────────
    try:
        st.markdown(f"""
        <div style='background:linear-gradient(135deg,#1a2035,#0f1629);
                    border:1px solid rgba(99,102,241,0.2); border-radius:12px;
                    padding:14px; margin-bottom:12px;'>
            <p style='color:#6366f1; font-size:0.78rem; margin:0;'>🤖 Logistic Regression</p>
            <h3 style='color:#a5b4fc; margin:2px 0 8px; font-family:Syne,sans-serif;'>
                {results.get('lr_accuracy','—')}%
            </h3>
            <p style='color:#6366f1; font-size:0.78rem; margin:0;'>🌲 Random Forest</p>
            <h3 style='color:#a5b4fc; margin:2px 0 0; font-family:Syne,sans-serif;'>
                {results.get('rf_accuracy','—')}%
            </h3>
        </div>
        """, unsafe_allow_html=True)
    except:
        pass

# ── Logout ───────────────────────────────────────────────────
if st.sidebar.button("🚪 Logout", use_container_width=True):
    if os.path.exists("remember.txt"):
        os.remove("remember.txt")
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

st.sidebar.markdown("""
<div style='color:#374151; font-size:0.72rem; text-align:center; margin-top:12px;'>
    AI Career Guidance System · MCA 2024–26
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# PAGE 1: CAREER PREDICTOR
# ══════════════════════════════════════════════════════════════
if page == "🔮 Career Predictor":
    st.markdown("""
    <div class='top-banner'>
        <h1>🔮 Career Predictor</h1>
        <p>Fill in your profile and let AI predict the best career path for you</p>
    </div>
    """, unsafe_allow_html=True)

    col_form, col_result = st.columns([1, 1.2])

    with col_form:
        st.markdown("<div class='section-header'>📝 Your Profile</div>", unsafe_allow_html=True)

        interest             = st.selectbox("💡 Primary Interest", sorted(df['interest'].unique()))
        strongest_subject    = st.selectbox("📖 Strongest Subject", sorted(df['strongest_subject'].unique()))
        coding_skill         = st.selectbox("💻 Coding Skill Level", ["Low", "Medium", "High"])
        communication_skill  = st.selectbox("🗣️ Communication Skill", ["Low", "Medium", "High"])
        math_skill           = st.selectbox("🔢 Mathematics Skill", ["Low", "Medium", "High"])
        experience_years     = st.slider("📅 Years of Experience", 0, 10, 0)
        preferred_work       = st.selectbox("🏢 Preferred Work Mode", ["Remote", "Office"])
        model_choice         = st.selectbox("🤖 Select ML Model", ["Random Forest", "Logistic Regression"])

        predict_btn = st.button("🎯 Predict My Career Path")

    with col_result:
        st.markdown("<div class='section-header'>🎯 Prediction Result</div>", unsafe_allow_html=True)

        if predict_btn:
            user_input = {
                "interest": interest,
                "strongest_subject": strongest_subject,
                "coding_skill": coding_skill,
                "communication_skill": communication_skill,
                "math_skill": math_skill,
                "experience_years": experience_years,
                "preferred_work": preferred_work,
            }
            try:
                career, top3 = predict_career(user_input, model_choice)
                salary = get_salary(career)

                st.markdown(f"""
                <div class='career-card'>
                    <p style='color:#6366f1; font-size:0.83rem; margin-bottom:4px; letter-spacing:1px;'>
                        🏆 BEST MATCH FOR YOU
                    </p>
                    <h2 style='color:#e2e8f0; font-family:Syne,sans-serif;
                               font-size:2rem; margin:0 0 16px;'>{career}</h2>
                    <div style='display:flex; flex-wrap:wrap; gap:8px; margin-bottom:16px;'>
                        <span style='background:rgba(16,185,129,0.15); color:#6ee7b7;
                                     padding:6px 14px; border-radius:20px; font-size:0.82rem;
                                     border:1px solid rgba(16,185,129,0.3);'>
                            🎓 Fresher: {salary.get('fresher','N/A')}
                        </span>
                        <span style='background:rgba(99,102,241,0.15); color:#a5b4fc;
                                     padding:6px 14px; border-radius:20px; font-size:0.82rem;
                                     border:1px solid rgba(99,102,241,0.3);'>
                            💼 Mid: {salary.get('mid','N/A')}
                        </span>
                        <span style='background:rgba(139,92,246,0.15); color:#c4b5fd;
                                     padding:6px 14px; border-radius:20px; font-size:0.82rem;
                                     border:1px solid rgba(139,92,246,0.3);'>
                            🚀 Senior: {salary.get('senior','N/A')}
                        </span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("<br>**📊 Top 3 Career Matches:**", unsafe_allow_html=True)
                for i, (c, prob) in enumerate(top3):
                    bar_color = "#6366f1" if i == 0 else "#8b5cf6" if i == 1 else "#a78bfa"
                    st.markdown(f"""
                    <div style='margin:8px 0;'>
                        <div style='display:flex; justify-content:space-between; margin-bottom:4px;'>
                            <span style='color:#c7d2fe; font-size:0.9rem;'>#{i+1} {c}</span>
                            <span style='color:#a5b4fc; font-size:0.9rem;'>{prob}%</span>
                        </div>
                        <div style='background:rgba(99,102,241,0.15); border-radius:4px; height:8px;'>
                            <div style='background:{bar_color}; width:{prob}%;
                                        height:8px; border-radius:4px;
                                        box-shadow:0 0 8px {bar_color}88;'></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                st.info(f"✅ Predicted using **{model_choice}** model")

            except Exception as e:
                st.error(f"Prediction error: {e}")
        else:
            st.markdown("""
            <div style='background:rgba(99,102,241,0.06); border:2px dashed rgba(99,102,241,0.3);
                        border-radius:16px; padding:40px; text-align:center; margin-top:20px;'>
                <div style='font-size:3rem; margin-bottom:16px;'>🎯</div>
                <p style='color:#6b7280; font-size:1rem;'>
                    Fill in your profile on the left and click<br>
                    <strong style='color:#6366f1;'>Predict My Career Path</strong>
                </p>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# PAGE 2: COURSE RECOMMENDER
# ══════════════════════════════════════════════════════════════
elif page == "📚 Course Recommender":
    st.markdown("""
    <div class='top-banner'>
        <h1>📚 Course Recommendations</h1>
        <p>Handpicked courses from top platforms for every career path</p>
    </div>
    """, unsafe_allow_html=True)

    career_options   = sorted(df['career_label'].unique())
    selected_career  = st.selectbox("🎯 Select Career Path", career_options)
    level_filter     = st.multiselect(
        "🎓 Filter by Level",
        ["Beginner", "Intermediate", "Advanced"],
        default=["Beginner", "Intermediate", "Advanced"]
    )

    courses  = get_courses(selected_career)
    filtered = [c for c in courses if c['level'] in level_filter]

    if filtered:
        st.markdown(
            f"<div class='section-header'>📖 Courses for {selected_career}</div>",
            unsafe_allow_html=True
        )

        for course in filtered:
            level_colors = {
                "Beginner":     ("rgba(16,185,129,0.15)", "#6ee7b7",  "rgba(16,185,129,0.35)"),
                "Intermediate": ("rgba(99,102,241,0.15)", "#a5b4fc",  "rgba(99,102,241,0.35)"),
                "Advanced":     ("rgba(139,92,246,0.15)", "#c4b5fd",  "rgba(139,92,246,0.35)"),
            }
            bg, text_clr, border_clr = level_colors.get(
                course['level'], ("rgba(99,102,241,0.1)", "#a5b4fc", "rgba(99,102,241,0.2)")
            )

            st.markdown(f"""
            <div style='background:#1a2035; border:1px solid rgba(99,102,241,0.2);
                        border-left:4px solid #6366f1; border-radius:14px;
                        padding:20px 22px; margin:10px 0;'>
                <h3 style='color:#e2e8f0; font-family:Syne,sans-serif; margin:0 0 6px;'>
                    📘 {course['title']}
                </h3>
                <p style='color:#7c85c8; font-size:0.88rem; margin:0 0 10px;'>
                    🏛️ {course['platform']} &nbsp;|&nbsp; ⏱️ {course['duration']}
                    &nbsp;|&nbsp; {course['rating']}
                </p>
                <span style='background:{bg}; color:{text_clr};
                             border:1px solid {border_clr};
                             padding:4px 12px; border-radius:20px; font-size:0.8rem;'>
                    {course['level']}
                </span>
            </div>
            """, unsafe_allow_html=True)

            st.link_button("🚀 Open Course →", course['link'])
            st.markdown("<hr style='border-color:rgba(99,102,241,0.1);'>", unsafe_allow_html=True)

    else:
        st.warning("No courses match the selected filters.")

    # Platform stats chart
    st.markdown("<div class='section-header'>📊 Platform Coverage</div>", unsafe_allow_html=True)
    all_courses = get_courses(selected_career)
    platforms   = [c['platform'].split('/')[0].split('(')[0].strip() for c in all_courses]

    if platforms:
        plat_series = pd.Series(platforms).value_counts()
        fig, ax = plt.subplots(figsize=(7, 3))
        fig.patch.set_facecolor('#0f1629')
        ax.set_facecolor('#0f1629')
        bar_colors = ['#6366f1', '#8b5cf6', '#a78bfa', '#c4b5fd']
        ax.barh(plat_series.index, plat_series.values,
                color=bar_colors[:len(plat_series)], edgecolor='none')
        ax.tick_params(colors='#a5b4fc', labelsize=9)
        ax.spines[:].set_visible(False)
        plt.tight_layout()
        st.pyplot(fig)


# ══════════════════════════════════════════════════════════════
# PAGE 3: SKILL ROADMAP  (FIXED LINKS)
# ══════════════════════════════════════════════════════════════
elif page == "🗺️ Skill Roadmap":
    st.markdown("""
    <div class='top-banner'>
        <h1>🗺️ Skill Development Roadmap</h1>
        <p>A structured learning path from beginner to advanced for your chosen career</p>
    </div>
    """, unsafe_allow_html=True)

    selected = st.selectbox("🎯 Choose Your Target Career", sorted(df['career_label'].unique()))
    roadmap  = get_roadmap(selected)

    if roadmap:
        levels = [
            ("🌱", "Beginner",     "beginner",     "rgba(16,185,129,0.08)",  "#10b981"),
            ("⚡", "Intermediate", "intermediate", "rgba(99,102,241,0.08)",  "#6366f1"),
            ("🚀", "Advanced",     "advanced",     "rgba(139,92,246,0.08)",  "#8b5cf6"),
        ]

        for icon, label, key, bg, accent in levels:
            st.markdown(f"""
            <div style='background:{bg}; border-radius:16px; padding:20px 20px 8px;
                        margin:14px 0; border:1px solid {accent}44;'>
                <h3 style='color:{accent}; font-family:Syne,sans-serif; margin:0 0 14px;'>
                    {icon} {label} Level
                </h3>
            </div>
            """, unsafe_allow_html=True)

            for skill in roadmap.get(key, []):
                with st.expander(f"✓ {skill}"):

                    # Fuzzy match skill_info key
                    info = None
                    skill_lower = skill.lower().strip()
                    for skill_key, skill_val in skill_info.items():
                        if skill_key.lower().strip() == skill_lower:
                            info = skill_val
                            break

                    # Fallback: partial match
                    if not info:
                        for skill_key, skill_val in skill_info.items():
                            if skill_lower in skill_key.lower() or skill_key.lower() in skill_lower:
                                info = skill_val
                                break

                    if info:
                        st.markdown(f"""
                        <div style='background:#111827; border-radius:10px; padding:14px 16px; margin-bottom:10px;'>
                            <p style='color:#c7d2fe; margin:0;'>📖 {info['desc']}</p>
                        </div>
                        """, unsafe_allow_html=True)

                        col_a, col_b = st.columns(2)
                        with col_a:
                            # ✅ FIX: Use link_button instead of st.markdown link
                            st.link_button("📚 Read on GeeksforGeeks", info['link'])
                        with col_b:
                            # ✅ FIX: Use link_button — no st.video() which requires embed support
                            st.link_button("▶️ Watch on YouTube", info['yt'])
                    else:
                        st.warning(f"⚠️ Resource info not found for: **{skill}**")

        # Tools section
        st.markdown(f"""
        <div style='background:rgba(245,158,11,0.08); border:1px solid rgba(245,158,11,0.3);
                    border-radius:16px; padding:20px; margin:14px 0;'>
            <h3 style='color:#f59e0b; font-family:Syne,sans-serif; margin:0 0 14px;'>
                🛠️ Essential Tools
            </h3>
            <div style='display:flex; flex-wrap:wrap; gap:8px;'>
        """, unsafe_allow_html=True)

        tools_html = ""
        for tool in roadmap.get("tools", []):
            tools_html += f"""<span style='background:rgba(245,158,11,0.12); color:#fcd34d;
                                          padding:6px 16px; border-radius:20px; font-size:0.85rem;
                                          border:1px solid rgba(245,158,11,0.3);'>🔧 {tool}</span>"""

        st.markdown(tools_html + "</div></div>", unsafe_allow_html=True)

        # Timeline chart
        st.markdown("<div class='section-header'>⏱️ Estimated Learning Timeline</div>",
                    unsafe_allow_html=True)

        timeline_data = pd.DataFrame({
            'Phase':  ['Beginner', 'Intermediate', 'Advanced', 'Job Ready'],
            'Months': [2, 5, 10, 12],
        })

        fig, ax = plt.subplots(figsize=(9, 2.5))
        fig.patch.set_facecolor('#0a0e1a')
        ax.set_facecolor('#0a0e1a')
        colors_t = ['#10b981', '#6366f1', '#8b5cf6', '#f59e0b']
        ax.barh(timeline_data['Phase'], timeline_data['Months'],
                color=colors_t, height=0.5, edgecolor='none')
        ax.set_xlabel('Cumulative Months', color='#a5b4fc')
        ax.tick_params(colors='#a5b4fc')
        ax.spines[:].set_visible(False)
        for i, (phase, months) in enumerate(zip(timeline_data['Phase'], timeline_data['Months'])):
            ax.text(months + 0.1, i, f'{months} months',
                    va='center', color=colors_t[i], fontsize=9)
        plt.tight_layout()
        st.pyplot(fig)


# ══════════════════════════════════════════════════════════════
# PAGE 4: MODEL ANALYTICS
# ══════════════════════════════════════════════════════════════
elif page == "📊 Model Analytics":
    st.markdown("""
    <div class='top-banner'>
        <h1>📊 Model Performance Analytics</h1>
        <p>Detailed accuracy metrics, confusion matrix & classification report</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🎯 Accuracy Comparison", "🔲 Confusion Matrix", "📋 Classification Report"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <p style='color:#6366f1; font-size:0.9rem;'>🤖 Logistic Regression</p>
                <h2 style='font-size:3rem; color:#6ee7b7;'>{results['lr_accuracy']}%</h2>
                <p>Test Accuracy</p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class='metric-card'>
                <p style='color:#6366f1; font-size:0.9rem;'>🌲 Random Forest</p>
                <h2 style='font-size:3rem; color:#6ee7b7;'>{results['rf_accuracy']}%</h2>
                <p>Test Accuracy</p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(7, 3.5))
        fig.patch.set_facecolor('#0f1629')
        ax.set_facecolor('#0f1629')
        models_list = ['Logistic Regression', 'Random Forest']
        accs        = [results['lr_accuracy'], results['rf_accuracy']]
        bars = ax.bar(models_list, accs, color=['#6366f1', '#8b5cf6'], width=0.4, edgecolor='none')
        ax.set_ylim(0, 115)
        ax.set_ylabel('Accuracy (%)', color='#a5b4fc')
        ax.tick_params(colors='#a5b4fc')
        ax.spines[:].set_visible(False)
        for bar, acc in zip(bars, accs):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
                    f'{acc}%', ha='center', color='#e2e8f0', fontsize=12, fontweight='bold')
        plt.tight_layout()
        st.pyplot(fig)

    with tab2:
        model_sel = st.radio("Select Model", ["Random Forest", "Logistic Regression"], horizontal=True)
        preds     = results['rf_pred'] if model_sel == "Random Forest" else results['lr_pred']
        y_test    = results['y_test']
        labels    = le_dict['career_label'].classes_

        cm = confusion_matrix(y_test, preds)
        fig_cm, ax_cm = plt.subplots(figsize=(10, 8))
        fig_cm.patch.set_facecolor('#0f1629')
        ax_cm.set_facecolor('#0f1629')
        sns.heatmap(cm, annot=True, fmt='d', xticklabels=labels, yticklabels=labels,
                    cmap='Blues', ax=ax_cm, linewidths=0.5, linecolor='#0a0e1a')
        ax_cm.set_xlabel('Predicted', color='#a5b4fc', fontsize=11)
        ax_cm.set_ylabel('Actual',    color='#a5b4fc', fontsize=11)
        ax_cm.tick_params(colors='#a5b4fc', labelsize=8, rotation=45)
        plt.title(f'Confusion Matrix – {model_sel}', color='#e2e8f0', fontsize=13, pad=15)
        plt.tight_layout()
        st.pyplot(fig_cm)

    with tab3:
        model_sel2 = st.radio("Model for Report", ["Random Forest", "Logistic Regression"],
                               horizontal=True, key="rep")
        report = results['rf_report'] if model_sel2 == "Random Forest" else results['lr_report']

        rows = []
        for label in le_dict['career_label'].classes_:
            if label in report:
                r = report[label]
                rows.append({
                    "Career":    label,
                    "Precision": round(r['precision'], 2),
                    "Recall":    round(r['recall'],    2),
                    "F1-Score":  round(r['f1-score'],  2),
                    "Support":   int(r['support']),
                })

        report_df = pd.DataFrame(rows)
        st.dataframe(
            report_df.style.background_gradient(
                subset=["Precision", "Recall", "F1-Score"], cmap="Blues"
            ),
            use_container_width=True, hide_index=True
        )

    st.markdown("<div class='section-header'>🗂️ Dataset Preview</div>", unsafe_allow_html=True)
    st.dataframe(df.head(15), use_container_width=True)


# ══════════════════════════════════════════════════════════════
# PAGE 5: REAL-TIME DASHBOARD
# ══════════════════════════════════════════════════════════════
elif page == "📡 Live Dashboard":
    import time
    import random

    st.markdown("""
    <div class='top-banner'>
        <h1>📡 Real-Time Activity Dashboard</h1>
        <p>Live prediction feed, career trends & skill distribution — auto-refreshes every 10 seconds</p>
    </div>
    """, unsafe_allow_html=True)

    # Session state init
    if "rt_total"        not in st.session_state: st.session_state["rt_total"]        = 247
    if "rt_activities"   not in st.session_state: st.session_state["rt_activities"]   = []
    if "rt_career_counts" not in st.session_state:
        st.session_state["rt_career_counts"] = {
            "ML Engineer": 84, "Data Analyst": 61, "DevOps Engineer": 42,
            "Full Stack Dev": 38, "UI/UX Designer": 22
        }
    if "rt_skill_dist"   not in st.session_state: st.session_state["rt_skill_dist"]   = {"High": 28, "Medium": 56, "Low": 16}
    if "rt_users"        not in st.session_state: st.session_state["rt_users"]        = 12
    if "rt_last_refresh" not in st.session_state: st.session_state["rt_last_refresh"] = time.time()

    FAKE_NAMES   = ["Aryan S.", "Priya M.", "Ravi K.", "Sneha T.", "Mohit G.",
                    "Divya R.", "Karan B.", "Pooja N.", "Amit J.", "Neha P.",
                    "Rahul V.", "Anjali S.", "Deepak C.", "Ritika L.", "Vikas M."]
    CAREERS_LIST = list(df['career_label'].unique())
    MODELS_LIST  = ["Random Forest", "Logistic Regression"]

    def simulate_tick():
        n = random.randint(1, 4)
        st.session_state["rt_total"] += n
        st.session_state["rt_users"]  = random.randint(8, 20)

        for _ in range(n):
            raw_name = st.session_state.get("username", "Anonymous")
            name     = random.choice(FAKE_NAMES) if random.random() > 0.3 else raw_name.capitalize()
            career   = random.choice(CAREERS_LIST)
            model    = random.choice(MODELS_LIST)
            ts       = time.strftime("%H:%M:%S")
            st.session_state["rt_activities"].insert(0, {
                "name": name, "career": career, "model": model, "time": ts
            })
            counts         = st.session_state["rt_career_counts"]
            counts[career] = counts.get(career, 0) + 1

        st.session_state["rt_activities"] = st.session_state["rt_activities"][:10]

        skill = st.session_state["rt_skill_dist"]
        for k in skill:
            skill[k] = max(5, skill[k] + random.randint(-3, 3))
        total_s = sum(skill.values())
        for k in skill:
            skill[k] = round((skill[k] / total_s) * 100)

        st.session_state["rt_last_refresh"] = time.time()

    elapsed = time.time() - st.session_state["rt_last_refresh"]
    if elapsed >= 10:
        simulate_tick()

    # Metrics row
    top_career = max(st.session_state["rt_career_counts"], key=st.session_state["rt_career_counts"].get)
    top_pct    = round(st.session_state["rt_career_counts"][top_career] / st.session_state["rt_total"] * 100)

    col1, col2, col3, col4 = st.columns(4)
    for col, icon, label, val, sub in [
        (col1, "📊", "Total Predictions",    str(st.session_state['rt_total']),     "since system start"),
        (col2, "🏆", "Top Career Today",      top_career,                             f"{top_pct}% of all predictions"),
        (col3, "👥", "Active Users",          str(st.session_state['rt_users']),     "in the last 10 seconds"),
        (col4, "🕐", "Last Refreshed",
         time.strftime("%H:%M:%S", time.localtime(st.session_state["rt_last_refresh"])),
         "auto every 10s"),
    ]:
        with col:
            st.markdown(f"""
            <div class='metric-card'>
                <p style='color:#6366f1; font-size:0.82rem;'>{icon} {label}</p>
                <h2 style='color:#a5b4fc; font-size:1.5rem;'>{val}</h2>
                <p style='font-size:0.72rem; color:#4b5563;'>{sub}</p>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_feed, col_bars = st.columns([1.2, 1])

    with col_feed:
        st.markdown("<div class='section-header'>🔴 Recent Prediction Activity</div>",
                    unsafe_allow_html=True)

        if not st.session_state["rt_activities"]:
            st.info("No predictions yet. Use Career Predictor to generate activity!")
        else:
            for act in st.session_state["rt_activities"][:8]:
                name_parts = act["name"].split()
                initials   = (name_parts[0][0] + name_parts[1][0]).upper() if len(name_parts) >= 2 \
                             else act["name"][:2].upper()
                st.markdown(f"""
                <div style='display:flex; align-items:center; gap:12px;
                            background:#1a2035; border-radius:10px;
                            padding:10px 14px; margin:6px 0;
                            border-left:3px solid #6366f1;'>
                    <div style='width:36px; height:36px; border-radius:50%;
                                background:linear-gradient(135deg,#6366f1,#8b5cf6);
                                color:white; display:flex; align-items:center;
                                justify-content:center; font-weight:bold;
                                font-size:0.8rem; flex-shrink:0;'>
                        {initials}
                    </div>
                    <div style='flex:1;'>
                        <p style='margin:0; font-size:0.88rem; color:#e2e8f0; font-weight:600;'>
                            {act["name"]}
                        </p>
                        <p style='margin:0; font-size:0.78rem; color:#6366f1;'>
                            🎯 {act["career"]} &nbsp;·&nbsp; 🤖 {act["model"]}
                        </p>
                    </div>
                    <span style='font-size:0.72rem; color:#4b5563; flex-shrink:0;'>{act["time"]}</span>
                </div>
                """, unsafe_allow_html=True)

    with col_bars:
        st.markdown("<div class='section-header'>📈 Most Predicted Careers</div>",
                    unsafe_allow_html=True)

        sorted_careers = sorted(
            st.session_state["rt_career_counts"].items(), key=lambda x: x[1], reverse=True
        )[:6]
        max_val    = sorted_careers[0][1] if sorted_careers else 1
        bar_colors = ["#6366f1", "#8b5cf6", "#a78bfa", "#c4b5fd", "#4f46e5", "#4338ca"]

        for i, (career, count) in enumerate(sorted_careers):
            pct   = round((count / st.session_state["rt_total"]) * 100)
            bar_w = round((count / max_val) * 100)
            color = bar_colors[i % len(bar_colors)]
            st.markdown(f"""
            <div style='margin:8px 0;'>
                <div style='display:flex; justify-content:space-between;
                            font-size:0.82rem; margin-bottom:4px;'>
                    <span style='color:#c7d2fe;'>{career}</span>
                    <span style='color:#6366f1;'>{count} ({pct}%)</span>
                </div>
                <div style='background:rgba(99,102,241,0.12); border-radius:4px; height:8px;'>
                    <div style='background:{color}; width:{bar_w}%;
                                height:8px; border-radius:4px;
                                box-shadow:0 0 6px {color}88;
                                transition:width 0.5s ease;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Skill distribution pie
    st.markdown("<div class='section-header'>🎓 Live Skill Level Distribution</div>",
                unsafe_allow_html=True)

    skill_data   = st.session_state["rt_skill_dist"]
    col_pie, col_pie_info = st.columns([1, 1.5])

    with col_pie:
        fig_sk, ax_sk = plt.subplots(figsize=(3, 3))
        fig_sk.patch.set_facecolor('#0a0e1a')
        ax_sk.set_facecolor('#0a0e1a')
        wedge_colors = ['#6366f1', '#8b5cf6', '#a78bfa']
        wedges, texts, autotexts = ax_sk.pie(
            skill_data.values(), labels=skill_data.keys(),
            autopct='%1.0f%%', colors=wedge_colors, startangle=90,
            wedgeprops=dict(edgecolor='#0a0e1a', linewidth=2)
        )
        for text in texts:
            text.set_color('#c7d2fe')
            text.set_fontsize(9)
        for at in autotexts:
            at.set_color('white')
            at.set_fontsize(8)
        plt.tight_layout()
        st.pyplot(fig_sk)

    with col_pie_info:
        st.markdown("<br><br>", unsafe_allow_html=True)
        for skill, color in zip(skill_data.keys(), ['#6366f1', '#8b5cf6', '#a78bfa']):
            st.markdown(f"""
            <div style='display:flex; align-items:center; gap:10px; margin:10px 0;'>
                <div style='width:14px; height:14px; border-radius:3px;
                            background:{color}; flex-shrink:0;
                            box-shadow:0 0 6px {color}88;'></div>
                <span style='color:#c7d2fe; font-size:0.9rem; font-weight:600;'>{skill}</span>
                <span style='color:#6366f1; font-size:0.9rem; margin-left:auto;'>
                    {skill_data[skill]}%
                </span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_btn, col_info = st.columns([1, 3])
    with col_btn:
        if st.button("🔄 Refresh Now"):
            simulate_tick()
            st.rerun()
    with col_info:
        last_t = time.strftime("%H:%M:%S", time.localtime(st.session_state["rt_last_refresh"]))
        st.markdown(f"""
        <p style='color:#4b5563; font-size:0.8rem; margin-top:10px;'>
            ⚡ Auto-refreshes every 10s on page interaction &nbsp;|&nbsp; Last update: {last_t}
        </p>
        """, unsafe_allow_html=True)

    import time as _time
    _time.sleep(10)
    st.rerun()

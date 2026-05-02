# 🎯 AI-Powered Career Guidance & Skill Recommendation System
### MCA Final Year Major Project

---

## 📌 Project Overview

An intelligent career guidance system that predicts the most suitable IT career path for students based on their skills, interests, and background — using **Machine Learning** techniques.

---

## 🛠️ Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Language** | Python 3.9+ |
| **ML Libraries** | Pandas, NumPy, Scikit-learn |
| **Frontend** | Streamlit |
| **ML Models** | Logistic Regression, Random Forest |
| **Encoding** | Label Encoding (Scikit-learn) |
| **Visualization** | Matplotlib, Seaborn |

---

## 📁 Project Structure

```
career_guidance/
│
├── app.py                  ← Main Streamlit Application
├── model_train.py          ← ML Model Training (LR + RF)
├── recommendations.py      ← Course & Skill Roadmap Logic
├── requirements.txt        ← Python Dependencies
│
├── data/
│   └── career_dataset.csv  ← Manual Dataset (50 profiles)
│
└── models/                 ← Auto-generated on first run
    ├── lr_model.pkl
    ├── rf_model.pkl
    └── label_encoders.pkl
```

---

## 🚀 How to Run

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Streamlit App
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📊 Dataset Description

**50 manually created student profiles** with these features:

| Feature | Type | Values |
|---------|------|--------|
| interest | Categorical | Web Dev, Data Science, Cybersecurity, etc. |
| strongest_subject | Categorical | Programming, Mathematics, Networking, etc. |
| coding_skill | Ordinal | Low / Medium / High |
| communication_skill | Ordinal | Low / Medium / High |
| math_skill | Ordinal | Low / Medium / High |
| experience_years | Numerical | 0–10 |
| preferred_work | Categorical | Remote / Office |
| career_label | Target | 10 Career Classes |

---

## 🤖 ML Pipeline

```
Raw CSV → Label Encoding → Train/Test Split (80/20)
      ↓
Logistic Regression ──→ Accuracy Score
Random Forest      ──→ Accuracy Score
      ↓
Best Model → Career Prediction → Recommendations
```

---

## 🎯 Predicted Career Paths (10 Classes)

1. Web Developer
2. Data Scientist
3. Cybersecurity Analyst
4. Mobile App Developer
5. ML Engineer
6. UI/UX Designer
7. Cloud Engineer
8. Business Analyst
9. Database Administrator
10. DevOps Engineer

---

## 📱 Application Pages

| Page | Description |
|------|-------------|
| 🏠 Dashboard | Overview, dataset stats, feature charts |
| 🔮 Career Predictor | Input form → ML prediction → Top 3 results + salary |
| 📚 Course Recommender | Curated courses per career from Udemy, Coursera, etc. |
| 🗺️ Skill Roadmap | Beginner → Intermediate → Advanced skill plan |
| 📊 Model Analytics | Accuracy, confusion matrix, classification report |

---

## 📈 Model Evaluation Metrics

- **Accuracy Score** (primary metric)
- **Confusion Matrix**
- **Classification Report** (Precision, Recall, F1-score per class)

---

## 👨‍🎓 Project Details

- **Type**: MCA Final Year Major Project
- **Domain**: AI / Machine Learning / Career Guidance
- **Algorithm**: Supervised Classification
- **Dataset**: Manual (domain knowledge-based)
"# Career-AI-" 

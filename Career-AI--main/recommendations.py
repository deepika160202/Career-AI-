"""
recommendations.py - Course & Skill Roadmap Recommendation Logic
"""

# ─────────────────────────────────────────────────────────────
# CAREER → SKILLS ROADMAP
# ─────────────────────────────────────────────────────────────
SKILL_ROADMAP = {
    "Web Developer": {
        "beginner": ["HTML5 & CSS3 Basics", "JavaScript Fundamentals", "Git & GitHub"],
        "intermediate": ["React.js / Vue.js", "Node.js & Express", "REST APIs", "Responsive Design"],
        "advanced": ["TypeScript", "Next.js", "Docker & CI/CD", "Web Security"],
        "tools": ["VS Code", "Figma", "Postman", "Chrome DevTools"]
    },
    "Data Scientist": {
        "beginner": ["Python Basics", "NumPy & Pandas", "Statistics & Probability"],
        "intermediate": ["Data Visualization (Matplotlib, Seaborn)", "Machine Learning (Scikit-learn)", "SQL & Databases"],
        "advanced": ["Deep Learning (TensorFlow/PyTorch)", "Big Data (Spark)", "Model Deployment"],
        "tools": ["Jupyter Notebook", "Tableau", "Power BI", "Google Colab"]
    },
    "Cybersecurity Analyst": {
        "beginner": ["Networking Basics (TCP/IP)", "Linux OS", "Cryptography Fundamentals"],
        "intermediate": ["Ethical Hacking", "Penetration Testing", "Firewalls & IDS/IPS"],
        "advanced": ["Malware Analysis", "SOC Operations", "Cloud Security"],
        "tools": ["Kali Linux", "Wireshark", "Metasploit", "Nmap"]
    },
    "Mobile App Developer": {
        "beginner": ["Java / Kotlin Basics", "Android Studio Setup", "UI Layouts"],
        "intermediate": ["Flutter / React Native", "REST API Integration", "SQLite / Firebase"],
        "advanced": ["App Performance Optimization", "Play Store Publishing", "AR Features"],
        "tools": ["Android Studio", "Xcode", "Flutter", "Firebase Console"]
    },
    "ML Engineer": {
        "beginner": ["Python & Math Foundations", "Linear Algebra", "Probability & Statistics"],
        "intermediate": ["Scikit-learn", "Feature Engineering", "Model Evaluation Metrics"],
        "advanced": ["Deep Learning", "MLOps & Model Serving", "Transformers & LLMs"],
        "tools": ["TensorFlow", "PyTorch", "MLflow", "Kubeflow"]
    },
    "UI/UX Designer": {
        "beginner": ["Design Principles", "Color Theory", "Typography Basics"],
        "intermediate": ["Figma / Adobe XD", "User Research Methods", "Wireframing"],
        "advanced": ["Prototyping & Testing", "Design Systems", "Accessibility (WCAG)"],
        "tools": ["Figma", "Adobe XD", "InVision", "Miro"]
    },
    "Cloud Engineer": {
        "beginner": ["Cloud Computing Concepts", "Linux Administration", "Networking Basics"],
        "intermediate": ["AWS / Azure / GCP", "Docker & Kubernetes", "Infrastructure as Code"],
        "advanced": ["Cloud Architecture Design", "Cost Optimization", "Multi-cloud Strategy"],
        "tools": ["AWS Console", "Terraform", "Ansible", "Kubernetes Dashboard"]
    },
    "Business Analyst": {
        "beginner": ["Business Communication", "Excel & Data Analysis", "Problem Solving Methods"],
        "intermediate": ["Requirements Engineering", "UML Diagrams", "SQL for Business"],
        "advanced": ["Agile & Scrum", "Stakeholder Management", "BI Tools (Tableau/Power BI)"],
        "tools": ["Microsoft Excel", "Jira", "Confluence", "Power BI"]
    },
    "Database Administrator": {
        "beginner": ["DBMS Concepts", "SQL Basics", "ER Diagrams"],
        "intermediate": ["MySQL / PostgreSQL", "Query Optimization", "Backup & Recovery"],
        "advanced": ["NoSQL (MongoDB, Redis)", "Database Security", "Replication & Sharding"],
        "tools": ["MySQL Workbench", "pgAdmin", "MongoDB Compass", "Oracle SQL Developer"]
    },
    "DevOps Engineer": {
        "beginner": ["Linux & Shell Scripting", "Git & Version Control", "Networking Basics"],
        "intermediate": ["Docker", "Jenkins / GitHub Actions", "Kubernetes"],
        "advanced": ["Site Reliability Engineering", "Monitoring (Prometheus, Grafana)", "Security DevOps"],
        "tools": ["Docker", "Kubernetes", "Jenkins", "Terraform"]
    }
}

# ─────────────────────────────────────────────────────────────
# CAREER → COURSE RECOMMENDATIONS
# ─────────────────────────────────────────────────────────────
COURSE_RECOMMENDATIONS = {

    "Business Analyst": [
        {"title": "Business Analysis Fundamentals", "platform": "Coursera", "duration": "3 months", "rating": "⭐ 4.6","level": "Beginner", "link": "https://www.coursera.org/search?query=business%20analysis"},
        {"title": "Google Business Intelligence Certificate","platform": "Coursera", "duration": "6 months", "rating": "⭐ 4.7","level": "Intermediate", "link": "https://www.coursera.org/professional-certificates/google-business-intelligence"},
        {"title": "Agile Business Analysis","platform": "Coursera","duration": "2 months","rating": "⭐ 4.8", "level": "Advanced","link": "https://www.coursera.org/search?query=advanced%20business%20analytics"}
    ],

    "Database Administrator": [
        {"title": "SQL for Beginners",  "platform": "Coursera", "duration": "2 months",  "rating": "⭐ 4.6", "level": "Beginner","link": "https://www.coursera.org/learn/sql-for-data-science" },
        {"title": "Database Management Systems","platform": "Coursera","duration": "3 months","rating": "⭐ 4.7","level": "Intermediate", "link": "https://www.coursera.org/learn/sql-data-science"},
        {"title": "Advanced Database Systems", "platform": "edX", "duration": "4 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.edx.org/learn/databases"}  
    ], 

    "ML Engineer": [
        {"title": "Machine Learning Crash Course","platform": "Google","duration": "1 month","rating": "⭐ 4.7","level": "Beginner","link": "https://developers.google.com/machine-learning/crash-course"},
        {"title": "Machine Learning by Andrew Ng", "platform": "Coursera", "duration": "2 months", "rating": "⭐ 4.9", "level": "Intermediate", "link": "https://www.coursera.org/learn/machine-learning"},
        {"title": "Deep Learning Specialization", "platform": "Coursera", "duration": "4 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.coursera.org/specializations/deep-learning"}
    ],


    "Data Scientist": [
        {"title": "IBM Data Science Professional Certificate", "platform": "Coursera", "duration": "10 months", "rating": "⭐ 4.6", "level": "Beginner", "link": "https://www.coursera.org/professional-certificates/ibm-data-science"},
        {"title": "Machine Learning by Andrew Ng", "platform": "Coursera", "duration": "2 months", "rating": "⭐ 4.9", "level": "Intermediate", "link": "https://www.coursera.org/learn/machine-learning"},
        {"title": "Deep Learning Specialization", "platform": "Coursera", "duration": "4 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.coursera.org/specializations/deep-learning"}
    ],

    "Web Developer": [
        {"title": "Web Development Bootcamp", "platform": "Coursera", "duration": "8 months", "rating": "⭐ 4.7", "level": "Beginner", "link": "https://www.coursera.org/search?query=web%20development"},
        {"title": "Frontend Developer Career Path", "platform": "Scrimba", "duration": "6 months", "rating": "⭐ 4.8", "level": "Intermediate", "link": "https://scrimba.com/learn/frontend"},
        {"title": "Full Stack Open", "platform": "University of Helsinki", "duration": "4 months", "rating": "⭐ 4.9", "level": "Advanced", "link": "https://fullstackopen.com/en/"}
    ],

    "Cybersecurity Analyst": [
        {"title": "Introduction to Cyber Security", "platform": "Cisco", "duration": "1 month", "rating": "⭐ 4.6", "level": "Beginner", "link": "https://skillsforall.com/course/introduction-to-cybersecurity"},
        {"title": "Google Cybersecurity Certificate", "platform": "Coursera", "duration": "6 months", "rating": "⭐ 4.7", "level": "Intermediate", "link": "https://www.coursera.org/professional-certificates/google-cybersecurity"},
        {"title": "Ethical Hacking", "platform": "Coursera", "duration": "4 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.coursera.org/search?query=advanced%20cybersecurity"}
    ],

    "Cloud Engineer": [
        {"title": "AWS Cloud Practitioner", "platform": "AWS", "duration": "1 month", "rating": "⭐ 4.6", "level": "Beginner", "link": "https://aws.amazon.com/training/learn-about/cloud-practitioner/"},
        {"title": "AWS Solutions Architect", "platform": "Coursera", "duration": "3 months", "rating": "⭐ 4.7", "level": "Intermediate", "link": "https://www.coursera.org/professional-certificates/aws-cloud-solutions-architect"},
        {"title": "Google Cloud Architect", "platform": "Coursera", "duration": "4 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.coursera.org/professional-certificates/gcp-cloud-architect"}
    ],

    "UI/UX Designer": [
        {"title": "Google UX Design Certificate", "platform": "Coursera", "duration": "6 months", "rating": "⭐ 4.7", "level": "Beginner", "link": "https://www.coursera.org/professional-certificates/google-ux-design"},
        {"title": "UI UX Design Course", "platform": "Coursera", "duration": "3 months", "rating": "⭐ 4.6", "level": "Intermediate", "link": "https://www.coursera.org/search?query=ui%20ux%20design"},
        {"title": "Interaction Design Specialization", "platform": "Coursera", "duration": "4 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.coursera.org/specializations/interaction-design"}
    ],

   "Mobile App Developer": [
        {"title": "Android App Development for Beginners", "platform": "Coursera", "duration": "3 months", "rating": "⭐ 4.6", "level": "Beginner", "link": "https://www.coursera.org/search?query=android%20app%20development"},
        {"title": "Flutter Development Bootcamp", "platform": "Coursera", "duration": "4 months", "rating": "⭐ 4.7", "level": "Intermediate", "link": "https://www.coursera.org/search?query=flutter%20development"},
        {"title": "React Native Advanced", "platform": "Coursera", "duration": "3 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.coursera.org/search?query=advanced%20mobile%20app%20development"}
    ],

    "DevOps Engineer": [
        {"title": "DevOps Fundamentals", "platform": "Coursera", "duration": "2 months", "rating": "⭐ 4.6", "level": "Beginner", "link": "https://www.coursera.org/learn/devops-culture-and-mindset"},
        {"title": "Docker & Kubernetes", "platform": "Coursera", "duration": "3 months", "rating": "⭐ 4.7", "level": "Intermediate", "link": "https://www.coursera.org/learn/ibm-containers-docker-kubernetes-openshift"},
        {"title": "CI/CD Pipelines", "platform": "Coursera", "duration": "3 months", "rating": "⭐ 4.8", "level": "Advanced", "link": "https://www.coursera.org/search?query=devops%20ci%20cd"}
        
    ],


}


# ─────────────────────────────────────────────────────────────
# CAREER → SALARY INFO (Indian Market)
# ─────────────────────────────────────────────────────────────
CAREER_SALARY = {
    "Web Developer":          {"fresher": "3–5 LPA", "mid": "6–12 LPA", "senior": "15–25 LPA"},
    "Data Scientist":         {"fresher": "5–8 LPA", "mid": "10–18 LPA", "senior": "20–40 LPA"},
    "Cybersecurity Analyst":  {"fresher": "4–6 LPA", "mid": "8–15 LPA", "senior": "18–30 LPA"},
    "Mobile App Developer":   {"fresher": "3–6 LPA", "mid": "7–14 LPA", "senior": "15–28 LPA"},
    "ML Engineer":            {"fresher": "6–10 LPA", "mid": "12–22 LPA", "senior": "25–50 LPA"},
    "UI/UX Designer":         {"fresher": "3–5 LPA", "mid": "6–12 LPA", "senior": "14–22 LPA"},
    "Cloud Engineer":         {"fresher": "5–8 LPA", "mid": "10–20 LPA", "senior": "22–40 LPA"},
    "Business Analyst":       {"fresher": "4–6 LPA", "mid": "8–14 LPA", "senior": "15–25 LPA"},
    "Database Administrator": {"fresher": "3–5 LPA", "mid": "6–12 LPA", "senior": "14–22 LPA"},
    "DevOps Engineer":        {"fresher": "5–8 LPA", "mid": "10–20 LPA", "senior": "22–40 LPA"},
}

def get_roadmap(career):
    return SKILL_ROADMAP.get(career, {})

def get_courses(career):
    return COURSE_RECOMMENDATIONS.get(career, [])

def get_salary(career):
    return CAREER_SALARY.get(career, {})

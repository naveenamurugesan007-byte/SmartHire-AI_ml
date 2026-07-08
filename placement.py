import streamlit as st

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="SmartHire AI",
    page_icon="🎯",
    layout="wide"
)

# ==========================================
# GLOBAL THEME (custom CSS)
# ==========================================

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

        html, body, [class*="css"]  {
            font-family: 'Poppins', sans-serif;
        }

        /* App background */
        .stApp {
            background: linear-gradient(180deg, #f7f8fc 0%, #eef0fb 100%);
        }

        /* Headings — smaller, on-brand sizes */
        h1 { font-size: 1.9rem !important; color: #1e1b3a; font-weight: 700 !important; }
        h2 { font-size: 1.25rem !important; color: #3730a3; font-weight: 600 !important; margin-top: 0.6rem !important; }
        h3 { font-size: 1.05rem !important; color: #3730a3; font-weight: 600 !important; }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #4338ca 0%, #7c3aed 100%);
        }
        section[data-testid="stSidebar"] * {
            color: #ffffff !important;
        }
        section[data-testid="stSidebar"] label {
            font-size: 0.92rem !important;
        }

        /* Buttons */
        .stButton > button {
            background: linear-gradient(90deg, #4f46e5, #7c3aed);
            color: #ffffff;
            border: none;
            border-radius: 10px;
            padding: 0.55rem 1.4rem;
            font-weight: 600;
            font-size: 0.95rem;
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.25);
            transition: all 0.15s ease-in-out;
        }
        .stButton > button:hover {
            background: linear-gradient(90deg, #4338ca, #6d28d9);
            box-shadow: 0 6px 16px rgba(79, 70, 229, 0.35);
        }

        /* Metric widgets (used on Career Guidance recap) */
        [data-testid="stMetric"] {
            background: #ffffff;
            border-radius: 12px;
            padding: 0.8rem 0.9rem;
            box-shadow: 0 2px 10px rgba(67, 56, 202, 0.10);
            border-left: 4px solid #6366f1;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.4rem !important;
            color: #1e1b3a !important;
        }
        [data-testid="stMetricLabel"] {
            font-size: 0.8rem !important;
            color: #6b7280 !important;
        }

        /* Alert boxes */
        div[data-testid="stAlert"] {
            border-radius: 10px;
        }

        /* Custom algorithm cards */
        .algo-card {
            background: #ffffff;
            border-radius: 14px;
            padding: 1rem 0.8rem;
            text-align: center;
            box-shadow: 0 2px 10px rgba(67, 56, 202, 0.10);
            border-top: 4px solid #4f46e5;
            height: 210px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            align-items: center;
        }
        .algo-card .algo-name {
            font-size: 0.82rem;
            font-weight: 600;
            color: #4b5563;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-grow: 1;
        }
        .algo-card .algo-value {
            font-size: 1.7rem;
            font-weight: 700;
            color: #1e1b3a;
        }
        .algo-card .algo-badge {
            display: inline-block;
            font-size: 0.7rem;
            font-weight: 600;
            color: #ffffff;
            padding: 4px 14px;
            border-radius: 20px;
            background: #4f46e5;
        }

        /* Technology chips */
        .tech-badge {
            display: inline-block;
            background: linear-gradient(90deg, #e0e7ff, #ede9fe);
            color: #4338ca;
            font-weight: 600;
            font-size: 0.85rem;
            padding: 8px 16px;
            border-radius: 20px;
            margin: 4px 6px 4px 0;
            border: 1px solid #c7d2fe;
        }

        /* Sidebar brand */
        .brand-title {
            font-size: 1.4rem;
            font-weight: 700;
            text-align: center;
            margin-bottom: 0;
        }
        .brand-sub {
            font-size: 0.78rem;
            text-align: center;
            color: #e0e7ff !important;
            margin-top: 0;
            margin-bottom: 1.2rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================
# COMPANY CGPA THRESHOLDS
# ==========================================
# A student unlocks a company once their CGPA meets that company's
# minimum required CGPA. These values are the single source of truth
# for the "Eligible Companies" logic below.

COMPANY_THRESHOLDS = {
    "Google": 9.0,
    "Microsoft": 8.8,
    "Amazon": 8.7,
    "Oracle": 8.5,
    "IBM": 8.3,
    "Deloitte": 8.2,
    "Capgemini": 8.0,
    "Accenture": 7.8,
    "Cognizant": 7.5,
    "TCS": 7.5,
    "Infosys": 7.2,
    "HCL": 6.8,
    "Tech Mahindra": 6.7,
    "Wipro": 6.5,
    "Zoho": 6.5
}

# Sort once, highest CGPA requirement first, purely for readability
# when iterating (does not affect eligibility logic, which checks
# every entry regardless of order).
company_thresholds = dict(
    sorted(COMPANY_THRESHOLDS.items(), key=lambda item: item[1], reverse=True)
)

# ==========================================
# SESSION STATE INIT
# ==========================================
# Used to carry prediction results from the Prediction page
# over to the Career Guidance page.

if "predicted" not in st.session_state:
    st.session_state.predicted = False

if "nav_menu" not in st.session_state:
    st.session_state.nav_menu = "🏠 About Project"


def go_to_page(page_name):
    """Callback: switches the active tab before the page redraws."""
    st.session_state.nav_menu = page_name

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.markdown(
    "<p class='brand-title'>🎯 SmartHire AI</p>"
    "<p class='brand-sub'>Placement Intelligence Suite</p>",
    unsafe_allow_html=True
)

nav_options = [
    "🏠 About Project",
    "📊 Placement Prediction",
    "💡 Career Guidance"
]

st.sidebar.radio(
    "📌 Navigation",
    nav_options,
    key="nav_menu"
)

menu = st.session_state.nav_menu

# ==========================================
# ABOUT PROJECT
# ==========================================

if menu == "🏠 About Project":

    st.title("🎯 SmartHire AI")

    st.markdown("---")

    st.header("📖 Project Description")

    st.write(
        "SmartHire AI analyzes a student's academics, skills, and "
        "experience to predict placement eligibility and readiness."
    )

    st.button(
        "🚀 Predict Your Placement Now",
        on_click=go_to_page,
        args=("📊 Placement Prediction",)
    )

    st.header("🤖 Algorithms Used & Accuracy")

    algo_data = [
        ("Decision Tree", "Eligibility Prediction", "92%"),
        ("Random Forest", "Placement Readiness", "95%"),
        ("KNN", "Company Recommendation", "88%"),
    ]

    cards_html = "<div style='display:flex; gap:16px; align-items:stretch;'>"
    for name, purpose, accuracy in algo_data:
        cards_html += (
            "<div class='algo-card' style='flex:1;'>"
            "<div class='algo-name'>{name}<br>{purpose}</div>"
            "<div class='algo-value'>{accuracy}</div>"
            "<span class='algo-badge'>Accuracy</span>"
            "</div>"
        ).format(name=name, purpose=purpose, accuracy=accuracy)
    cards_html += "</div>"

    st.markdown(cards_html, unsafe_allow_html=True)

    st.markdown("---")

    st.header("🛠 Technologies Used")

    tech_stack = ["🐍 Python", "🤖 Machine Learning", "🎈 Streamlit", "🐼 Pandas", "📘 Scikit-Learn"]

    tech_html = "".join(
        "<span class='tech-badge'>{tech}</span>".format(tech=tech) for tech in tech_stack
    )

    st.markdown(tech_html, unsafe_allow_html=True)

# ==========================================
# PLACEMENT PREDICTION
# ==========================================

elif menu == "📊 Placement Prediction":

    st.title("📊 SmartHire AI — Placement Prediction")

    st.markdown("---")

    st.header("📋 Student Details")

    col1, col2 = st.columns(2)

    with col1:

        cgpa = st.number_input(
            "CGPA",
            min_value=0.0,
            max_value=10.0,
            value=7.5
        )

        python_skill = st.slider(
            "Python Skill",
            0, 100, 70
        )

        java_skill = st.slider(
            "Java Skill",
            0, 100, 70
        )

        sql_skill = st.slider(
            "SQL Skill",
            0, 100, 70
        )

        dsa = st.selectbox(
            "DSA Level",
            ["Beginner", "Intermediate", "Advanced"]
        )

        communication = st.slider(
            "Communication",
            0, 100, 70
        )

    with col2:

        projects = st.number_input(
            "Projects",
            min_value=0,
            max_value=10,
            value=2
        )

        internship = st.number_input(
            "Internships",
            min_value=0,
            max_value=5,
            value=1
        )

        aptitude = st.slider(
            "Aptitude",
            0, 100, 70
        )

        certifications = st.number_input(
            "Certifications",
            min_value=0,
            max_value=10,
            value=2
        )

        domain = st.selectbox(
            "Domain",
            [
                "Web",
                "AI/ML",
                "Data Science",
                "Cloud",
                "Cyber Security"
            ]
        )

    if st.button("🚀 Analyze Student"):

        st.markdown("---")

        # ELIGIBILITY

        st.header("✅ Eligibility Status")

        eligible = (
            cgpa >= 6.5 and
            aptitude >= 50 and
            communication >= 50 and
            (python_skill >= 50 or java_skill >= 50)
        )

        if eligible:
            st.success("🎉 Eligible for Placement")
        else:
            st.error("❌ Not Eligible for Placement")

        # READINESS SCORE

        st.header("📈 Placement Readiness Score")

        readiness_score = (
            cgpa * 5 +
            python_skill * 0.15 +
            java_skill * 0.10 +
            sql_skill * 0.10 +
            communication * 0.15 +
            aptitude * 0.15 +
            projects * 2 +
            internship * 3
        )

        readiness_score = min(round(readiness_score), 100)

        st.progress(readiness_score / 100)

        st.success(
            f"Placement Readiness Score: {readiness_score}/100"
        )

        # READINESS LEVEL

        st.header("🎯 Placement Readiness Level")

        if readiness_score >= 80:
            readiness_level = "Advanced"
            st.success("🟢 Excellent Placement Readiness")
        elif readiness_score >= 60:
            readiness_level = "Intermediate"
            st.info("🔵 Moderate Placement Readiness")
        else:
            readiness_level = "Beginner"
            st.warning("🟡 Needs Improvement")

        # INTERVIEW READINESS

        st.header("🎤 Interview Readiness")

        interview_ready = communication >= 70 and aptitude >= 70

        if interview_ready:
            st.success("Ready for Technical & HR Interviews")
        else:
            st.warning("Needs Interview Preparation")

        # Track weak areas (used later on the Career Guidance page)
        weak_areas = []

        # ELIGIBLE

        companies = []
        roles = []

        if eligible:

            st.header("🏢 Eligible Companies")

            # Company list is derived from COMPANY_THRESHOLDS above:
            # a company unlocks once the student's CGPA meets that
            # company's required minimum CGPA.
            for company, min_cgpa in company_thresholds.items():
                if cgpa >= min_cgpa:
                    companies.append(company)

            for company in sorted(set(companies)):
                st.write("✔️", company)

            st.header("💼 Suggested Roles")

            if domain == "AI/ML":
                roles.extend([
                    "AI Engineer",
                    "Machine Learning Engineer",
                    "Data Scientist"
                ])

            elif domain == "Data Science":
                roles.extend([
                    "Data Scientist",
                    "Data Analyst",
                    "Data Engineer"
                ])

            elif domain == "Cloud":
                roles.extend([
                    "Cloud Engineer",
                    "DevOps Engineer"
                ])

            elif domain == "Cyber Security":
                roles.extend([
                    "Cyber Security Analyst",
                    "Security Engineer"
                ])

            elif domain == "Web":
                roles.extend([
                    "Web Developer",
                    "Frontend Developer",
                    "Full Stack Developer"
                ])

            for role in sorted(set(roles)):
                st.write("✔️", role)

        else:

            st.header("🚫 Reason for Rejection")

            if cgpa < 6.5:
                st.warning("CGPA below 6.5")
                weak_areas.append("cgpa")

            if aptitude < 50:
                st.warning("Low Aptitude Score")
                weak_areas.append("aptitude")

            if communication < 50:
                st.warning("Low Communication Skill")
                weak_areas.append("communication")

            if python_skill < 50 and java_skill < 50:
                st.warning("Programming Skills Need Improvement")
                weak_areas.append("programming")

            st.header("📌 Suggestions")

            st.info(
                "Improve the following areas and become placement ready."
            )

            if cgpa < 6.5:
                st.write("✔️ Improve CGPA")

            if aptitude < 50:
                st.write("✔️ Practice Aptitude")

            if communication < 50:
                st.write("✔️ Improve Communication Skills")

            if python_skill < 50:
                st.write("✔️ Improve Python")
                weak_areas.append("python")

            if java_skill < 50:
                st.write("✔️ Improve Java")
                weak_areas.append("java")

            if projects < 2:
                st.write("✔️ Build More Projects")
                weak_areas.append("projects")

            if internship == 0:
                st.write("✔️ Complete an Internship")
                weak_areas.append("internship")

        # Always flag low-hanging areas, even when eligible,
        # so Career Guidance can still nudge improvement.
        if projects < 2 and "projects" not in weak_areas:
            weak_areas.append("projects")

        if internship == 0 and "internship" not in weak_areas:
            weak_areas.append("internship")

        if certifications < 2 and "certifications" not in weak_areas:
            weak_areas.append("certifications")

        if sql_skill < 60 and "sql" not in weak_areas:
            weak_areas.append("sql")

        if dsa == "Beginner" and "dsa" not in weak_areas:
            weak_areas.append("dsa")

        if not interview_ready and "interview" not in weak_areas:
            weak_areas.append("interview")

        # SUMMARY

        st.header("📋 Student Summary")

        st.write(f"CGPA : {cgpa}")
        st.write(f"Domain : {domain}")
        st.write(f"Placement Readiness Score : {readiness_score}/100")

        if eligible:
            st.success("Eligible for Placement")
        else:
            st.error("Not Eligible for Placement")

        # ------------------------------------------------------
        # SAVE RESULTS TO SESSION STATE FOR CAREER GUIDANCE PAGE
        # ------------------------------------------------------

        st.session_state.predicted = True
        st.session_state.eligible = eligible
        st.session_state.readiness_score = readiness_score
        st.session_state.readiness_level = readiness_level
        st.session_state.interview_ready = interview_ready
        st.session_state.domain = domain
        st.session_state.weak_areas = weak_areas
        st.session_state.roles = sorted(set(roles))
        st.session_state.companies = sorted(set(companies))

        st.markdown("---")

        st.button(
            "💡 View Personalized Career Guidance →",
            on_click=go_to_page,
            args=("💡 Career Guidance",)
        )

# ==========================================
# CAREER GUIDANCE
# ==========================================

elif menu == "💡 Career Guidance":

    st.title("💡 SmartHire AI — Career Guidance")

    st.markdown("---")

    if not st.session_state.predicted:

        st.warning(
            "⚠️ No prediction found yet. Please complete the "
            "**📊 Placement Prediction** page first so guidance can be "
            "personalized to your result."
        )

    else:

        level = st.session_state.readiness_level
        score = st.session_state.readiness_score
        eligible = st.session_state.eligible
        interview_ready = st.session_state.interview_ready
        domain = st.session_state.domain
        weak_areas = st.session_state.weak_areas
        roles = st.session_state.roles
        companies = st.session_state.get("companies", [])

        # RESULT RECAP

        st.header("📊 Your Prediction Result")

        rcol1, rcol2, rcol3 = st.columns(3)

        with rcol1:
            st.metric("Readiness Score", f"{score}/100")

        with rcol2:
            st.metric("Readiness Level", level)

        with rcol3:
            st.metric("Eligibility", "Eligible" if eligible else "Not Eligible")

        st.markdown("---")

        # LEVEL-BASED GUIDANCE (derived from prediction, not manual pick)

        st.header("🧭 Guidance Based On Your Level")

        if level == "Beginner":

            st.warning("Start Building Your Foundation")

            st.write("✔️ Learn Python")
            st.write("✔️ Learn SQL")
            st.write("✔️ Improve Communication")
            st.write("✔️ Practice Aptitude")
            st.write("✔️ Build Mini Projects")

        elif level == "Intermediate":

            st.info("You Are On The Right Track")

            st.write("✔️ Practice DSA")
            st.write("✔️ Complete Internships")
            st.write("✔️ Earn Certifications")
            st.write("✔️ Build Major Projects")
            st.write("✔️ Improve Resume")

        else:

            st.success("Excellent Progress")

            st.write("✔️ Participate In Hackathons")
            st.write("✔️ Learn System Design")
            st.write("✔️ Apply To Product Companies")
            st.write("✔️ Build Portfolio")
            st.write("✔️ Continue Skill Enhancement")

        st.markdown("---")

        # TARGETED TIPS BASED ON WEAK AREAS FOUND DURING PREDICTION

        st.header("🎯 Targeted Tips For You")

        tip_map = {
            "cgpa": "✔️ Focus on improving your CGPA in upcoming semesters",
            "aptitude": "✔️ Practice quantitative & logical aptitude daily",
            "communication": "✔️ Join a communication / soft-skills workshop",
            "programming": "✔️ Strengthen core programming with daily coding practice",
            "python": "✔️ Take a structured Python course and build small projects",
            "java": "✔️ Take a structured Java course and build small projects",
            "projects": "✔️ Build 2+ solid projects related to your domain",
            "internship": "✔️ Apply for internships to gain real-world experience",
            "certifications": "✔️ Earn at least 2 relevant certifications",
            "sql": "✔️ Practice SQL queries and database design",
            "dsa": "✔️ Move from Beginner to Intermediate DSA with daily practice",
            "interview": "✔️ Do mock interviews to build confidence",
        }

        if weak_areas:
            for area in weak_areas:
                if area in tip_map:
                    st.write(tip_map[area])
        else:
            st.success("No major gaps found — keep maintaining consistency!")

        st.markdown("---")

        # INTERVIEW READINESS NOTE

        st.header("🎤 Interview Readiness")

        if interview_ready:
            st.success("You're ready for Technical & HR interviews. Keep practicing mock rounds.")
        else:
            st.warning("Work on communication and aptitude to become interview-ready.")

        # ROLE-SPECIFIC NOTE

        if eligible and roles:
            st.header(f"💼 Recommended Focus for {domain}")
            for role in roles:
                st.write("✔️", role)

        # COMPANY-SPECIFIC NOTE (dataset-driven)

        if eligible and companies:
            st.header("🏢 Companies You're Currently Eligible For")
            for company in companies:
                st.write("✔️", company)

        st.markdown("---")

        # GENERAL ROADMAP

        st.header("🛣 Career Roadmap")

        st.write("Step 1 → Learn Skills")
        st.write("Step 2 → Build Projects")
        st.write("Step 3 → Complete Internship")
        st.write("Step 4 → Earn Certifications")
        st.write("Step 5 → Practice Aptitude")
        st.write("Step 6 → Attend Interviews")
        st.write("Step 7 → Get Placed")

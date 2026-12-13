
import streamlit as st
from src.predict import predict_student_score

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Student AI | Performance Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= CUSTOM CSS =================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #10172A;
    --blue: #536DFE;
    --cyan: #22D3EE;
    --text: #172033;
    --muted: #8490A5;
    --surface: #FFFFFF;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F6FB;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10172A 0%, #172647 100%);
}

[data-testid="stSidebar"] * {
    color: #E8EEFF;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #A9B6D1;
}

[data-testid="stSidebar"] hr {
    border-color: #30405F;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: #1C2A47;
    padding: 10px 14px;
    border-radius: 10px;
    margin-bottom: 8px;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #111B35 0%, #253F83 60%, #315BCE 100%);
    padding: 36px 40px;
    border-radius: 22px;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(32, 59, 120, 0.16);
}

.hero:after {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    border-radius: 50%;
    background: rgba(34, 211, 238, 0.12);
    right: -50px;
    top: -100px;
}

.hero-tag {
    color: #A5F3FC;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
    margin: 12px 0;
}

.hero p {
    color: #D6E2FF;
    font-size: 15px;
    margin: 0;
    max-width: 650px;
}

/* SECTION TITLES */

.section-heading {
    font-size: 21px;
    font-weight: 800;
    color: #172033;
    margin: 10px 0 5px 0;
}

.section-caption {
    font-size: 13px;
    color: #8490A5;
    margin-bottom: 20px;
}

/* INFO CARDS */

.info-card {
    background: white;
    border: 1px solid #E8ECF4;
    border-radius: 16px;
    padding: 20px;
    min-height: 115px;
    box-shadow: 0 4px 15px rgba(24, 39, 75, 0.035);
}

.info-label {
    color: #8490A5;
    font-size: 12px;
    font-weight: 600;
}

.info-value {
    color: #172033;
    font-size: 23px;
    font-weight: 800;
    margin-top: 10px;
}

.info-icon {
    font-size: 20px;
}

/* FORM CONTAINER */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E7EBF3;
    border-radius: 18px;
    box-shadow: 0 5px 22px rgba(24, 39, 75, 0.035);
}

/* INPUTS */

[data-testid="stAppViewContainer"] label {
    color: #34415A !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}

[data-baseweb="input"] > div,
[data-baseweb="select"] > div {
    background: #F8FAFD !important;
    border: 1px solid #E1E7F0 !important;
    border-radius: 10px !important;
}

[data-baseweb="input"] input {
    color: #172033 !important;
}

[data-baseweb="select"] * {
    color: #172033 !important;
}

/* BUTTON */

.stFormSubmitButton button {
    background: linear-gradient(100deg, #536DFE, #287DEB);
    color: white !important;
    border: none;
    border-radius: 11px;
    min-height: 49px;
    font-size: 15px;
    font-weight: 700;
    transition: all .2s ease;
    box-shadow: 0 6px 16px rgba(83, 109, 254, .2);
}

.stFormSubmitButton button:hover {
    background: linear-gradient(100deg, #4059E8, #1768D7);
    transform: translateY(-2px);
}

/* RESULT */

.result-card {
    background: linear-gradient(120deg, #111B35, #253F83);
    padding: 30px;
    border-radius: 18px;
    text-align: center;
    margin-top: 24px;
    box-shadow: 0 10px 28px rgba(32, 59, 120, .15);
}

.result-label {
    color: #A5F3FC;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.result-score {
    color: white;
    font-size: 54px;
    font-weight: 800;
    margin: 12px 0;
}

.result-description {
    color: #D6E2FF;
    font-size: 13px;
}

.footer {
    color: #9AA5B8;
    text-align: center;
    font-size: 12px;
    padding-top: 35px;
}
</style>
""", unsafe_allow_html=True)


# ================= SIDEBAR =================

with st.sidebar:
    st.markdown("""
    <div style="padding: 12px 0 20px 0;">
        <div style="font-size:34px;">🎓</div>
        <div style="font-size:22px;font-weight:800;color:white;">
            STUDENT AI
        </div>
        <div style="font-size:11px;color:#91A5CA;letter-spacing:1px;">
            PERFORMANCE ANALYTICS
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "WORKSPACE",
        ["Dashboard", "About Project"],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("""
    <div style="padding-top:20px;">
        <div style="font-size:11px;color:#91A5CA;">
            BUILT WITH
        </div>
        <div style="font-size:14px;font-weight:600;margin-top:8px;">
            Python · Scikit-learn
        </div>
        <div style="font-size:12px;color:#91A5CA;margin-top:5px;">
            Machine Learning Application
        </div>
    </div>
    """, unsafe_allow_html=True)


# ================= HERO =================

st.markdown("""
<div class="hero">
    <div class="hero-tag">✦ Intelligent Academic Analytics</div>
    <h1>Student Performance Prediction</h1>
    <p>
        Transform academic data into meaningful insights.
        Estimate student performance with your Machine Learning model.
    </p>
</div>
""", unsafe_allow_html=True)


# ================= DASHBOARD =================

if page == "Dashboard":

    # INFO CARDS
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
            <div class="info-icon">📚</div>
            <div class="info-label">INPUT FEATURES</div>
            <div class="info-value">09 Features</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <div class="info-icon">🤖</div>
            <div class="info-label">PREDICTION MODEL</div>
            <div class="info-value">Linear Regression</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <div class="info-icon">🎯</div>
            <div class="info-label">SCORE RANGE</div>
            <div class="info-value">0 — 100</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Student Information</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-caption">Complete the fields below to generate an academic performance prediction.</div>',
        unsafe_allow_html=True
    )

    # INPUT FORM
    with st.container(border=True):

        with st.form("student_prediction_form"):

            st.markdown("#### 📖 Academic Performance")

            col1, col2 = st.columns(2)

            with col1:
                study_hours = st.number_input(
                    "Study Hours Per Day",
                    min_value=0.0,
                    max_value=24.0,
                    value=5.0,
                    step=0.5
                )

                attendance = st.number_input(
                    "Attendance Percentage",
                    min_value=0.0,
                    max_value=100.0,
                    value=90.0,
                    step=1.0
                )

                previous_score = st.number_input(
                    "Previous Exam Score",
                    min_value=0.0,
                    max_value=100.0,
                    value=75.0,
                    step=1.0
                )

                assignments = st.number_input(
                    "Assignments Completed (%)",
                    min_value=0.0,
                    max_value=100.0,
                    value=85.0,
                    step=1.0
                )

            with col2:
                sleep_hours = st.number_input(
                    "Sleep Hours Per Day",
                    min_value=0.0,
                    max_value=24.0,
                    value=7.0,
                    step=0.5
                )

                participation = st.number_input(
                    "Class Participation Score",
                    min_value=0.0,
                    max_value=10.0,
                    value=8.0,
                    step=0.5
                )

                extracurricular = st.number_input(
                    "Extracurricular Hours Per Week",
                    min_value=0.0,
                    max_value=168.0,
                    value=3.0,
                    step=1.0
                )

                internet = st.selectbox(
                    "Internet Access",
                    ["Yes", "No"]
                )

            st.divider()

            st.markdown("#### 🧠 Learning Preferences")

            study_method = st.selectbox(
                "Preferred Study Method",
                [
                    "Online videos",
                    "Self-study",
                    "Private tutor",
                    "Group study"
                ]
            )

            st.markdown("<br>", unsafe_allow_html=True)

            submitted = st.form_submit_button(
                "✦  Generate Prediction",
                use_container_width=True
            )

    # PREDICTION
    if submitted:

        student_data = {
            "study_hours_per_day": study_hours,
            "attendance_percentage": attendance,
            "previous_exam_score": previous_score,
            "assignments_completed_percentage": assignments,
            "sleep_hours_per_day": sleep_hours,
            "class_participation_score": participation,
            "extracurricular_hours_per_week": extracurricular,
            "internet_access": internet,
            "study_method": study_method
        }

        try:
            prediction = predict_student_score(student_data)

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">✦ PREDICTION RESULT</div>
                <div class="result-score">{prediction:.2f}<span style="font-size:22px;color:#A5F3FC;"> / 100</span></div>
                <div class="result-description">
                    Estimated Final Academic Score
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.progress(prediction / 100)

            st.caption(
                "This result is a model-based estimate, not a guaranteed exam score."
            )

        except ValueError as error:
            st.error(str(error))

        except Exception as error:
            st.error(f"An unexpected error occurred: {error}")


# ================= ABOUT PAGE =================

elif page == "About Project":

    st.markdown(
        '<div class="section-heading">About Student AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">Understanding the technology behind the prediction system.</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        st.markdown("### 🎓 Project Overview")
        st.write("""
        Student Performance Prediction is a Machine Learning application
        that estimates students' final academic scores based on academic
        and behavioral features.
        """)

        st.divider()

        st.markdown("### ⚙️ Machine Learning Model")
        st.write("""
        The current selected model is Linear Regression.
        It was selected based on the test-set comparison performed
        during model evaluation.
        """)

        st.divider()

        st.markdown("### 🛠️ Technologies")
        st.write("""
        - Python
        - Pandas
        - Scikit-learn
        - Streamlit
        - Matplotlib
        - Seaborn
        """)


# ================= FOOTER =================

st.markdown("""
<div class="footer">
    STUDENT AI · MACHINE LEARNING PROJECT · 2026
</div>
""", unsafe_allow_html=True)

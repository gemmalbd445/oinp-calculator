import streamlit as st

# Title
st.title("OINP Points Calculator Tool")

# Stream selection
stream = st.selectbox("Select OINP Stream", ["International Student Stream", "Foreign Worker Stream", "In-Demand Skills Stream"])

# Define scoring criteria for each stream
criteria = {
    "International Student Stream": {
        "Job Offer: NOC TEER Category": 10,
        "Job Offer: Broad Occupational Category": 10,
        "Job Offer: Wage": 10,
        "Work or Study Permit Status": 10,
        "Job Tenure with Employer": 3,
        "Earnings History": 3,
        "Highest Level of Education": 10,
        "Field of Study": 12,
        "Canadian Education Experience": 10,
        "Official Language Ability": 10,
        "Knowledge of Official Languages (EN/FR)": 10,
        "Location of Job Offer (Regionalization)": 10,
        "Location of Study (Regionalization)": 10
    },
    "Foreign Worker Stream": {
        "Job Offer: NOC TEER Category": 10,
        "Job Offer: Broad Occupational Category": 10,
        "Job Offer: Wage": 10,
        "Work Permit Status": 10,
        "Job Tenure with Employer": 3,
        "Earnings History": 3,
        "Canadian Work Experience": 10,
        "Official Language Ability": 10,
        "Knowledge of Official Languages (EN/FR)": 10,
        "Location of Job Offer (Regionalization)": 10
    },
    "In-Demand Skills Stream": {
        "Job Offer: NOC TEER Category": 10,
        "Job Offer: Wage": 10,
        "Work Permit Status": 10,
        "Job Tenure with Employer": 3,
        "Canadian Work Experience": 10,
        "Official Language Ability": 10,
        "Knowledge of Official Languages (EN/FR)": 10,
        "Location of Job Offer (Regionalization)": 10
    }
}

# Display sliders for selected stream
st.header(f"{stream} - Points Input")
total_score = 0
score_breakdown = {}

for factor, max_points in criteria[stream].items():
    score = st.slider(f"{factor}", 0, max_points, 0)
    score_breakdown[factor] = score
    total_score += score

# Display total score
st.subheader("Total Score")
st.write(f"🎯 Your total score for the {stream} is: **{total_score}**")

# Display detailed breakdown
with st.expander("📊 Detailed Score Breakdown"):
    for factor, score in score_breakdown.items():
        st.write(f"- {factor}: {score} / {criteria[stream][factor]}")
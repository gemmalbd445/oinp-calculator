import streamlit as st
import pandas as pd

# Sidebar: Client Information Form
st.sidebar.header("Client Information")
client_name = st.sidebar.text_input("Full Name")
client_email = st.sidebar.text_input("Email Address")
assessment_date = st.sidebar.date_input("Date of Assessment")
client_notes = st.sidebar.text_area("Notes or Reference ID")

# Display client information at the top
st.title("OINP Points Calculator Tool")
st.subheader("Client Information")
st.write(f"**Name:** {client_name}")
st.write(f"**Email:** {client_email}")
st.write(f"**Assessment Date:** {assessment_date}")
if client_notes:
    st.write(f"**Notes:** {client_notes}")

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

# Prepare data for export
client_data = {
    "Name": client_name,
    "Email": client_email,
    "Assessment Date": assessment_date,
    "Notes": client_notes,
    "Stream": stream,
    "Total Score": total_score
}
client_data.update(score_breakdown)

df = pd.DataFrame([client_data])

# Save & Download button
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Save & Download CSV",
    data=csv,
    file_name=f"{client_name.replace(' ', '_')}_OINP_Assessment.csv",
    mime='text/csv'
)
ems():
        st.write(f"- {factor}: {score} / {criteria[stream][factor]}")

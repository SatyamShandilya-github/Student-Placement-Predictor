import streamlit as st
import pickle
import pandas as pd

model = pickle.load(
    open("placement_model.pkl", "rb")
)

st.title("🎓 Student Placement Predictor")

st.write("Enter student details below")

age = st.number_input("Age", min_value=18, max_value=35)

cgpa = st.number_input(
    "CGPA",
    min_value=0.0,
    max_value=10.0
)

internships = st.number_input(
    "Internships",
    min_value=0
)

projects = st.number_input(
    "Projects",
    min_value=0
)

coding_skills = st.number_input(
    "Coding Skills",
    min_value=0,
    max_value=10
)

communication_skills = st.number_input(
    "Communication Skills",
    min_value=0,
    max_value=10
)

aptitude_score = st.number_input(
    "Aptitude Test Score",
    min_value=0,
    max_value=100
)

soft_skills = st.number_input(
    "Soft Skills Rating",
    min_value=0,
    max_value=10
)

certifications = st.number_input(
    "Certifications",
    min_value=0
)

backlogs = st.number_input(
    "Backlogs",
    min_value=0
)

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

degree = st.selectbox(
    "Degree",
    ["B.Tech", "BCA", "MCA", "B.Sc"]
)

branch = st.selectbox(
    "Branch",
    ["Civil", "CSE", "ECE", "IT", "ME"]
)

if st.button("Predict Placement"):

    gender_male = 1 if gender == "Male" else 0

    degree_btech = 1 if degree == "B.Tech" else 0
    degree_bca = 1 if degree == "BCA" else 0
    degree_mca = 1 if degree == "MCA" else 0

    branch_civil = 1 if branch == "Civil" else 0
    branch_ece = 1 if branch == "ECE" else 0
    branch_it = 1 if branch == "IT" else 0
    branch_me = 1 if branch == "ME" else 0

    input_data = pd.DataFrame([[
        age,
        cgpa,
        internships,
        projects,
        coding_skills,
        communication_skills,
        aptitude_score,
        soft_skills,
        certifications,
        backlogs,
        gender_male,
        degree_btech,
        degree_bca,
        degree_mca,
        branch_civil,
        branch_ece,
        branch_it,
        branch_me
    ]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("🎉 Likely To Be Placed")
    else:
        st.error("❌ Likely Not To Be Placed")
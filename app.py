import streamlit as st
import pandas as pd

st.set_page_config(page_title="GPA & CGPA Calculator", page_icon="🎓", layout="centered")
st.title("🎓 Smart GPA & CGPA Calculator")

st.markdown("This app helps you calculate your **Current Semester GPA** and **Updated CGPA** easily!")

# Step 1: Previous semester data
st.subheader("Step 1️⃣: Enter Previous Semesters Information")

num_prev = st.number_input("Enter number of previous semesters:", min_value=0, max_value=12, step=1)

prev_cgpas = []
if num_prev > 0:
    st.info("Enter CGPA for each previous semester:")
    for i in range(num_prev):
        cgpa = st.number_input(f"CGPA of Semester {i+1}:", min_value=0.0, max_value=4.0, step=0.01, key=f"cgpa_{i}")
        prev_cgpas.append(cgpa)

# Step 2: Current semester subjects and marks
st.subheader("Step 2️⃣: Enter Current Semester Marks & Credit Hours")

num_subjects = st.number_input("Enter number of subjects this semester:", min_value=1, max_value=12, step=1)

subjects = []
marks = []
grades = []
grade_points = []
credits = []
gpa_contrib = []

def calculate_grade_point(mark):
    if mark >= 85:
        return "A+", 4.0
    elif mark >= 80:
        return "A", 3.7
    elif mark >= 75:
        return "B+", 3.3
    elif mark >= 70:
        return "B", 3.0
    elif mark >= 65:
        return "C+", 2.7
    elif mark >= 60:
        return "C", 2.3
    elif mark >= 55:
        return "D+", 2.0
    elif mark >= 50:
        return "D", 1.7
    else:
        return "F", 0.0

for i in range(int(num_subjects)):
    subject = st.text_input(f"Subject {i+1} Name:", key=f"subject_{i}")
    mark = st.number_input(f"Marks for {subject or f'Subject {i+1}'}:", min_value=0, max_value=100, key=f"mark_{i}")
    credit = st.number_input(f"Credit Hours for {subject or f'Subject {i+1}'}:", min_value=1, max_value=4, step=1, key=f"credit_{i}")
    if mark:
        grade, point = calculate_grade_point(mark)
        subjects.append(subject)
        marks.append(mark)
        grades.append(grade)
        grade_points.append(point)
        credits.append(credit)
        gpa_contrib.append(point * credit)

# Step 3: Calculate and show results
if st.button("🎯 Calculate Results"):
    if subjects:
        df = pd.DataFrame({
            "Subject": subjects,
            "Marks": marks,
            "Grade": grades,
            "Grade Point": grade_points,
            "Credit Hours": credits,
            "Subject GPA Contribution": [round(c, 2) for c in gpa_contrib]
        })
        st.subheader("📘 Current Semester Result")
        st.dataframe(df, use_container_width=True)

        total_credits = sum(credits)
        gpa = sum(gpa_contrib) / total_credits
        st.success(f"🎯 Your GPA for this semester is: **{gpa:.2f}**")

        # Calculate CGPA
        if num_prev > 0 and all(c > 0 for c in prev_cgpas):
            total_prev = sum(prev_cgpas)
            cgpa = (total_prev + gpa) / (num_prev + 1)
            st.info(f"📊 Your Updated CGPA after {num_prev + 1} semesters is: **{cgpa:.2f}**")
        else:
            st.info(f"📊 Your CGPA is same as current GPA: **{gpa:.2f}**")
    else:
        st.warning("⚠️ Please enter at least one subject and marks to calculate GPA!")

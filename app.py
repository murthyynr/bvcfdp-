import streamlit as st

st.header("Student Grade Calculator")

num_subjects = st.number_input("Number of subjects", min_value=1, max_value=10, value=1, step=1)

marks = []
for i in range(int(num_subjects)):
    mark = st.number_input(f"Marks for subject {i+1}", min_value=0, max_value=100, key=f"mark_{i}")
    marks.append(mark)

if st.button("Calculate"):
    total = sum(marks)
    percentage = total / num_subjects
    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"
    st.write(f"Total Marks: {total}")
    st.write(f"Percentage: {percentage:.2f}%")
    st.write(f"Grade: {grade}")
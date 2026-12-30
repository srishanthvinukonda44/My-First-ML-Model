import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

FEATURES = ["CGPA", "Skills", "Projects", "Internships", "Certifications", "DSA_Score"]

st.set_page_config(page_title="Student Placement Predictor", page_icon="🎓")


@st.cache_resource
def train_model():
    # Same data split and settings as First_ML.ipynb
    df = pd.read_csv("students.csv")
    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES], df["Placed"], test_size=0.2, random_state=42
    )
    model = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
    return model, model.score(X_test, y_test), len(X_test)


model, accuracy, test_count = train_model()

st.title("Student Placement Predictor")
st.write("Enter a student’s details to see what the model predicts.")

with st.form("student"):
    left, right = st.columns(2)
    values = {
        "CGPA": left.number_input("CGPA", 0.0, 10.0, 7.5, 0.1),
        "Skills": right.slider("Skills (0 to 10)", 0, 10, 5),
        "Projects": left.number_input("Projects", 0, 20, 2),
        "Internships": right.number_input("Internships", 0, 10, 0),
        "Certifications": left.number_input("Certifications", 0, 20, 2),
        "DSA_Score": right.slider("DSA score (0 to 100)", 0, 100, 60),
    }
    submitted = st.form_submit_button("Predict placement")

if submitted:
    if model.predict(pd.DataFrame([values]))[0] == 1:
        st.success("Prediction: Placed ✅")
    else:
        st.error("Prediction: Not placed ❌")

st.caption(
    f"Learning project trained on 30 sample records. It got {accuracy:.0%} of "
    f"{test_count} test students right. Do not use it for real decisions."
)


import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from pathlib import Path

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="👥",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "processed" / "hr_employee_attrition_cleaned.csv"
MODEL_FILE = BASE_DIR / "reports" / "best_attrition_model.pkl"

# -----------------------------
# LOAD DATA AND MODEL
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

@st.cache_resource
def load_model():
    saved_data = joblib.load(MODEL_FILE)
    return saved_data["model"], saved_data["threshold"]

df = load_data()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("👥 HR Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Workforce Overview",
        "Employee Demographics",
        "Job Role & Satisfaction",
        "Employee Attrition Analysis",
        "Compensation & Tenure",
        "Employee Attrition Prediction"
    ]
)

st.title("HR Analytics: Employee Attrition Analysis")
st.caption("Workforce Insights | Employee Retention | HR Decision Support")

# -----------------------------
# WORKFORCE OVERVIEW
# -----------------------------
if page == "Workforce Overview":

    st.header("Workforce Overview")

    total_employees = len(df)
    attrition_count = (df["Attrition"] == "Yes").sum()
    active_employees = (df["Attrition"] == "No").sum()
    attrition_rate = attrition_count / total_employees * 100

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Employees", f"{total_employees:,}")
    c2.metric("Active Employees", f"{active_employees:,}")
    c3.metric("Employees Left", f"{attrition_count:,}")
    c4.metric("Attrition Rate", f"{attrition_rate:.2f}%")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        churn_data = df["Attrition"].value_counts().reset_index()
        churn_data.columns = ["Attrition", "Employees"]

        fig = px.pie(
            churn_data,
            names="Attrition",
            values="Employees",
            hole=0.45,
            title="Employee Attrition Distribution"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        dept_data = (
            df.groupby(["Department", "Attrition"])
            .size()
            .reset_index(name="Employees")
        )

        fig = px.bar(
            dept_data,
            x="Department",
            y="Employees",
            color="Attrition",
            barmode="group",
            title="Department-wise Employee Attrition"
        )
        st.plotly_chart(fig, width="stretch")

# -----------------------------
# EMPLOYEE DEMOGRAPHICS
# -----------------------------
elif page == "Employee Demographics":

    st.header("Employee Demographics")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df, x="Gender", color="Attrition",
            barmode="group", title="Gender-wise Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.histogram(
            df, x="Age", color="Attrition",
            nbins=20, title="Age Distribution by Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df, x="MaritalStatus", color="Attrition",
            barmode="group", title="Attrition by Marital Status"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.histogram(
            df, x="Education", color="Attrition",
            barmode="group", title="Attrition by Education Level"
        )
        st.plotly_chart(fig, width="stretch")

# -----------------------------
# JOB ROLE & SATISFACTION
# -----------------------------
elif page == "Job Role & Satisfaction":

    st.header("Job Role & Satisfaction Analysis")

    col1, col2 = st.columns(2)

    with col1:
        role_data = (
            df.groupby(["JobRole", "Attrition"])
            .size()
            .reset_index(name="Employees")
        )

        fig = px.bar(
            role_data, x="JobRole", y="Employees",
            color="Attrition", barmode="group",
            title="Job Role-wise Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        satisfaction_data = (
            df.groupby("Attrition")["JobSatisfaction"]
            .mean().reset_index()
        )

        fig = px.bar(
            satisfaction_data, x="Attrition",
            y="JobSatisfaction", color="Attrition",
            title="Average Job Satisfaction by Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df, x="EnvironmentSatisfaction",
            color="Attrition", barmode="group",
            title="Environment Satisfaction"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.histogram(
            df, x="WorkLifeBalance",
            color="Attrition", barmode="group",
            title="Work-Life Balance"
        )
        st.plotly_chart(fig, width="stretch")

# -----------------------------
# EMPLOYEE ATTRITION ANALYSIS
# -----------------------------
elif page == "Employee Attrition Analysis":

    st.header("Employee Attrition Analysis")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df, x="Department", color="Attrition",
            barmode="group", title="Department-wise Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.histogram(
            df, x="OverTime", color="Attrition",
            barmode="group", title="Overtime and Employee Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df, x="BusinessTravel", color="Attrition",
            barmode="group", title="Business Travel and Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.box(
            df, x="Attrition", y="YearsAtCompany",
            color="Attrition", title="Years at Company by Attrition"
        )
        st.plotly_chart(fig, width="stretch")

# -----------------------------
# COMPENSATION & TENURE
# -----------------------------
elif page == "Compensation & Tenure":

    st.header("Compensation & Employee Tenure")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.box(
            df, x="Attrition", y="MonthlyIncome",
            color="Attrition", title="Monthly Income by Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.box(
            df, x="Attrition", y="YearsAtCompany",
            color="Attrition", title="Employee Tenure by Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df, x="JobLevel", color="Attrition",
            barmode="group", title="Job Level and Attrition"
        )
        st.plotly_chart(fig, width="stretch")

    with col2:
        fig = px.scatter(
            df, x="MonthlyIncome", y="YearsAtCompany",
            color="Attrition", title="Income vs Years at Company"
        )
        st.plotly_chart(fig, width="stretch")

# -----------------------------
# EMPLOYEE ATTRITION PREDICTION
# -----------------------------
elif page == "Employee Attrition Prediction":

    st.header("Employee Attrition Prediction")

    st.write(
        "Enter employee details to estimate attrition probability "
        "using the trained Logistic Regression model."
    )

    try:
        model, prediction_threshold = load_model()

        feature_columns = [
            column for column in df.columns
            if column not in ["Attrition", "EmployeeNumber"]
        ]

        with st.form("employee_prediction_form"):

            st.subheader("Employee Information")

            user_input = {}
            col1, col2 = st.columns(2)

            for index, column in enumerate(feature_columns):

                target_col = col1 if index % 2 == 0 else col2

                with target_col:

                    if pd.api.types.is_numeric_dtype(df[column]):

                        min_value = float(df[column].min())
                        max_value = float(df[column].max())
                        default_value = float(df[column].median())

                        user_input[column] = st.number_input(
                            column,
                            min_value=min_value,
                            max_value=max_value,
                            value=default_value
                        )

                    else:
                        options = sorted(
                            df[column].dropna().astype(str).unique().tolist()
                        )

                        user_input[column] = st.selectbox(
                            column,
                            options
                        )

            submitted = st.form_submit_button(
                "Predict Employee Attrition",
                type="primary"
            )

        if submitted:

            input_df = pd.DataFrame(
                [user_input],
                columns=feature_columns
            )

            probability = model.predict_proba(input_df)[0][1]
            prediction = int(probability >= prediction_threshold)

            st.divider()
            st.subheader("Prediction Result")

            col1, col2 = st.columns(2)

            with col1:
                if prediction == 1:
                    st.error("Model predicts: Employee may leave")
                else:
                    st.success("Model predicts: Employee may stay")

            with col2:
                st.metric(
                    "Attrition Probability",
                    f"{probability * 100:.2f}%"
                )

            if probability < 0.30:
                st.success("Low predicted attrition risk")
            elif probability < 0.60:
                st.warning("Medium predicted attrition risk")
            else:
                st.error("High predicted attrition risk")

            st.caption(
                "This is an experimental model estimate, not a "
                "confirmed prediction of an employee's future decision."
            )

    except FileNotFoundError:
        st.error("Saved model not found. Check reports/best_attrition_model.pkl.")

    except Exception as error:
        st.error(f"Prediction error: {error}")

# -----------------------------
# FOOTER
# -----------------------------
st.sidebar.divider()
st.sidebar.caption("Built with Python, Pandas, Plotly & Streamlit")

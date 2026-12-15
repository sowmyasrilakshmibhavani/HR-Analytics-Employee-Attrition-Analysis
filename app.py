import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib
from pathlib import Path

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="HR Analytics | Employee Attrition",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "processed" / "hr_employee_attrition_cleaned.csv"
MODEL_FILE = BASE_DIR / "reports" / "best_attrition_model.pkl"

# =========================================================
# THEME / CUSTOM CSS
# =========================================================
PINK = "#D94B70"
DARK_PINK = "#B83259"
PALE_PINK = "#FCE8EE"
NAVY = "#252B45"
MUTED = "#7B8190"
GREEN = "#269B75"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    .stApp {{
        background: #F7F8FA;
        color: #252B45;
    }}
    [data-testid="stHeader"] {{
        background: rgba(247,248,250,0.95);
    }}
    [data-testid="stToolbar"] {{ right: 1rem; }}
    .block-container {{
        padding-top: 1.3rem;
        padding-bottom: 2.5rem;
        max-width: 1500px;
    }}
    .topbar {{
        background: #FFFFFF;
        border: 1px solid #ECEEF2;
        border-radius: 15px;
        padding: 15px 22px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 18px;
        box-shadow: 0 3px 14px rgba(35,42,68,0.04);
    }}
    .brand {{
        font-size: 19px;
        font-weight: 800;
        color: {NAVY};
        letter-spacing: -0.4px;
    }}
    .brand span {{ color: {PINK}; }}
    .top-note {{
        color: {MUTED};
        font-size: 12px;
        font-weight: 600;
    }}
    .page-title {{
        font-size: 30px;
        line-height: 1.2;
        font-weight: 800;
        color: {NAVY};
        margin: 8px 0 4px 0;
        letter-spacing: -0.8px;
    }}
    .page-subtitle {{
        color: {MUTED};
        font-size: 13px;
        margin-bottom: 18px;
    }}
    .section-title {{
        color: {NAVY};
        font-size: 17px;
        font-weight: 750;
        margin: 16px 0 10px 0;
    }}
    .kpi-card {{
        background: #FFFFFF;
        border: 1px solid #ECEEF2;
        border-radius: 14px;
        padding: 17px 18px 15px 18px;
        min-height: 116px;
        box-shadow: 0 3px 14px rgba(35,42,68,0.035);
    }}
    .kpi-label {{
        color: {MUTED};
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 10px;
    }}
    .kpi-value {{
        color: {NAVY};
        font-size: 29px;
        font-weight: 800;
        letter-spacing: -0.8px;
    }}
    .kpi-accent {{
        width: 34px;
        height: 4px;
        border-radius: 5px;
        background: {PINK};
        margin-top: 11px;
    }}
    div[data-testid="stPlotlyChart"] {{
        background: #FFFFFF;
        border: 1px solid #ECEEF2;
        border-radius: 14px;
        padding: 8px 8px 0 8px;
        box-shadow: 0 3px 14px rgba(35,42,68,0.025);
    }}
    div[data-testid="stForm"] {{
        background: #FFFFFF;
        border: 1px solid #ECEEF2;
        border-radius: 14px;
        padding: 18px;
    }}
    .stButton > button, .stFormSubmitButton > button {{
        background: {PINK};
        color: white;
        border: 0;
        border-radius: 9px;
        font-weight: 700;
    }}
    .stButton > button:hover, .stFormSubmitButton > button:hover {{
        background: {DARK_PINK};
        color: white;
        border: 0;
    }}
    div[data-testid="stRadio"] > div {{
        gap: 8px;
    }}
    div[data-testid="stRadio"] label {{
        background: #FFFFFF;
        border: 1px solid #E9EAF0;
        border-radius: 9px;
        padding: 7px 12px;
        font-size: 12px;
        font-weight: 600;
    }}
    div[data-testid="stSelectbox"] label,
    div[data-testid="stMultiSelect"] label {{
        color: {NAVY};
        font-weight: 650;
        font-size: 12px;
    }}
    hr {{
        border-color: #E9EAF0;
    }}
    footer {{ visibility: hidden; }}
    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# LOAD DATA AND MODEL
# =========================================================
@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

@st.cache_resource
def load_model():
    saved_data = joblib.load(MODEL_FILE)
    return saved_data["model"], saved_data["threshold"]

try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load the employee dataset: {error}")
    st.stop()

# =========================================================
# HELPERS
# =========================================================
def add_dashboard_header():
    st.markdown(
        f"""
        <div class="topbar">
            <div class="brand">👥 Human Resource <span>Analytics</span></div>
            <div class="top-note">WORKFORCE INTELLIGENCE&nbsp;&nbsp; • &nbsp;&nbsp;EMPLOYEE RETENTION</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def add_page_heading(title, subtitle="Workforce insights | Employee retention | HR decision support"):
    st.markdown(f'<div class="page-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-subtitle">{subtitle}</div>', unsafe_allow_html=True)

def metric_card(label, value):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-accent"></div>
        </div>
        """,
        unsafe_allow_html=True
    )

def style_fig(fig, height=330):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=18, r=18, t=55, b=25),
        title=dict(font=dict(size=14, color=NAVY), x=0.03, xanchor="left"),
        font=dict(family="Inter, sans-serif", color=NAVY, size=11),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=10)
        ),
        paper_bgcolor="white",
        plot_bgcolor="white"
    )
    fig.update_xaxes(showgrid=False, linecolor="#E9EAF0")
    fig.update_yaxes(gridcolor="#F0F1F4", zeroline=False)
    return fig

def show_chart(fig, height=330):
    st.plotly_chart(style_fig(fig, height), use_container_width=True)

def count_by_category(data, column):
    return (
        data.groupby([column, "Attrition"])
        .size()
        .reset_index(name="Employees")
    )

# =========================================================
# TOP HEADER AND NAVIGATION
# =========================================================
add_dashboard_header()

pages = [
    "Workforce Overview",
    "Employee Demographics",
    "Job Role & Satisfaction",
    "Employee Attrition Analysis",
    "Compensation & Tenure",
    "Employee Attrition Prediction"
]

page = st.radio(
    "Dashboard navigation",
    pages,
    horizontal=True,
    label_visibility="collapsed"
)

# =========================================================
# GLOBAL FILTERS
# =========================================================
st.markdown('<div class="section-title">Dashboard Filters</div>', unsafe_allow_html=True)

filter_cols = st.columns(4)
filtered_df = df.copy()

filter_options = [
    ("Department", "Department"),
    ("Gender", "Gender"),
    ("Job Role", "JobRole"),
    ("Attrition", "Attrition")
]

for container, (label, column) in zip(filter_cols, filter_options):
    if column in df.columns:
        values = sorted(df[column].dropna().astype(str).unique().tolist())
        selected = container.multiselect(
            label,
            values,
            default=values,
            key=f"filter_{column}"
        )
        if selected:
            filtered_df = filtered_df[filtered_df[column].astype(str).isin(selected)]
        else:
            filtered_df = filtered_df.iloc[0:0]

st.caption(f"Showing {len(filtered_df):,} of {len(df):,} employees based on selected filters.")
st.divider()

# =========================================================
# WORKFORCE OVERVIEW
# =========================================================
if page == "Workforce Overview":
    add_page_heading("Human Resource Attrition Dashboard")

    total_employees = len(filtered_df)
    attrition_count = (filtered_df["Attrition"] == "Yes").sum()
    active_employees = (filtered_df["Attrition"] == "No").sum()
    attrition_rate = (attrition_count / total_employees * 100) if total_employees else 0

    st.markdown('<div class="section-title">Workforce at a Glance</div>', unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        metric_card("TOTAL EMPLOYEES", f"{total_employees:,}")
    with k2:
        metric_card("TOTAL ATTRITION", f"{attrition_count:,}")
    with k3:
        metric_card("ACTIVE EMPLOYEES", f"{active_employees:,}")
    with k4:
        metric_card("ATTRITION RATE", f"{attrition_rate:.2f}%")

    st.markdown('<div class="section-title">Employee Attrition Overview</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        churn_data = filtered_df["Attrition"].value_counts().reindex(["No", "Yes"], fill_value=0).reset_index()
        churn_data.columns = ["Attrition", "Employees"]
        fig = px.pie(
            churn_data,
            names="Attrition",
            values="Employees",
            hole=0.58,
            title="Employee Attrition Distribution",
            color="Attrition",
            color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")
        show_chart(fig)

    with col2:
        if "Department" in filtered_df.columns:
            dept_data = count_by_category(filtered_df, "Department")
            fig = px.bar(
                dept_data,
                x="Department",
                y="Employees",
                color="Attrition",
                barmode="group",
                title="Department-wise Employee Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

    col3, col4 = st.columns(2)
    with col3:
        if "OverTime" in filtered_df.columns:
            overtime_data = count_by_category(filtered_df, "OverTime")
            fig = px.bar(
                overtime_data, x="OverTime", y="Employees",
                color="Attrition", barmode="group",
                title="Overtime and Employee Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col4:
        if "Age" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="Age", color="Attrition",
                nbins=18, barmode="overlay", opacity=0.78,
                title="Age Distribution by Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

# =========================================================
# EMPLOYEE DEMOGRAPHICS
# =========================================================
elif page == "Employee Demographics":
    add_page_heading("Employee Demographics", "Understand workforce composition and demographic patterns.")

    col1, col2 = st.columns(2)
    with col1:
        if "Gender" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="Gender", color="Attrition",
                barmode="group", title="Gender-wise Employee Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if "Age" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="Age", color="Attrition",
                nbins=20, barmode="overlay", opacity=0.78,
                title="Age Distribution by Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

    col1, col2 = st.columns(2)
    with col1:
        if "MaritalStatus" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="MaritalStatus", color="Attrition",
                barmode="group", title="Attrition by Marital Status",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if "Education" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="Education", color="Attrition",
                barmode="group", title="Attrition by Education Level",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

# =========================================================
# JOB ROLE & SATISFACTION
# =========================================================
elif page == "Job Role & Satisfaction":
    add_page_heading("Job Role & Satisfaction", "Explore job roles, workplace experience and employee satisfaction.")

    col1, col2 = st.columns(2)
    with col1:
        if "JobRole" in filtered_df.columns:
            role_data = count_by_category(filtered_df, "JobRole")
            fig = px.bar(
                role_data, x="JobRole", y="Employees",
                color="Attrition", barmode="group",
                title="Job Role-wise Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if "JobSatisfaction" in filtered_df.columns:
            satisfaction_data = filtered_df.groupby("Attrition")["JobSatisfaction"].mean().reset_index()
            fig = px.bar(
                satisfaction_data, x="Attrition", y="JobSatisfaction",
                color="Attrition", title="Average Job Satisfaction by Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

    col1, col2 = st.columns(2)
    with col1:
        if "EnvironmentSatisfaction" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="EnvironmentSatisfaction",
                color="Attrition", barmode="group",
                title="Environment Satisfaction",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if "WorkLifeBalance" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="WorkLifeBalance",
                color="Attrition", barmode="group",
                title="Work-Life Balance and Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

# =========================================================
# EMPLOYEE ATTRITION ANALYSIS
# =========================================================
elif page == "Employee Attrition Analysis":
    add_page_heading("Employee Attrition Analysis", "Identify workplace factors associated with employees leaving.")

    col1, col2 = st.columns(2)
    with col1:
        if "Department" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="Department", color="Attrition",
                barmode="group", title="Department-wise Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if "OverTime" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="OverTime", color="Attrition",
                barmode="group", title="Overtime and Employee Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

    col1, col2 = st.columns(2)
    with col1:
        if "BusinessTravel" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="BusinessTravel", color="Attrition",
                barmode="group", title="Business Travel and Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if "YearsAtCompany" in filtered_df.columns:
            fig = px.box(
                filtered_df, x="Attrition", y="YearsAtCompany",
                color="Attrition", title="Years at Company by Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

# =========================================================
# COMPENSATION & TENURE
# =========================================================
elif page == "Compensation & Tenure":
    add_page_heading("Compensation & Employee Tenure", "Examine compensation, seniority and employee retention patterns.")

    col1, col2 = st.columns(2)
    with col1:
        if "MonthlyIncome" in filtered_df.columns:
            fig = px.box(
                filtered_df, x="Attrition", y="MonthlyIncome",
                color="Attrition", title="Monthly Income by Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if "YearsAtCompany" in filtered_df.columns:
            fig = px.box(
                filtered_df, x="Attrition", y="YearsAtCompany",
                color="Attrition", title="Employee Tenure by Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)

    col1, col2 = st.columns(2)
    with col1:
        if "JobLevel" in filtered_df.columns:
            fig = px.histogram(
                filtered_df, x="JobLevel", color="Attrition",
                barmode="group", title="Job Level and Attrition",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK}
            )
            show_chart(fig)
    with col2:
        if {"MonthlyIncome", "YearsAtCompany"}.issubset(filtered_df.columns):
            fig = px.scatter(
                filtered_df, x="MonthlyIncome", y="YearsAtCompany",
                color="Attrition", title="Income vs Years at Company",
                color_discrete_map={"No": "#E8A0B3", "Yes": PINK},
                opacity=0.75
            )
            show_chart(fig)

# =========================================================
# EMPLOYEE ATTRITION PREDICTION
# =========================================================
elif page == "Employee Attrition Prediction":
    add_page_heading("Employee Attrition Prediction", "Estimate employee attrition risk using the trained machine learning model.")

    st.info(
        "Enter employee information below. The model estimates attrition probability "
        "based on the employee attributes used during training."
    )

    try:
        model, prediction_threshold = load_model()

        feature_columns = [
            column for column in df.columns
            if column not in ["Attrition", "EmployeeNumber"]
        ]

        with st.form("employee_prediction_form"):
            st.markdown("### Employee Information")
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
                        options = sorted(df[column].dropna().astype(str).unique().tolist())
                        if options:
                            user_input[column] = st.selectbox(column, options)

            submitted = st.form_submit_button(
                "Predict Employee Attrition",
                type="primary",
                use_container_width=True
            )

        if submitted:
            input_df = pd.DataFrame([user_input], columns=feature_columns)
            probability = model.predict_proba(input_df)[0][1]
            prediction = int(probability >= prediction_threshold)

            st.markdown("### Prediction Result")
            result_col, probability_col = st.columns(2)

            with result_col:
                if prediction == 1:
                    st.error("Model predicts: Employee may leave")
                else:
                    st.success("Model predicts: Employee may stay")

            with probability_col:
                metric_card("ATTRITION PROBABILITY", f"{probability * 100:.2f}%")

            if probability < 0.30:
                st.success("Low predicted attrition risk")
            elif probability < 0.60:
                st.warning("Medium predicted attrition risk")
            else:
                st.error("High predicted attrition risk")

            st.caption(
                "This is an experimental model estimate, not a confirmed prediction "
                "of an employee's future decision."
            )

    except FileNotFoundError:
        st.error("Saved model not found. Check reports/best_attrition_model.pkl.")
    except Exception as error:
        st.error(f"Prediction error: {error}")

# =========================================================
# FOOTER
# =========================================================
st.divider()
st.markdown(
    "<div style='text-align:center;color:#9298A5;font-size:11px;'>"
    "HR Analytics & Employee Attrition Analysis&nbsp; • &nbsp;"
    "Built with Python, Pandas, Plotly, Machine Learning & Streamlit"
    "</div>",
    unsafe_allow_html=True
)

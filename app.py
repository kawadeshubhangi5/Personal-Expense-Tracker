import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# PAGE SETTINGS
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #101C2E !important;
    color: #FFFFFF;
}

/* MAIN HEADINGS */
h1, h2, h3 {
    color: #F59E0B !important;
}

/* HEADER */
.main-title {
    color: #F59E0B !important;
    font-size: 34px;
    font-weight: bold;
}

.subtitle {
    color: #FFFFFF !important;
    font-size: 15px;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background-color: #172840 !important;
}

/* SIDEBAR LABELS */
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* SUMMARY CARDS */
div[data-testid="stMetric"] {
    background-color: #243A55 !important;
    border: 2px solid #F59E0B !important;
    padding: 20px !important;
    border-radius: 12px !important;
    min-height: 115px;
}

/* CLEAR SUMMARY CARD NAMES */
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricLabel"] label {
    color: #FFD166 !important;
    -webkit-text-fill-color: #FFD166 !important;
    font-size: 17px !important;
    font-weight: 900 !important;
    opacity: 1 !important;
    visibility: visible !important;
    text-shadow: none !important;
}

/* CARD AMOUNTS */
div[data-testid="stMetricValue"] {
    color: #FFB020 !important;
    font-size: 25px !important;
    font-weight: bold !important;
}

/* CARD DELTA */
div[data-testid="stMetricDelta"] {
    color: #FFFFFF !important;
}

/* TEXT INPUT */
div[data-testid="stTextInput"] input {
    background-color: #FFFFFF !important;
    color: #142238 !important;
    -webkit-text-fill-color: #142238 !important;
    border: 1px solid #F59E0B !important;
    border-radius: 7px !important;
}

/* NUMBER INPUT */
div[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #142238 !important;
    -webkit-text-fill-color: #142238 !important;
    border: 1px solid #F59E0B !important;
    border-radius: 7px !important;
}

/* PLUS MINUS BUTTONS */
div[data-testid="stNumberInput"] button {
    background-color: #F59E0B !important;
    color: #142238 !important;
    border: 1px solid #F59E0B !important;
}

div[data-testid="stNumberInput"] button svg {
    color: #142238 !important;
    fill: #142238 !important;
}

/* DATE INPUT */
div[data-testid="stDateInput"] input {
    background-color: #FFFFFF !important;
    color: #142238 !important;
    -webkit-text-fill-color: #142238 !important;
    color-scheme: light !important;
    font-weight: bold !important;
    border: 2px solid #F59E0B !important;
    border-radius: 7px !important;
    opacity: 1 !important;
}

/* DATE CALENDAR BUTTON */
div[data-testid="stDateInput"] button {
    background-color: #F59E0B !important;
    color: #142238 !important;
}

div[data-testid="stDateInput"] button svg {
    color: #142238 !important;
    fill: #142238 !important;
}

/* DATE CALENDAR POPUP */
div[data-baseweb="calendar"] {
    background-color: #FFFFFF !important;
    color-scheme: light !important;
}

div[data-baseweb="calendar"] * {
    color: #142238 !important;
}

/* CATEGORY SELECTBOX */
div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border: 1px solid #F59E0B !important;
    border-radius: 7px !important;
}

/* SELECTED CATEGORY TEXT */
div[data-testid="stSelectbox"] div[data-baseweb="select"] input,
div[data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #142238 !important;
    -webkit-text-fill-color: #142238 !important;
}

/* CATEGORY ARROW */
div[data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    color: #142238 !important;
    fill: #142238 !important;
}

/* DROPDOWN OPTIONS */
div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="popover"] li {
    background-color: #FFFFFF !important;
    color: #142238 !important;
}

div[data-baseweb="popover"] li * {
    color: #142238 !important;
    -webkit-text-fill-color: #142238 !important;
}

/* BUTTONS */
.stFormSubmitButton button,
.stButton button {
    background-color: #F59E0B !important;
    color: #142238 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: bold !important;
}

/* BUTTON HOVER */
.stFormSubmitButton button:hover,
.stButton button:hover {
    background-color: #D97706 !important;
    color: #FFFFFF !important;
}

/* DATAFRAME */
div[data-testid="stDataFrame"] {
    border: 1px solid #F59E0B !important;
    border-radius: 10px !important;
}

/* CUSTOM METRIC CARDS */
.custom-metric-card {
    background: #243A55;
    border: 2px solid #F59E0B;
    border-radius: 12px;
    padding: 20px;
    min-height: 115px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    margin-bottom: 12px;
}

.custom-metric-label {
    color: #FFD166 !important;
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 12px;
}

.custom-metric-value {
    color: #FFB020 !important;
    font-size: 25px;
    font-weight: bold;
}

/* EXPENSE TABLE */

/* FOOTER */
.footer {
    text-align: center;
    color: #CBD5E1 !important;
    padding: 20px;
    border-top: 1px solid #F59E0B;
    margin-top: 35px;
}

/* EXPENSE TABLE HEADER AND BODY */
.expense-table {
    width: 100%;
    border-collapse: collapse;
    background-color: #172840;
}

.expense-table th {
    background-color: #F59E0B !important;
    color: #101C2E !important;
    font-weight: bold !important;
    padding: 12px;
    border: 1px solid #F59E0B;
    text-align: left;
}

.expense-table td {
    background-color: #172840 !important;
    color: #FFFFFF !important;
    padding: 10px;
    border: 1px solid #40536B;
}

</style>
""", unsafe_allow_html=True)


# CSV FILE PATH
DATA_FILE = Path(__file__).resolve().parent / "expenses.csv"


# HEADER
st.markdown(
    '<div class="main-title">💰 PERSONAL EXPENSE TRACKER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Track your money | Manage your budget | Analyze your spending</div>',
    unsafe_allow_html=True
)

st.divider()


# LOAD CSV DATA
try:
    df = pd.read_csv(DATA_FILE)

    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    df = df.dropna(subset=["amount"])

except (FileNotFoundError, pd.errors.EmptyDataError):
    df = pd.DataFrame(
        columns=["date", "amount", "category", "description"]
    )


# SIDEBAR
st.sidebar.markdown("## 💰 Expense Tracker")
st.sidebar.caption("Your Personal Finance Manager")
st.sidebar.divider()

st.sidebar.subheader("➕ Add New Expense")

with st.sidebar.form("add_expense_form", clear_on_submit=True):

    expense_date = st.date_input("Expense Date")

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.01,
        step=10.0
    )

    category = st.selectbox(
        "Category",
        [
            "Food", "Shopping", "Education",
            "Recharge", "Travel",
            "Entertainment", "Other"
        ]
    )

    description = st.text_input("Description")

    submit = st.form_submit_button(
        "➕ Add Expense",
        use_container_width=True
    )

    if submit:

        if description.strip():

            new_expense = pd.DataFrame([{
                "date": pd.to_datetime(expense_date),
                "amount": amount,
                "category": category,
                "description": description.strip()
            }])

            df = pd.concat(
                [df, new_expense],
                ignore_index=True
            )

            df["date"] = pd.to_datetime(
                df["date"], errors="coerce"
            )

            df.to_csv(
                DATA_FILE,
                index=False,
                date_format="%Y-%m-%d"
            )

            st.sidebar.success(
                "Expense Added Successfully! 🎉"
            )

            st.rerun()

        else:
            st.sidebar.error(
                "Please enter description!"
            )


# MONTHLY BUDGET
st.sidebar.divider()
st.sidebar.header("💵 Monthly Budget")

budget = st.sidebar.number_input(
    "Enter Your Monthly Budget (₹)",
    min_value=0.0,
    value=5000.0,
    step=500.0
)


# CALCULATIONS
df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

current_month = pd.Timestamp.today().to_period("M")

monthly_df = df[
    df["date"].dt.to_period("M") == current_month
]

monthly_expense = monthly_df["amount"].sum()

total_expense = df["amount"].sum()

average_expense = (
    df["amount"].mean() if not df.empty else 0
)

remaining_budget = budget - monthly_expense


# SUMMARY CARDS
st.subheader("📊 Expense Overview")

col1, col2, col3, col4 = st.columns(4)

metrics = [
    ("Total Expenses", f"₹{total_expense:,.2f}"),
    ("Average Expense", f"₹{average_expense:,.2f}"),
    ("This Month", f"₹{monthly_expense:,.2f}"),
    ("Remaining Budget", f"₹{remaining_budget:,.2f}")
]

for col, (label, value) in zip(
    [col1, col2, col3, col4], metrics
):
    with col:
        st.markdown(
            f"""
            <div class="custom-metric-card">
                <div class="custom-metric-label">{label}</div>
                <div class="custom-metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.write("")


# BUDGET STATUS
st.subheader("💵 Monthly Budget Status")

budget_col1, budget_col2 = st.columns(2)

budget_metrics = [
    ("Monthly Budget", f"₹{budget:,.2f}"),
    ("Amount Spent", f"₹{monthly_expense:,.2f}")
]

for col, (label, value) in zip(
    [budget_col1, budget_col2], budget_metrics
):
    with col:
        st.markdown(
            f"""
            <div class="custom-metric-card">
                <div class="custom-metric-label">{label}</div>
                <div class="custom-metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

if budget > 0:

    progress = min(
        max(monthly_expense / budget, 0), 1
    )

    st.progress(progress)

    usage = (monthly_expense / budget) * 100

    st.caption(f"Budget Used: {usage:.1f}%")

    if monthly_expense > budget:

        st.error(
            "⚠️ Budget Exceeded! You have crossed your monthly budget."
        )

    elif usage >= 80:

        st.warning(
            "⚠️ Warning! You have used more than 80% of your budget."
        )

    else:

        st.success(
            "✅ Great! You are within your monthly budget."
        )

else:

    st.info("Please enter a budget greater than zero.")


st.divider()


# CATEGORY ANALYSIS
st.subheader("📈 Category-wise Expense Analysis")

category_data = df.groupby("category")["amount"].sum()

if not category_data.empty:

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.markdown("**Bar Chart**")

        st.bar_chart(category_data)

    with chart_col2:

        st.markdown("**Pie Chart**")

        fig, ax = plt.subplots(figsize=(6, 5))

        fig.patch.set_facecolor("#101C2E")
        ax.set_facecolor("#101C2E")

        ax.pie(
            category_data,
            labels=category_data.index,
            autopct="%1.1f%%",
            startangle=90,
            textprops={"color": "white"}
        )

        ax.set_title(
            "Expense Distribution",
            color="white"
        )

        st.pyplot(fig)
        plt.close(fig)

else:

    st.info("No category data available.")


st.divider()


# MONTHLY ANALYSIS
st.subheader("📅 Monthly Expense Analysis")

valid_dates = df.dropna(
    subset=["date"]
).copy()

if not valid_dates.empty:

    valid_dates["month"] = (
        valid_dates["date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_data = (
        valid_dates.groupby("month")["amount"].sum()
    )

    st.bar_chart(monthly_data)

else:

    st.info("No valid dates available.")


st.divider()


# ALL EXPENSES
st.subheader("📋 All Expense Records")

if not df.empty:

    display_df = df.copy()

    display_df["date"] = (
        display_df["date"]
        .dt.strftime("%Y-%m-%d")
    )

    display_df["date"] = (
        display_df["date"]
        .fillna("Not Recorded")
    )

    table_html = display_df.to_html(
        index=False,
        classes="expense-table",
        border=0
    )

    st.markdown(
        table_html,
        unsafe_allow_html=True
    )

else:

    st.info(
        "No expenses added yet. Start by adding an expense!"
    )


# FOOTER
st.markdown("""
<div class="footer">
    💰 Personal Expense Tracker<br>
    Built with Python | Pandas | Matplotlib | Streamlit<br>
    © 2026 Personal Expense Tracker
</div>
""", unsafe_allow_html=True)
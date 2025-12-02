
import streamlit as st
import pandas as pd

st.title("📊 Student Attendance Dashboard")
st.text("Simple attendance analytics using Streamlit + Pandas")

# ------------------------------
# 1. SAMPLE DATA
# ------------------------------
attendance_data = {
    "Student": ["Tom", "Jack", "Pop", "Harry"],
    "Total_Classes": [40, 40, 40, 40],
    "Present": [36, 28, 32, 20]
}

df = pd.DataFrame(attendance_data)

# Calculate Attendance %
df["Attendance %"] = round((df["Present"] / df["Total_Classes"]) * 100, 2)

# ------------------------------
# 2. SHOW TABLE
# ------------------------------
st.header("📘 Attendance Table")
st.dataframe(df)

# ------------------------------
# 3. BAR CHART (Attendance %)
# ------------------------------
st.header("📊 Attendance Percentage Chart")
chart_data = df[["Student", "Attendance %"]].set_index("Student")
st.bar_chart(chart_data)

# ------------------------------
# 4. LINE CHART (Trend)
# Example: assuming week-wise attendance
# ------------------------------
st.header("📈 Weekly Attendance Trend Example")

trend_df = pd.DataFrame({
    "Week 1": [8, 6, 7, 4],
    "Week 2": [9, 7, 8, 5],
    "Week 3": [10, 7, 9, 6],
    "Week 4": [9, 8, 8, 5]
}, index=["Tom", "Jack", "Pop", "Harry"])

# Convert to percentage (out of 10)
trend_df = (trend_df / 10) * 100

st.line_chart(trend_df)

# ------------------------------
# 5. EXPANDER SECTION
# ------------------------------
with st.expander("ℹ Notes"):
    st.write("This dashboard uses only Streamlit and Pandas.")
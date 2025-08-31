import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.set_page_config(page_title="📊 Interactive Product Positioning", layout="wide")
st.title("📊 Interactive Product Positioning Dashboard")

# File uploader
uploaded_file = st.file_uploader("Upload your product CSV file", type=["csv"])

if uploaded_file is not None:
    # Read CSV
    df = pd.read_csv(uploaded_file)

    st.success("✅ File uploaded successfully!")
    st.write("### 📋 Data Preview")
    st.dataframe(df.head())

    # Show basic info
    st.write("### 📈 Summary Statistics")
    st.write(df.describe())

    # Dropdowns for choosing columns
    numeric_cols = df.select_dtypes(include=["float64", "int64"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()

    st.sidebar.header("⚙️ Visualization Settings")
    x_axis = st.sidebar.selectbox("Choose X-axis", options=numeric_cols)
    y_axis = st.sidebar.selectbox("Choose Y-axis", options=numeric_cols)
    color_col = st.sidebar.selectbox("Choose Category for Colors", options=categorical_cols)

    # Scatter Plot
    if x_axis and y_axis:
        st.write("### 🔍 Product Positioning Scatter Plot")
        fig = px.scatter(
            df,
            x=x_axis,
            y=y_axis,
            color=color_col,
            hover_data=df.columns,
            template="plotly_white",
            size_max=15
        )
        st.plotly_chart(fig, use_container_width=True)

    # Bar chart for categories
    if color_col:
        st.write(f"### 📊 Distribution of {color_col}")
        bar_data = df[color_col].value_counts().reset_index()
        bar_data.columns = [color_col, "Count"]  # ✅ Fix column names

        bar_fig = px.bar(
            bar_data,
            x=color_col,
            y="Count",
            labels={color_col: color_col, "Count": "Count"},
            template="plotly_white"
        )
        st.plotly_chart(bar_fig, use_container_width=True)

else:
    st.info("📥 Please upload a CSV file to start analysis.")

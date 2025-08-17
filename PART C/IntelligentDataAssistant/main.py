import streamlit as st
import pandas as pd
from backend.visualizer import show_plots
from backend.analysis import get_summary, missing_values, correlations, statistical_inference, generate_insights

st.set_page_config(page_title="AI Data Analysis Assistant", layout="wide")
st.title("AI Data Analysis Assistant")

# Upload file
uploaded_file = st.file_uploader("Upload CSV or Excel file", type=['csv', 'xlsx'])
if uploaded_file:
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df.head())

    # Sidebar for interactive options
    st.sidebar.header("Visualization Settings")
    numeric_cols = df.select_dtypes(include=['float', 'int']).columns.tolist()
    selected_cols = st.sidebar.multiselect("Select columns for visualization", numeric_cols, default=numeric_cols)
    
    bins = st.sidebar.slider("Select bins for histogram", min_value=5, max_value=50, value=10, step=1)
    
    # Show plots
    show_plots(df[selected_cols], bins=bins)

    # Show statistical analysis
    st.subheader("Statistical Summary")
    st.dataframe(get_summary(df[selected_cols]))

    st.subheader("Missing Values")
    st.dataframe(missing_values(df))

    st.subheader("Correlation Matrix")
    st.dataframe(correlations(df[selected_cols]))

    st.subheader("Statistical Inference (Outliers & Skewness)")
    st.dataframe(statistical_inference(df[selected_cols]))

    # Generate insights & recommendations
    st.subheader("Insights & Recommendations")
    insights = generate_insights(df)
    for i, insight in enumerate(insights, 1):
        st.write(f"{i}. {insight}")

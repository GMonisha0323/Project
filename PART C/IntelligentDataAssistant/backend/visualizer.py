import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

def show_plots(df, bins=10):
    st.subheader("Visualizations")

    numeric_cols = df.select_dtypes(include=['float', 'int']).columns.tolist()
    
    # Histogram
    st.write("### Histograms")
    for col in numeric_cols:
        fig, ax = plt.subplots()
        ax.hist(df[col].dropna(), bins=bins, color='skyblue', edgecolor='black')
        ax.set_title(f"Histogram of {col}")
        st.pyplot(fig)

    # Scatter Plot
    if len(numeric_cols) >= 2:
        st.write("### Scatter Plots")
        for i in range(len(numeric_cols)):
            for j in range(i+1, len(numeric_cols)):
                fig, ax = plt.subplots()
                ax.scatter(df[numeric_cols[i]], df[numeric_cols[j]], alpha=0.6)
                ax.set_xlabel(numeric_cols[i])
                ax.set_ylabel(numeric_cols[j])
                ax.set_title(f"{numeric_cols[i]} vs {numeric_cols[j]}")
                st.pyplot(fig)

    # Correlation Heatmap
    if len(numeric_cols) > 1:
        st.write("### Correlation Heatmap")
        fig, ax = plt.subplots()
        sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)

import pandas as pd
import numpy as np

def get_summary(df):
    """Return basic statistics of numeric columns."""
    numeric_cols = df.select_dtypes(include=['float', 'int']).columns
    summary = df[numeric_cols].describe().T
    return summary

def missing_values(df):
    """Return missing values info."""
    return df.isnull().sum()

def correlations(df):
    """Return correlation matrix for numeric columns."""
    numeric_cols = df.select_dtypes(include=['float', 'int']).columns
    return df[numeric_cols].corr()

def statistical_inference(df):
    """Basic statistical inference: outliers and skewness."""
    numeric_cols = df.select_dtypes(include=['float', 'int']).columns
    stats_dict = {}
    for col in numeric_cols:
        data = df[col].dropna()
        stats_dict[col] = {
            "mean": data.mean(),
            "median": data.median(),
            "std": data.std(),
            "skew": data.skew(),
            "outliers_count": ((data - data.mean()).abs() > 3*data.std()).sum()
        }
    return pd.DataFrame(stats_dict).T

def generate_insights(df):
    """
    Generate insights and recommendations.
    1. High missing values
    2. Strong correlations
    3. Outliers
    4. Skewed distributions
    """
    insights = []

    # Missing values
    miss = missing_values(df)
    high_missing = miss[miss > 0]
    for col, val in high_missing.items():
        perc = (val / len(df)) * 100
        insights.append(f"Column '{col}' has {val} missing values ({perc:.2f}%). Consider imputing or removing it.")

    # Correlations
    corr_matrix = correlations(df)
    for col in corr_matrix.columns:
        strong_corr = corr_matrix[col][(corr_matrix[col].abs() > 0.8) & (corr_matrix[col].abs() < 1.0)]
        for c, val in strong_corr.items():
            insights.append(f"Columns '{col}' and '{c}' are strongly correlated ({val:.2f}). You may reduce redundancy.")

    # Outliers & skew
    stats = statistical_inference(df)
    for col, row in stats.iterrows():
        if row['outliers_count'] > 0:
            insights.append(f"Column '{col}' has {row['outliers_count']} outliers. Consider handling them.")
        if abs(row['skew']) > 1:
            insights.append(f"Column '{col}' is highly skewed (skew={row['skew']:.2f}). Consider transformation.")

    if not insights:
        insights.append("No major issues detected. Data looks clean and ready for analysis.")

    return insights

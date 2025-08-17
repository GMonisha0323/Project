import matplotlib.pyplot as plt
import seaborn as sns

# ------------------ Plot Functions ------------------ #

def plot_histogram(df, column):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.histplot(df[column].dropna(), kde=True, ax=ax, color='skyblue')
    ax.set_title(f'Histogram of {column}')
    return fig

def plot_scatter(df, x_col, y_col):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.scatterplot(data=df, x=x_col, y=y_col, hue=None, ax=ax)
    ax.set_title(f'Scatter Plot: {x_col} vs {y_col}')
    return fig

def plot_box(df, column):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.boxplot(y=df[column].dropna(), ax=ax, color='lightgreen')
    ax.set_title(f'Box Plot of {column}')
    return fig

def plot_line(df, x_col, y_col):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.lineplot(data=df, x=x_col, y=y_col, ax=ax, marker='o')
    ax.set_title(f'Line Plot: {x_col} vs {y_col}')
    return fig

def plot_heatmap(df):
    numeric_df = df.select_dtypes(include=['number'])
    if numeric_df.empty:
        return None
    fig, ax = plt.subplots(figsize=(10,6))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', ax=ax)
    return fig

def plot_pairplot(df):
    numeric_df = df.select_dtypes(include=['number'])
    if numeric_df.empty or numeric_df.shape[1] < 2:
        return None
    pairgrid = sns.pairplot(numeric_df)
    return pairgrid.fig

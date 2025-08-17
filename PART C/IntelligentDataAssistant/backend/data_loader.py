import pandas as pd
import streamlit as st

@st.cache_data
def load_dataset(file):
    try:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.name.endswith('.xlsx'):
            df = pd.read_excel(file)
        elif file.name.endswith('.json'):
            df = pd.read_json(file)
        else:
            return None, "Unsupported file type!"
        return df, None
    except Exception as e:
        return None, str(e)

import streamlit as st

def save_session(df):
    st.session_state['data'] = df

def load_session():
    return st.session_state.get('data', None)

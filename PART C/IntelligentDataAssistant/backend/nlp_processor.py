import pandas as pd
import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')

def process_text_columns(df):
    text_cols = df.select_dtypes(include='object').columns
    for col in text_cols:
        df[col+"_tokens"] = df[col].astype(str).apply(word_tokenize)
    return df

def answer_query(df, query):
    # Simple rule-based NLP, later integrate AI
    if 'missing' in query.lower():
        return str(df.isnull().sum().to_dict())
    if 'columns' in query.lower():
        return str(df.columns.tolist())
    return "Query not recognized. AI integration coming soon."

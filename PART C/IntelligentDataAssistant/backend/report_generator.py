from fpdf import FPDF
import pandas as pd

def generate_pdf(df, filename="report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Data Analysis Report", ln=True, align='C')
    pdf.ln(10)
    for col in df.columns:
        pdf.cell(200, 10, txt=f"{col}: {str(df[col].head().tolist())}", ln=True)
    pdf.output(filename)

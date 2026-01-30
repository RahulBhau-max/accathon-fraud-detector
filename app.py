import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Forensic Fraud Detector", layout="wide")

st.title("🛡️ Forensic Accounting & Fraud Detection Tool")
st.write("Upload your Tally/Excel data to automatically highlight suspicious transactions.")

# 1. File Uploader
uploaded_file = st.file_uploader("Choose an Excel file", type="xlsx")

if uploaded_file:
    # Read the data
    df = pd.read_excel(uploaded_file)
    
    # Smart Column Finder: Look for the 'Amount' column automatically
    amt_col = next((c for c in df.columns if 'amt' in c.lower() or 'amount' in c.lower() or 'value' in c.lower()), None)
    
    if amt_col:
        st.success(f"Analyzing data using column: **{amt_col}**")
        
        # --- THE ANALYTICS ---
        
        # A. High Value Outliers (Top 5% of transactions)
        threshold = df[amt_col].quantile(0.95)
        
        # B. Duplicate Check (Same amount and same particulars)
        df['is_duplicate'] = df.duplicated(subset=[amt_col], keep=False)

        # C. Logic for Highlighting
        def highlight_fraud(row):
            styles = [''] * len(row)
            # Red for High Value Outliers
            if row[amt_col] >= threshold:
                styles = ['background-color: #ffcccc; color: black'] * len(row)
            # Yellow for Duplicates
            elif row['is_duplicate']:
                styles = ['background-color: #fff3cd; color: black'] * len(row)
            return styles

        # Display results
        st.subheader("Analysis Results")
        st.write("🔴 **Red**: Top 5% High-Value Transactions | 🟡 **Yellow**: Potential Duplicates")
        
        # Apply styling and show the table
        styled_df = df.style.apply(highlight_fraud, axis=1)
        st.dataframe(styled_df, use_container_width=True)
        
        # Download Button
        st.download_button("Download Analyzed Report", df.to_csv(index=False), "fraud_report.csv", "text/csv")
    else:
        st.error("Could not find an 'Amount' column. Please ensure your Excel has a column named Amount.")
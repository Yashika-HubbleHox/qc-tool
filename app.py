import streamlit as st
import pandas as pd
from qc_engine import run_qc
from report_generator import generate_report

st.title("📊 QC Automation Tool")

uploaded_file = st.file_uploader("Upload Document", type=["pdf"])

sop = pd.read_csv("Copy of Practicum(Assignment & discussion detail).csv")

deliverable = st.selectbox("Select Deliverable", sop['Deliverable'].dropna().unique())

if st.button("Run QC"):

    if uploaded_file is not None:

        with open("temp.pdf", "wb") as f:
            f.write(uploaded_file.read())

        results = run_qc("temp.pdf", deliverable, sop)

        st.subheader("Results")
        st.write(results)

        report_path = generate_report(results)

        with open(report_path, "rb") as f:
            st.download_button("Download Report", f, file_name="QC_Report.pdf")

    else:
        st.warning("Please upload a file")

        
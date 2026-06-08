import pdfplumber

def extract_text(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def run_qc(file_path, deliverable, sop_df):
    text = extract_text(file_path)

    rules = sop_df[sop_df['Deliverable'] == deliverable]

    results = []

    for _, row in rules.iterrows():
        criteria = str(row['Criteria'])

        if criteria.lower() in text.lower():
            status = "Pass"
            comment = "Present"
        else:
            status = "Fail"
            comment = "Missing or unclear"

        results.append({
            "Criteria": criteria,
            "Status": status,
            "Comments": comment
        })

    return results
    
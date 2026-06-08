from reportlab.platypus import SimpleDocTemplate, Table

def generate_report(results):
    file_path = "QC_Report.pdf"

    doc = SimpleDocTemplate(file_path)

    data = [["Criteria", "Status", "Comments"]]

    for r in results:
        data.append([r["Criteria"], r["Status"], r["Comments"]])

    table = Table(data)

    doc.build([table])

    return file_path
    

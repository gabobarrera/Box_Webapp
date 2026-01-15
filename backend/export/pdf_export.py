
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

def export_pdf(filename, volume_data, panels, cutlist):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("PLANO MAESTRO – CAJÓN SELLADO", styles["Title"]))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph(f"Volumen neto: {volume_data['gross_volume_l']} L", styles["Normal"]))
    elements.append(Paragraph(f"Dimensiones externas (mm): {volume_data['external_mm']}", styles["Normal"]))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph("PANELES", styles["Heading2"]))
    panel_table = [["Nombre", "Cantidad", "X (mm)", "Y (mm)", "Espesor"]]
    for p in panels:
        panel_table.append([p["name"], p["qty"], p["x"], p["y"], p["thickness"]])

    table = Table(panel_table)
    table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 0.5, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey)
    ]))
    elements.append(table)
    elements.append(Spacer(1, 12))

    elements.append(Paragraph("CUTLIST", styles["Heading2"]))
    cut_table = [["Cantidad", "X (mm)", "Y (mm)", "Espesor"]]
    for c in cutlist:
        cut_table.append([c["qty"], c["x"], c["y"], c["thickness"]])

    table2 = Table(cut_table)
    table2.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 0.5, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey)
    ]))
    elements.append(table2)

    doc.build(elements)

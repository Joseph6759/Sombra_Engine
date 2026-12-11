from fpdf import FPDF
import pandas as pd
import os

class SombraReport(FPDF):
    def header(self):
        self.set_fill_color(200, 0, 0)
        self.rect(0, 0, 210, 20, 'F')
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, 'CLASSIFIED: BLOCKCHAIN FORENSIC REPORT', 0, 1, 'C')
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()} | Sombra Intelligence Engine', 0, 0, 'C')

def create_pdf():
    if not os.path.exists("wallet_risk_report.csv"):
        return

    df = pd.read_csv("wallet_risk_report.csv")

    pdf = SombraReport()
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, "1. EXECUTIVE SUMMARY", 0, 1)
    
    pdf.set_font("Helvetica", "", 10)
    summary = (
        "An automated blockchain forensic investigation was conducted on the provided ledger. "
        "Using NetworkX graph analysis and specific heuristics, a criminal peel chain was traced "
        "from the victim exchange through multiple mule wallets. Threat Intelligence screening "
        "revealed direct and indirect exposure to ransomware and darknet markets."
    )
    pdf.multi_cell(0, 6, summary)
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "2. RISK EXPOSURE TABLE", 0, 1)
    
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(220, 220, 220)
    pdf.cell(60, 8, "Wallet Address", 1, 0, 'C', True)
    pdf.cell(30, 8, "Risk Score", 1, 0, 'C', True)
    pdf.cell(80, 8, "Exposure Type", 1, 1, 'C', True)

    pdf.set_font("Helvetica", "", 9)
    for _, row in df.iterrows():
        pdf.cell(60, 8, str(row['Wallet_Address']), 1, 0, 'L')
        
        if row['Risk_Score'] >= 75:
            pdf.set_text_color(200, 0, 0)
        else:
            pdf.set_text_color(200, 100, 0)
            
        pdf.cell(30, 8, str(row['Risk_Score']), 1, 0, 'C')
        pdf.set_text_color(0, 0, 0)
        pdf.cell(80, 8, str(row['Exposure_Type']), 1, 1, 'L')

    pdf.ln(10)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "3. PEEL CHAIN VISUALIZATION", 0, 1)

    if os.path.exists("forensic_peel_chain.png"):
        pdf.image("forensic_peel_chain.png", x=15, y=None, w=180)

    pdf.output("Sombra_Forensic_Report.pdf")

if __name__ == "__main__":
    create_pdf()
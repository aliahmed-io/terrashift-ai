"""Generate Assignment 3: Phase 1 — Feasibility Study & Project Proposal (Due 9/24/26)
sourced directly from the TerraShift AI Senior Project I Final Report.
"""

from __future__ import annotations

import sys
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    Image as RLImage,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "reports" / "senior_project_i_rubric" / "latex" / "figures"
OUT_DIR = ROOT / "reports" / "senior_project_i_deliverables"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rubric_report_content import CHAPTERS, REPORT_META

NAVY = colors.HexColor("#0D3373")
GREEN = colors.HexColor("#127345")
SLATE = colors.HexColor("#1E293B")
MUTED = colors.HexColor("#475569")
SOFT_BG = colors.HexColor("#F8FAFC")
BORDER = colors.HexColor("#CBD5E1")
ROW_ALT = colors.HexColor("#F1F5F9")


def _styled_table(headers, rows, col_fracs, usable_w: float):
    styles = getSampleStyleSheet()
    st_hdr = ParagraphStyle("TH", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.2, leading=10.5, textColor=colors.white)
    st_cell = ParagraphStyle("TC", parent=styles["Normal"], fontName="Helvetica", fontSize=8.2, leading=11, textColor=SLATE)
    data = [[Paragraph(xml_escape(h), st_hdr) for h in headers]]
    for r in rows:
        data.append([Paragraph(xml_escape(c.replace("[sdaia2023pdpl]", "(SDAIA, 2023)")), st_cell) for c in r])
    t = Table(data, colWidths=[usable_w * f for f in col_fracs], repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("GRID", (0, 1), (-1, -1), 0.35, BORDER),
        ("LINEBELOW", (0, -1), (-1, -1), 1.0, NAVY),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
    t.setStyle(TableStyle(cmds))
    return t


def build_assignment_3_feasibility() -> None:
    out_pdf = OUT_DIR / "Assignment3_Phase1_Feasibility_Study.pdf"
    usable_w = A4[0] - 36 * mm
    styles = getSampleStyleSheet()
    st_body = ParagraphStyle("B", parent=styles["Normal"], fontSize=9.5, leading=13.5, textColor=SLATE, alignment=TA_JUSTIFY, spaceAfter=6)
    st_sec = ParagraphStyle("S", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=14.5, textColor=NAVY, spaceBefore=8, spaceAfter=4)
    st_bul = ParagraphStyle("Bul", parent=st_body, leftIndent=14, firstLineIndent=-8, spaceAfter=4)

    story = []
    logo_path = FIG_DIR / "effat_logo.png"
    if logo_path.exists():
        with PILImage.open(logo_path) as im:
            iw, ih = im.size
        lw = 36 * mm
        story.append(RLImage(str(logo_path), width=lw, height=lw * (ih / iw)))
        story.append(Spacer(1, 2 * mm))

    story.append(Paragraph(
        '<font color="#0D3373" size="11"><b>EFFAT UNIVERSITY · COLLEGE OF ENGINEERING · CS DEPT.</b></font>',
        ParagraphStyle("Hdr1", alignment=TA_CENTER, leading=14),
    ))
    story.append(Paragraph(
        f'<font color="#127345" size="9.5"><b>{REPORT_META["course"]} · {REPORT_META["group"]}</b></font>',
        ParagraphStyle("Hdr2", alignment=TA_CENTER, leading=13, spaceAfter=6),
    ))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceAfter=8))
    story.append(Paragraph(
        '<font color="#0D3373" size="15.5"><b>Phase 1 — Project Proposal &amp; Feasibility Study (Assignment 3)</b></font>',
        ParagraphStyle("HdrTitle", alignment=TA_CENTER, leading=19, spaceAfter=4),
    ))
    story.append(Paragraph(
        '<i>TerraShift AI: Multi-Modal Desert Change Intelligence</i><br/>'
        '<font size="8.5" color="#475569">Prepared by: Omar Ayyash (S22107722) &amp; Hamzah Majid (S23108336) · '
        'Supervisor: Dr. Passent · Due Date: 9/24/26</font>',
        ParagraphStyle("HdrSub", alignment=TA_CENTER, fontSize=9.5, leading=13, textColor=SLATE, spaceAfter=10),
    ))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER, spaceAfter=8))

    # 1. Project Proposal Overview (ProjectManager Guide Structure)
    story.append(Paragraph("1. Project Proposal Executive Overview", st_sec))
    story.append(Paragraph(
        "Saudi Vision 2030 mega-projects (ROSHN, NEOM, Red Sea Global) and the Saudi Green Initiative "
        "(SGI) require continuous, auditable land-surface monitoring across vast hyper-arid territories. "
        "Conventional drone surveys cost approximately $1,200/km² and take 4–6 weeks, while global "
        "satellite AI models generate massive desert false alarms (90–114 false positives across 91.19 km²) "
        "due to limestone albedo, seasonal solar-angle shifts, and coastal sabkha moisture. TerraShift AI "
        "proposes a physics-guided, CPU-native two-tier satellite intelligence platform that fuses Siamese "
        "U-Net spatial boundaries, Google AlphaEarth V1 (64-D) embeddings, and Sentinel-2 L2A spectral "
        "guards to suppress desert false alarms by 91.2% at $0 recurring cloud GPU cost.",
        st_body,
    ))

    # 2. Problem, Objectives, Scope & SDG Alignment
    story.append(Paragraph("2. Project Objectives, Scope, and Vision 2030 / SDG Alignment", st_sec))
    bullets = [
        "Problem Statement: Municipal planners and environmental regulators lack an affordable, zero-GPU platform that detects real construction and agricultural change in hyper-arid Saudi terrain without desert false alarms.",
        "Primary Objectives: (a) Achieve >=75% Event F1 and 100% Recall with 0 desert control-zone hits; (b) Deliver both 5-day tactical Sentinel-2 L2A alerts and annual AlphaEarth strategic audits; (c) Execute on commodity CPU (<2.0 s, <500 MB RAM); (d) Provide BFAST 2030 growth forecasting and IPCC Tier-1 4-pool carbon & thermal cooling dossiers.",
        "UN SDGs & Vision 2030 Alignment: Directly advances SDG 11 (Sustainable Cities & Communities), SDG 13 (Climate Action), SDG 15 (Life on Land), and SDG 9 (Industry, Innovation & Infrastructure) alongside Saudi Vision 2030 and SGI.",
    ]
    for b in bullets:
        h, rest = b.split(":", 1)
        story.append(Paragraph(f"\u2022  <b>{xml_escape(h)}:</b> {xml_escape(rest.strip())}", st_bul))

    # 3. Five-Dimension Feasibility Matrix (from Chapter 3 of Final Report)
    story.append(Paragraph("3. Five-Dimension Feasibility Analysis", st_sec))
    ch3 = CHAPTERS[2]
    feas_table = ch3.sections[2].tables[0]
    story.append(_styled_table(feas_table.headers, feas_table.rows, feas_table.col_widths_frac, usable_w))
    story.append(Spacer(1, 8))

    # 4. Cost-Benefit & ROI Comparison
    story.append(Paragraph("4. Cost-Benefit Analysis & Return on Investment (ROI)", st_sec))
    cb_headers = ["Monitoring Paradigm", "Imagery / Compute Cost", "Turnaround Time", "Desert False-Alarm Rate", "Annual 1,000 km² Cost"]
    cb_rows = [
        ["Contracted Drone / Field Survey", "~$1,200 / km² per pass", "4–6 weeks", "Low (Manual)", "$1,200,000+ / yr"],
        ["Commercial 30 cm Tasking + GPU Cloud", "~$18–$25 / km² + GPU", "3–7 days", "High without desert tuning", "$220,000+ / yr"],
        ["TerraShift AI (Sentinel-2 + GEE + CPU)", "$0 imagery / $0 GPU", "1.485 s / corridor (5-day pass)", "-91.2% FPs (0 Ctrl Hits)", "SaaS ($24k–$75k/yr); >95% savings"],
    ]
    story.append(_styled_table(cb_headers, cb_rows, [0.25, 0.21, 0.18, 0.18, 0.18], usable_w))
    story.append(Spacer(1, 8))

    # 5. Risk & Mitigation Summary (from Chapter 7 of Final Report)
    story.append(Paragraph("5. Feasibility Risk Register & Mitigations", st_sec))
    ch7 = CHAPTERS[6]
    risk_table = ch7.sections[2].tables[0]
    story.append(_styled_table(risk_table.headers, risk_table.rows, risk_table.col_widths_frac, usable_w))

    doc = SimpleDocTemplate(str(out_pdf), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm)
    doc.build(story)
    print(f"Built {out_pdf.name}")


if __name__ == "__main__":
    build_assignment_3_feasibility()

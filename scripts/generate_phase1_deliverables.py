"""Generate Phase 1 Blackboard Deliverables (Assignment 1: Business Model, Assignment 2: Gantt Chart)
directly sourced from the TerraShift AI Senior Project I Final Report.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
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


def _header_block(story, usable_w: float, assignment_title: str, due_str: str) -> None:
    styles = getSampleStyleSheet()
    logo_path = FIG_DIR / "effat_logo.png"
    if logo_path.exists():
        with PILImage.open(logo_path) as im:
            iw, ih = im.size
        lw = 38 * mm
        lh = lw * (ih / iw)
        story.append(RLImage(str(logo_path), width=lw, height=lh))
        story.append(Spacer(1, 3 * mm))

    story.append(Paragraph(
        f'<font color="#0D3373" size="11"><b>EFFAT UNIVERSITY · COLLEGE OF ENGINEERING · CS DEPT.</b></font>',
        ParagraphStyle("Hdr1", alignment=TA_CENTER, leading=14),
    ))
    story.append(Paragraph(
        f'<font color="#127345" size="9.5"><b>{REPORT_META["course"]} · {REPORT_META["group"]}</b></font>',
        ParagraphStyle("Hdr2", alignment=TA_CENTER, leading=13, spaceAfter=6),
    ))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceAfter=8))
    story.append(Paragraph(
        f'<font color="#0D3373" size="16"><b>{xml_escape(assignment_title)}</b></font>',
        ParagraphStyle("HdrTitle", alignment=TA_CENTER, leading=20, spaceAfter=4),
    ))
    story.append(Paragraph(
        f'<i>TerraShift AI: Multi-Modal Desert Change Intelligence</i><br/>'
        f'<font size="8.5" color="#475569">Prepared by: Omar Ayyash (S22107722) &amp; Hamzah Majid (S23108336) · '
        f'Supervisor: Dr. Passent · {xml_escape(due_str)}</font>',
        ParagraphStyle("HdrSub", alignment=TA_CENTER, fontSize=9.5, leading=13, textColor=SLATE, spaceAfter=10),
    ))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER, spaceAfter=10))


def _styled_table(headers, rows, col_fracs, usable_w: float):
    styles = getSampleStyleSheet()
    st_hdr = ParagraphStyle("TH", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.2, leading=10.5, textColor=colors.white)
    st_cell = ParagraphStyle("TC", parent=styles["Normal"], fontName="Helvetica", fontSize=8.2, leading=11, textColor=SLATE)
    data = [[Paragraph(xml_escape(h), st_hdr) for h in headers]]
    for r in rows:
        data.append([Paragraph(xml_escape(c), st_cell) for c in r])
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


def build_assignment_1_bmc() -> None:
    """Assignment 1: Phase 1 — Business Model Canvas."""
    out_pdf = OUT_DIR / "Assignment1_Phase1_Business_Model.pdf"
    usable_w = A4[0] - 36 * mm
    styles = getSampleStyleSheet()
    st_body = ParagraphStyle("B", parent=styles["Normal"], fontSize=9.5, leading=13.5, textColor=SLATE, alignment=TA_JUSTIFY, spaceAfter=6)

    story = []
    _header_block(story, usable_w, "Phase 1 — Business Model Canvas (Assignment 1)", "Due Date: 9/17/26")

    story.append(Paragraph(
        "This deliverable presents the strategic Business Model Canvas (BMC) for TerraShift AI, "
        "consistent with Chapter 1 / Chapter 3 of the Senior Project I Final Report. TerraShift AI "
        "operates as a B2G/Enterprise SaaS and sovereign-deployment geospatial intelligence platform "
        "supporting Saudi Vision 2030 mega-projects (ROSHN, NEOM, Red Sea Global), municipal "
        "authorities (RCRC, Amanat), and environmental regulators (MEWA, NCEC, SGI) at $0 recurring "
        "cloud GPU cost.",
        st_body,
    ))

    bmc_img = FIG_DIR / "fig7_business_model_canvas.png"
    with PILImage.open(bmc_img) as im:
        iw, ih = im.size
    dw = usable_w
    dh = dw * (ih / iw)
    story.append(RLImage(str(bmc_img), width=dw, height=dh))
    story.append(Spacer(1, 6))
    story.append(PageBreak())

    # Page 2: 9-Block Specification Table from Chapter 3 of Final Report
    ch3 = CHAPTERS[2]  # Chapter 3
    bmc_sec = ch3.sections[1]  # Phase 1 Business Model Canvas
    bmc_table = bmc_sec.tables[0]
    story.append(Paragraph(
        '<font color="#0D3373" size="12"><b>TerraShift AI — Nine-Block Business Model Specification</b></font>',
        ParagraphStyle("S2", spaceAfter=6),
    ))
    story.append(_styled_table(bmc_table.headers, bmc_table.rows, bmc_table.col_widths_frac, usable_w))

    doc = SimpleDocTemplate(str(out_pdf), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm)
    doc.build(story)
    # Also copy standalone 1-page BMC PDF for quick reference
    shutil.copy2(ROOT / "TerraShift_AI_Business_Model_Canvas.pdf", OUT_DIR / "TerraShift_AI_Business_Model_Canvas_1Page.pdf")
    print(f"Built {out_pdf.name}")


def build_assignment_2_gantt() -> None:
    """Assignment 2: Phase 1 — Full-Year SDLC Gantt Chart (PDF + pgfgantt LaTeX)."""
    out_pdf = OUT_DIR / "Assignment2_Phase1_Gantt_Chart.pdf"
    out_tex = OUT_DIR / "Assignment2_Phase1_Gantt_Chart_pgfgantt.tex"
    usable_w = A4[0] - 36 * mm
    styles = getSampleStyleSheet()
    st_body = ParagraphStyle("B", parent=styles["Normal"], fontSize=9.5, leading=13.5, textColor=SLATE, alignment=TA_JUSTIFY, spaceAfter=6)

    story = []
    _header_block(story, usable_w, "Phase 1 — Project SDLC Gantt Chart (Assignment 2)", "Due Date: 9/17/26")

    story.append(Paragraph(
        "This schedule covers the full academic-year Software Development Life Cycle (SDLC) of "
        "TerraShift AI across all modules—from Phase 1 System Analysis (Proposal, Business Model, "
        "Feasibility) and Phase 2 Software Requirements (CSE327 SRS, UML, Architecture) through "
        "Phase 3 Implementation & 7-Model Evaluation, and Phase 4 Senior Project II scale-out "
        "(Sentinel-1 SAR fusion, Arabic RTL, end-to-end system/UAT testing, and final defense).",
        st_body,
    ))

    gantt_img = FIG_DIR / "fig10_project_gantt_chart.png"
    with PILImage.open(gantt_img) as im:
        iw, ih = im.size
    dw = usable_w
    dh = dw * (ih / iw)
    story.append(RLImage(str(gantt_img), width=dw, height=dh))
    story.append(Spacer(1, 8))

    wbs_headers = ["WBS ID", "SDLC Phase & Module", "Timeline", "Deliverable / Testing Gate"]
    wbs_rows = [
        ["P1.1–P1.4", "Phase 1: System Analysis (Proposal, BMC, Gantt, Feasibility)", "Sep 2026", "BMC, Full-Year Gantt, 5-Dim Feasibility Study"],
        ["P2.1–P2.4", "Phase 2: SRS, Architecture & UI/UX Prototyping", "Sep–Nov 2026", "CSE327 SRS, Midterm (10/21), 7-Workspace Mockups"],
        ["P3.1–P3.4", "Phase 3: STAC/GEE Pipeline, Term Paper & 7-Model Eval", "Oct–Dec 2026", "IEEE L&T Paper (11/26), 32 Py + 8 Web Tests (12/06), Final Report (12/13), PPT (12/16)"],
        ["P4.1–P4.2", "Phase 4: Sentinel-1 SAR, Cadastre & Arabic RTL", "Jan–Apr 2027", "All-weather SAR fusion, KSA cloud & RTL localization"],
        ["P4.3–P4.4", "Phase 5: System/UAT Testing & Final Thesis Defense", "Apr–May 2027", "End-to-end UAT, load testing & May graduation defense"],
    ]
    story.append(_styled_table(wbs_headers, wbs_rows, [0.12, 0.36, 0.16, 0.36], usable_w))

    doc = SimpleDocTemplate(str(out_pdf), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm)
    doc.build(story)
    print(f"Built {out_pdf.name}")

    # Also emit Overleaf pgfgantt LaTeX source (per Blackboard link!)
    pgfgantt_tex = r"""\documentclass[11pt,a4paper,landscape]{article}
\usepackage[margin=1.5cm]{geometry}
\usepackage{pgfgantt}
\usepackage{xcolor}

\definecolor{navyblue}{HTML}{0D3373}
\definecolor{saudigreen}{HTML}{127345}
\definecolor{sky}{HTML}{0369A1}
\definecolor{teal}{HTML}{0F766E}
\definecolor{crimson}{HTML}{DC2626}
\definecolor{violet}{HTML}{7C3AED}

\begin{document}
\begin{center}
{\Large\bfseries\color{navyblue} TerraShift AI --- Full-Year SDLC Gantt Chart (pgfgantt)}\\[0.2cm]
{\small Group 18: Omar Ayyash (S22107722) \& Hamzah Majid (S23108336) $\cdot$ Supervisor: Dr. Passent}
\end{center}
\vspace{0.3cm}

\begin{center}
\begin{ganttchart}[
  hgrid,
  vgrid,
  x unit=1.15cm,
  y unit title=0.6cm,
  y unit chart=0.58cm,
  title height=1,
  bar/.append style={fill=navyblue!85,rounded corners=2pt},
  group/.append style={fill=saudigreen!85},
  milestone/.append style={fill=crimson}
]{1}{9}
  \gantttitle{TerraShift AI Full-Year SDLC Schedule (Sep 2026 -- May 2027)}{9} \\
  \gantttitle{Sep}{1}\gantttitle{Oct}{1}\gantttitle{Nov}{1}\gantttitle{Dec}{1}\gantttitle{Jan}{1}\gantttitle{Feb}{1}\gantttitle{Mar}{1}\gantttitle{Apr}{1}\gantttitle{May}{1} \\

  \ganttgroup{Phase 1: System Analysis}{1}{1} \\
  \ganttbar{P1.1 Proposal \& Business Model Canvas}{1}{1} \\
  \ganttbar{P1.2 SDLC Gantt \& Feasibility Study}{1}{1} \\
  \ganttmilestone{Phase 1 Submissions (09/17 \& 09/24)}{1} \\

  \ganttgroup{Phase 2: CSE327 SRS \& Design}{1}{3} \\
  \ganttbar[bar/.append style={fill=saudigreen!85}]{P2.1 Literature Review \& Gap Analysis}{1}{2} \\
  \ganttbar[bar/.append style={fill=saudigreen!85}]{P2.2 CSE327 SRS (Personas, UC, FR/NFR)}{1}{2} \\
  \ganttmilestone{Midterm Exam (10/21)}{2} \\
  \ganttbar[bar/.append style={fill=saudigreen!85}]{P2.3 Architecture, UML \& UI/UX}{2}{3} \\

  \ganttgroup{Phase 3: Implementation \& Testing}{2}{4} \\
  \ganttbar[bar/.append style={fill=sky!85}]{P3.1 STAC L2A \& GEE AlphaEarth Engine}{2}{3} \\
  \ganttbar[bar/.append style={fill=sky!85}]{P3.2 IEEE L\&T Term Paper (11/26)}{3}{3} \\
  \ganttbar[bar/.append style={fill=sky!85}]{P3.3 7-Model Eval \& Unit/UI Tests (12/06)}{3}{4} \\
  \ganttmilestone{Final Report (12/13) \& PPT (12/16)}{4} \\

  \ganttgroup{Phase 4: Scale-Out \& Final Testing}{5}{9} \\
  \ganttbar[bar/.append style={fill=teal!85}]{P4.1 Sentinel-1 SAR \& Cadastre API}{5}{7} \\
  \ganttbar[bar/.append style={fill=teal!85}]{P4.2 Arabic RTL \& Sovereign Hosting}{6}{8} \\
  \ganttbar[bar/.append style={fill=crimson!85}]{P4.3 End-to-End System, UAT \& Load Test}{8}{9} \\
  \ganttmilestone{Final Defense \& Handover (May)}{9}
\end{ganttchart}
\end{center}
\end{document}
"""
    out_tex.write_text(pgfgantt_tex, encoding="utf-8")
    print(f"Built {out_tex.name}")


if __name__ == "__main__":
    build_assignment_1_bmc()
    build_assignment_2_gantt()

"""Generate Assignment 4 (Phase 2 CSE327 SRS) and Assignment 6 (IEEE L&T 2026 Term Paper)
sourced directly from TerraShift AI v6.1 Final Report data.
"""

from __future__ import annotations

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
    BaseDocTemplate,
    Frame,
    HRFlowable,
    Image as RLImage,
    KeepTogether,
    PageBreak,
    PageTemplate,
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
from rubric_report_content import CHAPTERS, IEEE_REFERENCES, REPORT_META

NAVY = colors.HexColor("#0D3373")
GREEN = colors.HexColor("#127345")
SLATE = colors.HexColor("#1E293B")
MUTED = colors.HexColor("#475569")
BORDER = colors.HexColor("#CBD5E1")
ROW_ALT = colors.HexColor("#F1F5F9")


def _clean(text: str) -> str:
    return (
        text.replace("[wcag21]", "[18]")
        .replace("[stac2023spec]", "[19]")
        .replace("[ieee29148]", "[16]")
        .replace("[sommerville2016software]", "[17]")
        .replace("[sdaia2023pdpl]", "[21]")
        .replace("[vision2030ksa]", "[20]")
        .replace("[brown2025alphaearth]", "[1]")
        .replace("[brown2022dynamicworld]", "[2]")
        .replace("[daudt2018fully]", "[3]")
        .replace("[daudt2018urban]", "[4]")
        .replace("[daudt2018fully, daudt2018urban]", "[3, 4]")
        .replace("[chen2020spatial]", "[5]")
        .replace("[bandara2022transformer]", "[6]")
        .replace("[manikandan2026alphaearth]", "[7]")
        .replace("[zha2003use]", "[8]")
        .replace("[rouse1974monitoring]", "[9]")
        .replace("[verbesselt2010bfast]", "[10]")
        .replace("[drusch2012sentinel2]", "[11]")
        .replace("[gorelick2017gee]", "[12]")
        .replace("[ipcc2019refinement]", "[13]")
        .replace("[chattopadhay2018gradcampp]", "[14]")
    )


def _styled_table(headers, rows, col_fracs, usable_w: float, font_sz: float = 7.8):
    styles = getSampleStyleSheet()
    st_hdr = ParagraphStyle("TH", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=font_sz, leading=font_sz + 2.2, textColor=colors.white)
    st_cell = ParagraphStyle("TC", parent=styles["Normal"], fontName="Helvetica", fontSize=font_sz, leading=font_sz + 2.4, textColor=SLATE)
    data = [[Paragraph(xml_escape(_clean(h)), st_hdr) for h in headers]]
    for r in rows:
        data.append([Paragraph(xml_escape(_clean(c)), st_cell) for c in r])
    t = Table(data, colWidths=[usable_w * f for f in col_fracs], repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("GRID", (0, 1), (-1, -1), 0.35, BORDER),
        ("LINEBELOW", (0, -1), (-1, -1), 1.0, NAVY),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
    t.setStyle(TableStyle(cmds))
    return t


def _add_fig(story, filename: str, caption: str, usable_w: float, max_h_mm: float = 115):
    p = FIG_DIR / filename
    with PILImage.open(p) as im:
        iw, ih = im.size
    dw = usable_w * 0.96
    dh = dw * (ih / iw)
    if dh > max_h_mm * mm:
        dh = max_h_mm * mm
        dw = dh * (iw / ih)
    st_cap = ParagraphStyle("Cap", fontName="Helvetica-Oblique", fontSize=8.0, leading=10.5, textColor=MUTED, alignment=TA_CENTER, spaceBefore=3, spaceAfter=7)
    story.append(KeepTogether([RLImage(str(p), width=dw, height=dh), Paragraph(xml_escape(caption), st_cap)]))


def build_assignment_4_srs() -> None:
    out_pdf = OUT_DIR / "Assignment4_Phase2_CSE327_SRS.pdf"
    usable_w = A4[0] - 36 * mm
    styles = getSampleStyleSheet()
    st_body = ParagraphStyle("B", parent=styles["Normal"], fontSize=9.2, leading=13.0, textColor=SLATE, alignment=TA_JUSTIFY, spaceAfter=5)
    st_sec = ParagraphStyle("S", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=14.5, textColor=NAVY, spaceBefore=8, spaceAfter=4)
    st_bul = ParagraphStyle("Bul", parent=st_body, leftIndent=12, firstLineIndent=-8, spaceAfter=3.5)

    story = []
    logo_path = FIG_DIR / "effat_logo.png"
    if logo_path.exists():
        with PILImage.open(logo_path) as im:
            iw, ih = im.size
        lw = 34 * mm
        story.append(RLImage(str(logo_path), width=lw, height=lw * (ih / iw)))
        story.append(Spacer(1, 2 * mm))

    story.append(Paragraph('<font color="#0D3373" size="11"><b>EFFAT UNIVERSITY · COLLEGE OF ENGINEERING · CS DEPT.</b></font>', ParagraphStyle("H1", alignment=TA_CENTER, leading=14)))
    story.append(Paragraph(f'<font color="#127345" size="9.5"><b>{REPORT_META["course"]} · {REPORT_META["group"]}</b></font>', ParagraphStyle("H2", alignment=TA_CENTER, leading=13, spaceAfter=5)))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceAfter=7))
    story.append(Paragraph('<font color="#0D3373" size="15"><b>Phase 2 — CSE327 Software Requirements Specification (Assignment 4)</b></font>', ParagraphStyle("HT", alignment=TA_CENTER, leading=18, spaceAfter=4)))
    story.append(Paragraph('<i>TerraShift AI: Multi-Modal Desert Change Intelligence</i><br/><font size="8.5" color="#475569">Prepared by: Omar Ayyash (S22107722) &amp; Hamzah Majid (S23108336) · Supervisor: Dr. Passent · Due Date: 10/17/26</font>', ParagraphStyle("HS", alignment=TA_CENTER, fontSize=9.5, leading=13, textColor=SLATE, spaceAfter=8)))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER, spaceAfter=8))

    ch4 = CHAPTERS[3]  # Chapter 4 SRS

    # 1. Personas & User Stories
    story.append(Paragraph("1. Stakeholders, Target Personas, and User Stories", st_sec))
    p_tbl = ch4.sections[0].tables[0]
    story.append(_styled_table(p_tbl.headers, p_tbl.rows, p_tbl.col_widths_frac, usable_w))
    story.append(Spacer(1, 5))
    user_stories = [
        "US-1 (ROSHN Planner): As a Senior City Planner, I want to draw an AOI over Riyadh Sedra and receive clipped GeoJSON construction polygons within 2 seconds so I can replace 6-week drone surveys.",
        "US-2 (MEWA/SGI Auditor): As an Environmental Auditor, I want to measure center-pivot NDVI expansion and IPCC Tier-1 4-pool carbon sequestration so I can export audit-ready compliance PDFs.",
        "US-3 (NCEC Inspector): As an Environmental Compliance Specialist, I want desert sabkha and limestone false alarms suppressed by >=90% so my field team never wastes trips on empty sand.",
    ]
    for u in user_stories:
        h, r = u.split(":", 1)
        story.append(Paragraph(f"\u2022  <b>{xml_escape(h)}:</b> {xml_escape(r.strip())}", st_bul))

    # 2. Functional & Non-Functional Requirements + HW/SW
    story.append(Paragraph("2. Functional (FR) &amp; Non-Functional (NFR) Requirements", st_sec))
    fr_tbl = ch4.sections[2].tables[0]
    nfr_tbl = ch4.sections[2].tables[1]
    story.append(_styled_table(fr_tbl.headers, fr_tbl.rows, fr_tbl.col_widths_frac, usable_w))
    story.append(Spacer(1, 6))
    story.append(_styled_table(nfr_tbl.headers, nfr_tbl.rows, nfr_tbl.col_widths_frac, usable_w))
    story.append(PageBreak())

    # 3. Traceability Matrix (FR as rows, UC as columns - explicitly requested!)
    story.append(Paragraph("3. Requirements Traceability Matrix (FR Rows x UC Columns)", st_sec))
    tm_headers = ["Req ID & Title", "UC-1\nDetect", "UC-2\nInspect", "UC-3\nVerify", "UC-4\nCarbon", "UC-5\n2030", "UC-6\nLab/Alert"]
    tm_rows = [
        ["FR-01: Spatial AOI Delineation", "X", "X", "—", "X", "X", "X"],
        ["FR-02: Bitemporal STAC & GEE Ingest", "X", "X", "X", "—", "X", "X"],
        ["FR-03: Multi-Model AI Inference", "X", "—", "X", "—", "X", "X"],
        ["FR-04: Directional Spectral Guards", "X", "—", "X", "—", "—", "X"],
        ["FR-05: WGS84 Geodesic Vectorization", "X", "—", "—", "X", "—", "X"],
        ["FR-06: Interactive WebGL Cartography", "X", "X", "X", "—", "X", "—"],
        ["FR-07: Audit PDF & IPCC Carbon Export", "—", "—", "—", "X", "—", "—"],
    ]
    story.append(_styled_table(tm_headers, tm_rows, [0.34, 0.11, 0.11, 0.11, 0.11, 0.11, 0.11], usable_w))
    story.append(Spacer(1, 6))

    # 4. Use Case UML & Detailed UC Description Table (with Tests & Constraints)
    story.append(Paragraph("4. Use Case UML &amp; Detailed Use Case Specifications", st_sec))
    _add_fig(story, "fig11_use_case_uml.png", "Figure 4.1: TerraShift AI Use Case UML Diagram (UC-1 through UC-6).", usable_w, max_h_mm=90)
    uc_desc_headers = ["UC ID & Actor", "Preconditions", "Main Flow Summary", "Acceptance Tests & Constraints"]
    uc_desc_rows = [
        ["UC-1: Detect Changes (Analyst)", "Valid WGS84 AOI; T1/T2 dates selected.", "Stream L2A COGs -> SCL mask -> Siamese + AlphaEarth + NDBI/NDVI guards -> clip GeoJSON.", "Test: 19/19 GT recalled, 0 Ctrl hits; Constraint: <2.0 s CPU, allow_synthetic=False."],
        ["UC-2: Inspect Layers (Analyst)", "Completed inference or corridor load.", "Toggle True Color, NDVI, NDBI, and posterior overlays on synchronized split-screen.", "Test: 60 FPS WebGL pan/zoom; Constraint: WCAG 2.1 AA >=4.5:1 contrast."],
        ["UC-3: Verify 7 Models (Analyst)", "Saudi benchmark scorecard loaded.", "Compare 7 architectures (Pooled/Macro F1), inspect Grad-CAM++ & 10-band attribution.", "Test: Leaderboard matches scorecard JSON; Constraint: Zero synthetic tensors."],
        ["UC-4: Carbon & PDF (Auditor)", "Vegetation/change polygons vectorized.", "Compute IPCC 4-pool (AGB/BGB/SOC/Dead Wood) + Delta_LST cooling -> export PDF.", "Test: PDF embeds STAC IDs & WGS84 area; Constraint: Exact shapely AOI clip."],
        ["UC-5: 2030 Forecast (Planner)", "Multi-epoch 2017–2024 archive.", "Run BFAST breakpoint slope detection -> project 2030 urban contagion rings.", "Test: Breakpoint p < 0.0001 verified; Constraint: Deterministic spline fit."],
        ["UC-6: Pair Lab & Alerts (Inspector)", "Custom T1/T2 GeoTIFFs or Watchlist.", "Upload custom pair or poll 5-day AWS STAC feed -> flag threshold breaches.", "Test: <2.0 s processing, <=500 MB RAM; Constraint: Pydantic schema check."],
    ]
    story.append(_styled_table(uc_desc_headers, uc_desc_rows, [0.18, 0.18, 0.32, 0.32], usable_w, font_sz=7.4))
    story.append(PageBreak())

    # 5. Context, Architecture, Sequence, DFD, State, Class & ER Diagrams
    story.append(Paragraph("5. System Context, Architecture, Sequence, DFD, State, Class &amp; ER Diagrams", st_sec))
    _add_fig(story, "fig8_system_context_diagram.png", "Figure 4.2: Level-0 System Context Diagram.", usable_w, max_h_mm=78)
    arch_tbl = ch4.sections[3].tables[0]
    story.append(_styled_table(arch_tbl.headers, arch_tbl.rows, arch_tbl.col_widths_frac, usable_w, font_sz=7.5))
    story.append(PageBreak())

    _add_fig(story, "fig12_sequence_dfd.png", "Figure 4.3: (a) End-to-End Inference Sequence Diagram and (b) Level-1 Data Flow Diagram (DFD).", usable_w, max_h_mm=85)
    _add_fig(story, "fig13_state_diagram.png", "Figure 4.4: Pipeline State Transition Diagram (SSE Telemetry & RFC 7807 Error States).", usable_w, max_h_mm=65)
    _add_fig(story, "fig14_class_er_diagrams.png", "Figure 4.5: (a) Backend ML/FastAPI Class Diagram and (b) Entity-Relationship (ER) Diagram.", usable_w, max_h_mm=85)

    doc = SimpleDocTemplate(str(out_pdf), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm)
    doc.build(story)
    print(f"Built {out_pdf.name}")


def build_assignment_6_term_paper() -> None:
    """Assignment 6: 2-Page IEEE Two-Column Conference Paper (24th IEEE L&T Conference EasyChair Submission)."""
    out_pdf = OUT_DIR / "Assignment6_Term_Paper_IEEE_LT2026.pdf"
    page_w, page_h = A4
    margin_lr = 15 * mm
    margin_tb = 16 * mm
    col_gap = 6 * mm
    col_w = (page_w - 2 * margin_lr - col_gap) / 2.0

    styles = getSampleStyleSheet()
    st_title = ParagraphStyle("IETitle", fontName="Helvetica-Bold", fontSize=15.8, leading=19.2, alignment=TA_CENTER, textColor=NAVY, spaceAfter=4)
    st_auth = ParagraphStyle("IEAuth", fontName="Helvetica", fontSize=9.0, leading=11.8, alignment=TA_CENTER, textColor=SLATE, spaceAfter=6)
    st_h1 = ParagraphStyle("IEH1", fontName="Helvetica-Bold", fontSize=9.8, leading=12.2, textColor=NAVY, spaceBefore=7, spaceAfter=3)
    st_h2 = ParagraphStyle("IEH2", fontName="Helvetica-BoldOblique", fontSize=9.0, leading=11.4, textColor=SLATE, spaceBefore=5, spaceAfter=2)
    st_body = ParagraphStyle("IEBody", fontName="Helvetica", fontSize=8.6, leading=11.3, alignment=TA_JUSTIFY, textColor=SLATE, spaceAfter=4)
    st_abs = ParagraphStyle("IEAbs", fontName="Helvetica-Bold", fontSize=8.4, leading=11.0, alignment=TA_JUSTIFY, textColor=SLATE, spaceAfter=4.5)
    st_eq = ParagraphStyle("IEEq", fontName="Courier-Bold", fontSize=7.4, leading=10.0, alignment=TA_CENTER, textColor=NAVY, spaceBefore=3, spaceAfter=4)
    st_ref = ParagraphStyle("IERef", fontName="Helvetica", fontSize=7.3, leading=9.5, leftIndent=14, firstLineIndent=-14, textColor=SLATE, spaceAfter=2.2)

    top_h = 33 * mm
    frame_top = Frame(margin_lr, page_h - margin_tb - top_h, page_w - 2 * margin_lr, top_h, id="top", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    col_h_p1 = page_h - 2 * margin_tb - top_h - 2 * mm
    f1_p1 = Frame(margin_lr, margin_tb, col_w, col_h_p1, id="c1p1", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    f2_p1 = Frame(margin_lr + col_w + col_gap, margin_tb, col_w, col_h_p1, id="c2p1", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    col_h_pn = page_h - 2 * margin_tb
    f1_pn = Frame(margin_lr, margin_tb, col_w, col_h_pn, id="c1pn", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    f2_pn = Frame(margin_lr + col_w + col_gap, margin_tb, col_w, col_h_pn, id="c2pn", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    doc = BaseDocTemplate(str(out_pdf), pagesize=A4)
    doc.addPageTemplates([
        PageTemplate(id="FirstPage", frames=[frame_top, f1_p1, f2_p1]),
        PageTemplate(id="LaterPages", frames=[f1_pn, f2_pn]),
    ])

    from reportlab.platypus import FrameBreak, NextPageTemplate
    story = []
    story.append(Paragraph("TerraShift AI: Physics-Guided Siamese and AlphaEarth Fusion for Desert Land-Surface Monitoring in Saudi Arabia", st_title))
    story.append(Paragraph(
        "Omar Ayyash (S22107722), Hamzah Majid (S23108336), and Dr. Passent<br/>"
        "<i>Department of Computer Science, College of Engineering, Effat University, Jeddah, Saudi Arabia</i><br/>"
        "24th International IEEE Learning and Technology Conference (L&amp;T), Effat University",
        st_auth,
    ))
    story.append(NextPageTemplate("LaterPages"))
    story.append(FrameBreak())

    story.append(Paragraph(
        "<b><i>Abstract:</i> Large-scale urban construction and afforestation under Saudi Vision 2030 require automated satellite "
        "monitoring across arid terrain. However, untuned Siamese convolutional networks and global Earth-observation foundation models "
        "produce high false-alarm rates over bright limestone regolith, shifting sand dunes, and coastal sabkha mudflats. This paper "
        "presents the system analysis, literature review, and verified two-tier architecture of TerraShift AI (v6.1), which combines "
        "Siamese U-Net spatial boundaries, Google AlphaEarth V1 (64-D) annual embeddings, and Sentinel-2 Level-2A (L2A) short-wave "
        "infrared spectral guards. Evaluated under a strict localization-aware 1-to-1 bipartite matching protocol across 91.19 km² in "
        "four Saudi corridors (Riyadh ROSHN Sedra, Jeddah North Obhur, Al-Jouf Wadi As-Sirhan, and held-out Al-Kharj; 19 events and "
        "4 Negative Control Zones; allow_synthetic=False), TerraShift v6.0 Hybrid achieves 79.2% Pooled Event F1 (82.5% Macro F1), "
        "100.0% Recall (19/19), 0 desert control-zone hits, and a 91.2% false-alarm reduction (114 down to 10 false positives), running "
        "in 1.485 s within 301 MB RAM on a standard CPU at $0 cloud GPU cost.</b>",
        st_abs,
    ))
    story.append(Paragraph(
        "<b><i>Index Terms:</i> Satellite change detection, Earth observation, Urban development monitoring, Geospatial artificial intelligence, Sentinel-2.</b>",
        st_body,
    ))

    story.append(Paragraph("I. INTRODUCTION &amp; SYSTEM ANALYSIS PROPOSAL", st_h1))
    story.append(Paragraph(
        "Under Saudi Vision 2030 and the Saudi Green Initiative (SGI), major developments such as ROSHN residential communities, NEOM, "
        "Red Sea Global, and Qiddiya alter hundreds of square kilometers of desert each year [20]. Contracted drone and field surveys "
        "cost roughly $1,200/km² and take 4 to 6 weeks to schedule and process. By contrast, European Space Agency (ESA) Copernicus "
        "Sentinel-2 L2A satellites provide free 10-meter multispectral imagery every five days [11]. Even with free imagery, deep-learning "
        "change detectors trained on temperate datasets fail in hyper-arid regions (surface albedo alpha &gt; 0.45) because fresh concrete "
        "and bare desert limestone share nearly identical visible reflectance.",
        st_body,
    ))
    story.append(Paragraph(
        "Our Phase 1 system analysis (a nine-block Business Model Canvas [15] and a five-dimension Feasibility Study) defines TerraShift AI "
        "as a zero-GPU, browser-based monitoring platform for municipal planners (ROSHN and RCRC), agricultural auditors (MEWA and SGI), "
        "and environmental compliance inspectors (NCEC). Replacing $1,200/km² drone flights with sub-2-second CPU processing reduces unit "
        "monitoring costs by over 95% and supports UN Sustainable Development Goals 9, 11, 13, and 15.",
        st_body,
    ))

    story.append(Paragraph("II. LITERATURE REVIEW &amp; RESEARCH GAPS", st_h1))
    story.append(Paragraph(
        "Bi-temporal convolutional models such as Fully Convolutional Siamese networks (FC-EF, FC-Siam-Conc, FC-Siam-Diff) [3, 4], "
        "STANet [5], and ChangeFormer [6] perform well on temperate RGB benchmarks. Without short-wave infrared (SWIR) physical checks, "
        "however, their encoders react strongly to seasonal sun-angle and dust-albedo shifts across the Arabian Peninsula.",
        st_body,
    ))
    story.append(Paragraph(
        "Global models hosted on Google Earth Engine (GEE) [12] offer broader context: Dynamic World V1 [2] outputs 10 m land-cover "
        "probabilities, and AlphaEarth Foundations V1 [1, 7] compresses multi-sensor data into 64-D annual vectors. Our audit shows "
        "that standalone AlphaEarth triggers 90 false alarms (23 inside empty desert control zones; 27.0% Pooled F1), while Dynamic World "
        "misses 68.4% of desert grading (19.7% F1). Spectral indices (NDBI [8] and NDVI [9]), BFAST breakpoint analysis [10], IPCC "
        "Tier-1 carbon accounting [13], and Grad-CAM++ [14] address these gaps (Table I).",
        st_body,
    ))

    gap_headers = ["Gap", "Existing Limitation", "TerraShift AI Solution"]
    gap_rows = [
        ["Desert FPs", "Siamese & AlphaEarth trigger 90 to 114 FPs on sand/sabkha.", "Hybrid + directional L2A guards cut FPs by 91.2% (0 Ctrl)."],
        ["Cadence", "AlphaEarth updates annually; inspectors wait 12 months.", "Tier-1 Annual Hybrid + Tier-2 5-Day STAC autonomy."],
        ["Geometry", "UTM window expansion inflates AOI area >100%.", "Exact WGS84 shapely clip + pyproj.Geod ellipsoidal area."],
    ]
    story.append(_styled_table(gap_headers, gap_rows, [0.18, 0.41, 0.41], col_w, font_sz=6.9))
    story.append(Spacer(1, 3))

    story.append(Paragraph("III. TWO-TIER HYBRID METHODOLOGY", st_h1))
    story.append(Paragraph("<i>A. Spectral Physics &amp; Foundation Fusion</i>", st_h2))
    story.append(Paragraph(
        "From co-registered 6-band Sentinel-2 L2A reflectance tensors (B02, B03, B04, B08, B11, B12) cloud-masked via the Scene "
        "Classification Layer (SCL) and unit-normalized 64-D Google AlphaEarth embeddings E_T1 and E_T2, we compute physical indices "
        "and cosine embedding distance:",
        st_body,
    ))
    story.append(Paragraph("NDBI = (B11 - B08)/(B11 + B08 + eps) ;  NDVI = (B08 - B04)/(B08 + B04 + eps)", st_eq))
    story.append(Paragraph("D_AE = 1 - &lt;E_T1, E_T2&gt; / (||E_T1||_2 * ||E_T2||_2)", st_eq))
    story.append(Paragraph(
        "Tier 1 (TerraShift v6.0 Hybrid) intersects Siamese U-Net change probability P_siam &gt;= tau_s with AlphaEarth distance D_AE &gt;= tau_a "
        "and directional physical guards (Delta_NDBI &gt;= +0.025 or |Delta_NDVI| &gt;= 0.12). Tier 2 (TerraShift v5.1 Tactical) bypasses annual "
        "GEE dependencies to run directly on 5-day AWS OGC STAC v1.0.0 [19] streams.",
        st_body,
    ))

    story.append(Paragraph("<i>B. Geodesic Clipping &amp; Bipartite Evaluation</i>", st_h2))
    story.append(Paragraph(
        "To remove ~0.2% UTM grid-convergence inflation, every vectorized polygon P is clipped to the exact WGS84 AOI bounding box before "
        "ellipsoidal area integration. Evaluation uses a Localization-Aware Greedy 1-to-1 Bipartite Matching Protocol requiring both physical "
        "coverage (Area(P cap G) &gt;= 3,500 m² or RoC &gt;= 0.08) and localization purity (PoC &gt;= 0.15 and IoU &gt;= 0.05, or PoC &gt;= 0.30). "
        "BFAST 2017 to 2024 breakpoints [10] and IPCC Tier-1 4-pool carbon and Delta_LST cooling [13] extend outputs into 2030 planning.",
        st_body,
    ))
    _add_fig(story, "fig8_system_context_diagram.png", "Fig. 1. TerraShift AI Level-0 System Context & Data Flow Architecture.", col_w, max_h_mm=38)

    story.append(Paragraph("IV. VERIFIED SAUDI BENCHMARK RESULTS", st_h1))
    story.append(Paragraph(
        "All seven models were evaluated on authentic Sentinel-2 L2A and Google Earth Engine data (allow_synthetic=False) across "
        "91.19 km² in four Saudi regions: Riyadh ROSHN Sedra (17.88 km², 5 GT), Jeddah North Obhur coastal sabkha (18.31 km², 5 GT), Al-Jouf "
        "center-pivot irrigation (26.82 km², 5 GT), and the frozen-hyperparameter held-out Al-Kharj Industrial corridor (28.18 km², 4 GT). "
        "Table II and Fig. 2 present the benchmark leaderboard.",
        st_body,
    ))

    lb_headers = ["Model Architecture", "Pooled F1", "Macro F1", "Recall", "FPs (Ctrl)"]
    lb_rows = [
        ["1. TerraShift v6.0 Hybrid", "79.2%", "82.5%", "100%", "10 (0)"],
        ["2. TerraShift v5.1 Tactical", "53.5%", "64.1%", "100%", "33 (0)"],
        ["3. Google AlphaEarth Alone", "27.0%", "31.4%", "89.5%", "90 (23)"],
        ["4. Spectral Physics Alone", "26.5%", "26.7%", "94.7%", "99 (1)"],
        ["5. Untuned Siamese U-Net", "23.8%", "25.3%", "94.7%", "114 (5)"],
        ["6. Google Dynamic World", "19.7%", "27.9%", "31.6%", "36 (6)"],
        ["7. AlphaEarth + DW Comb.", "16.3%", "25.9%", "21.1%", "26 (4)"],
    ]
    story.append(_styled_table(lb_headers, lb_rows, [0.38, 0.16, 0.16, 0.14, 0.16], col_w, font_sz=6.8))
    story.append(Spacer(1, 2))
    _add_fig(story, "fig5_leaderboard_pooled_vs_macro.png", "Fig. 2. Pooled vs. Macro Event F1 and False Alarm / Desert Control Hits.", col_w, max_h_mm=39)
    _add_fig(story, "fig1_riyadh_multimodal_plate.png", "Fig. 3. Riyadh ROSHN Sedra multi-modal forensic plate (83.3% Hybrid F1, 0 Ctrl FPs).", col_w, max_h_mm=40)
    _add_fig(story, "fig6_localization_sensitivity_curve.png", "Fig. 4. Localization strictness sweep (Relaxed -> Strict) & per-corridor precision.", col_w, max_h_mm=38)

    story.append(Paragraph("V. DISCUSSION, GOVERNANCE &amp; CONCLUSION", st_h1))
    story.append(Paragraph(
        "TerraShift v6.0 Hybrid achieves 83.3% F1 in Riyadh, 90.9% F1 in Jeddah coastal sabkha, 71.4% F1 in Al-Jouf agriculture, and 84.2% F1 "
        "(100% Recall) on held-out Al-Kharj without hyperparameter tuning. CPU inference completes in 1.485 s within 301 MB RAM across a "
        "seven-workspace WCAG 2.1 AA [18] Next.js 16 and MapLibre GL web app. Operating at 10 m GSD preserves citizen privacy by physics "
        "and supports KSA PDPL [21] sovereign cloud hosting alongside Grad-CAM++ [14] analyst review. Future work will fuse Sentinel-1 SAR "
        "coherence for dust-storm coverage and connect directly to municipal cadastres.",
        st_body,
    ))

    story.append(Paragraph("REFERENCES", st_h1))
    for idx, (_, rtxt) in enumerate(IEEE_REFERENCES[:14], 1):
        story.append(Paragraph(f"[{idx}] {xml_escape(rtxt)}", st_ref))

    doc.build(story)
    print(f"Built {out_pdf.name}")


if __name__ == "__main__":
    build_assignment_4_srs()
    build_assignment_6_term_paper()

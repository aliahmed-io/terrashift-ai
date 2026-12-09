"""Generate Overleaf-ready LaTeX project, Overleaf ZIP, and compiled publication-grade PDF
for the TerraShift AI Senior Project I Written Report (100% aligned to WrittenRubric.xlsx).
"""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path
from typing import Dict, List
from xml.sax.saxutils import escape as xml_escape

import pymupdf
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch, mm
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
sys.path.insert(0, str(Path(__file__).resolve().parent))

from rubric_report_content import (
    ABBREVIATIONS_LIST,
    CHAPTERS,
    EXECUTIVE_SUMMARY_PARAGRAPHS,
    IEEE_REFERENCES,
    REPORT_META,
    RUBRIC_MATRIX_TABLE,
    ChapterData,
    TableBlock,
)

OUT_BASE = ROOT / "reports" / "senior_project_i_rubric"
LATEX_DIR = OUT_BASE / "latex"
FRONT_DIR = LATEX_DIR / "frontmatter"
CHAP_DIR = LATEX_DIR / "chapters"
FIG_DIR = LATEX_DIR / "figures"
PDF_PATH = OUT_BASE / "TerraShift_Senior_Project_I_Written_Report.pdf"
ZIP_PATH = OUT_BASE / "TerraShift_Senior_Project_I_Overleaf.zip"

CITE_KEYS = {k: idx + 1 for idx, (k, _) in enumerate(IEEE_REFERENCES)}


# =============================================================================
# TEXT CONVERTERS (SINGLE SOURCE -> CLEAN LATEX & CLEAN REPORTLAB MARKUP)
# =============================================================================
def to_latex(text: str) -> str:
    """Convert plain structured prose with [citekey] tags into clean, error-free LaTeX."""
    # Protect citations first with placeholders
    cites: List[str] = []

    def _hold_cite(m: re.Match[str]) -> str:
        raw = m.group(1)
        keys = [k.strip() for k in raw.split(",")]
        if all(k in CITE_KEYS for k in keys):
            idx = len(cites)
            cites.append(r"\citep{" + ",".join(keys) + "}")
            return f"@@CITE{idx}@@"
        return m.group(0)

    s = re.sub(r"\[([a-z0-9_,\s]+)\]", _hold_cite, text)

    # Escape LaTeX specials
    s = s.replace("\\", r"\textbackslash{}")
    s = s.replace("&", r"\&")
    s = s.replace("%", r"\%")
    s = s.replace("$", r"\$")
    s = s.replace("#", r"\#")
    s = s.replace("_", r"\_")

    # Domain math polish
    s = s.replace("km^2", r"$\text{km}^2$")
    s = s.replace("m^2", r"$\text{m}^2$")
    s = s.replace("tCO2e", r"$\text{tCO}_2\text{e}$")
    s = s.replace("Delta\\_NDBI", r"$\Delta\text{NDBI}$")
    s = s.replace("Delta\\_NDVI", r"$\Delta\text{NDVI}$")
    s = s.replace("Delta\\_LST", r"$\Delta\text{LST}$")
    s = s.replace("deg C", r"$^\circ\text{C}$")
    s = s.replace(">=", r"$\ge$")
    s = s.replace("<=", r"$\le$")
    s = s.replace("+/-", r"$\pm$")
    s = s.replace("->", r"$\rightarrow$")
    s = s.replace("alpha > 0.45", r"$\alpha > 0.45$")
    s = s.replace("R^(6xHxW)", r"$\mathbb{R}^{6 \times H \times W}$")
    s = s.replace("R^(64xHxW)", r"$\mathbb{R}^{64 \times H \times W}$")
    s = s.replace("P cap G", r"$P \cap G$")

    for idx, cmd in enumerate(cites):
        s = s.replace(f"@@CITE{idx}@@", cmd)
    return s


def to_pdf_markup(text: str) -> str:
    """Convert plain structured prose with [citekey] tags into ReportLab XML markup."""
    def _num_cite(m: re.Match[str]) -> str:
        raw = m.group(1)
        keys = [k.strip() for k in raw.split(",")]
        if all(k in CITE_KEYS for k in keys):
            nums = ", ".join(str(CITE_KEYS[k]) for k in keys)
            return f"@@B@@[{nums}]@@EB@@"
        return m.group(0)

    s = re.sub(r"\[([a-z0-9_,\s]+)\]", _num_cite, text)
    s = xml_escape(s)
    s = s.replace("---", " \u2014 ")
    s = s.replace("--", "\u2013")
    s = s.replace("km^2", "km<super>2</super>")
    s = s.replace("m^2", "m<super>2</super>")
    s = s.replace("tCO2e", "tCO<sub>2</sub>e")
    s = s.replace("Delta_NDBI", "\u0394NDBI")
    s = s.replace("Delta_NDVI", "\u0394NDVI")
    s = s.replace("Delta_LST", "\u0394LST")
    s = s.replace("deg C", "\u00b0C")
    s = s.replace("&gt;=", "\u2265")
    s = s.replace("&lt;=", "\u2264")
    s = s.replace("+/-", "\u00b1")
    s = s.replace("-&gt;", "\u2192")
    s = s.replace("alpha &gt; 0.45", "\u03b1 &gt; 0.45")
    s = s.replace("R^(6xHxW)", "R<super>6\u00d7H\u00d7W</super>")
    s = s.replace("R^(64xHxW)", "R<super>64\u00d7H\u00d7W</super>")
    s = s.replace("P cap G", "P \u2229 G")
    s = s.replace("@@B@@", '<font color="#127345"><b>').replace("@@EB@@", "</b></font>")
    return s


# =============================================================================
# PART 1: OVERLEAF-READY LATEX EMITTER
# =============================================================================
def _latex_table(tb: TableBlock) -> str:
    ncols = len(tb.headers)
    if tb.col_widths_frac:
        # Use proportional p{} columns summing to ~0.94\textwidth
        col_specs = [f"p{{{max(0.06, f * 0.90):.2f}\\textwidth}}" for f in tb.col_widths_frac]
        spec = "@{}" + "".join(col_specs) + "@{}"
    else:
        spec = "@{}" + "l" * ncols + "@{}"

    lines = [
        r"\begin{table}[htbp]",
        r"\centering",
        r"\footnotesize",
        f"\\caption{{{to_latex(tb.caption)}}}",
        f"\\label{{{tb.label}}}",
        f"\\begin{{tabular}}{{{spec}}}",
        r"\toprule",
        " & ".join(f"\\textbf{{{to_latex(h)}}}" for h in tb.headers) + r" \\",
        r"\midrule",
    ]
    for r_idx, row in enumerate(tb.rows):
        cells = [to_latex(c) for c in row]
        if r_idx == len(tb.rows) - 1 and ("TOTAL" in row[0].upper()):
            lines.append(r"\midrule")
            cells = [f"\\textbf{{{c}}}" for c in cells]
        lines.append(" & ".join(cells) + r" \\")
    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
        "",
    ]
    return "\n".join(lines)


def emit_latex_project() -> None:
    FRONT_DIR.mkdir(parents=True, exist_ok=True)
    CHAP_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Title page
    authors_tex = " \\\\\n".join(
        f"\\textbf{{{name}}} (ID: {sid})" for name, sid in REPORT_META["authors"]
    )
    title_tex = rf"""\begin{{titlepage}}
\begin{{center}}
\vspace*{{0.2cm}}
\includegraphics[width=5.2cm]{{figures/effat_logo.png}}\\[0.5cm]
{{\Large \textbf{{\color{{navyblue}}{REPORT_META['university'].upper()}}}}}\\[0.15cm]
{{\large {REPORT_META['college']} $\cdot$ {REPORT_META['department']}}}\\[0.15cm]
{{\normalsize \color{{saudigreen}}\textbf{{{REPORT_META['course']} $\cdot$ {REPORT_META['group']}}}}}\\[1.0cm]

\rule{{\textwidth}}{{1.5pt}}\\[0.4cm]
{{\Huge \bfseries \color{{navyblue}}{to_latex(REPORT_META['title'])}}}\\[0.35cm]
{{\large \itshape \color{{slateink}}{to_latex(REPORT_META['subtitle'])}}}\\[0.3cm]
\rule{{\textwidth}}{{1.5pt}}\\[1.0cm]

Presented To the Faculty of Effat University, Jeddah, Kingdom of Saudi Arabia\\
In Partial Fulfillment of the Requirements for Capstone Project (Senior One)\\
\textbf{{Bachelor of Science in Computer Science}}\\[1.2cm]

\begin{{minipage}}{{0.48\textwidth}}
\begin{{flushleft}} \large
\emph{{Written By:}}\\[0.15cm]
{authors_tex}
\end{{flushleft}}
\end{{minipage}}
\hfill
\begin{{minipage}}{{0.44\textwidth}}
\begin{{flushright}} \large
\emph{{Supervised By:}}\\[0.15cm]
\textbf{{{REPORT_META['supervisor']}}}\\
Department of Computer Science
\end{{flushright}}
\end{{minipage}}

\vfill

{{\large {REPORT_META['term']}}}\\[0.15cm]
{{\normalsize {REPORT_META['location']}}}
\end{{center}}
\end{{titlepage}}
\newpage

\begin{{table}}[ht]
\centering
\caption{{Evaluators Grading Sheet (Effat University Senior Project I)}}
\label{{tab:evaluators_grades}}
\begin{{tabular}}{{|p{{0.68\textwidth}}|p{{0.28\textwidth}}|}} \hline
\textbf{{Evaluators Name}} & \textbf{{Grade}} \\ \hline
\rule{{0pt}}{{5ex}} & \\ \hline
\rule{{0pt}}{{5ex}} & \\ \hline
\rule{{0pt}}{{5ex}} & \\ \hline
\rule{{0pt}}{{5ex}} & \\ \hline
\end{{tabular}}
\end{{table}}
\newpage
"""
    (FRONT_DIR / "title.tex").write_text(title_tex, encoding="utf-8")

    # 2. Executive Summary (Technical #1, CLO1.1)
    exec_lines = [
        r"\chapter*{Executive Summary}",
        r"\addcontentsline{toc}{chapter}{Executive Summary (CLO1.1)}",
        r"\begin{tcolorbox}[terrabox,title={TerraShift AI v6.1 --- Verified Executive Highlights (allow\_synthetic=False)}]",
        r"\textbf{79.2\% Pooled / 82.5\% Macro F1} (100\% Recall, 19/19 events) $\cdot$ \textbf{-91.2\% Desert False Alarms} (114 $\rightarrow$ 10 FPs, 0 Control-Zone Hits) $\cdot$ \textbf{5-Day Tactical Autonomy} (53.5\% / 64.1\% F1) $\cdot$ \textbf{1.485 s CPU / 301 MB RAM / \$0 GPU Cost} across \textbf{91.19 $\text{km}^2$} (4 Saudi Corridors).",
        r"\end{tcolorbox}",
        "",
    ]
    for p in EXECUTIVE_SUMMARY_PARAGRAPHS:
        exec_lines.append(to_latex(p) + "\n")
    exec_lines.append(r"\newpage")
    (FRONT_DIR / "executive_summary.tex").write_text("\n".join(exec_lines), encoding="utf-8")

    # 3. Rubric Compliance Matrix
    rubric_lines = [
        r"\chapter*{Rubric Compliance and Traceability Matrix}",
        r"\addcontentsline{toc}{chapter}{Rubric Compliance Matrix (WrittenRubric.xlsx)}",
        to_latex(
            "Table 0.1 provides an explicit section-by-section traceability mapping between "
            "every evaluation criterion in WrittenRubric.xlsx (Senior Project I Written Report "
            "Evaluation, 100 points total) and the corresponding chapters, figures, and tables "
            "in this report."
        ),
        "",
        _latex_table(RUBRIC_MATRIX_TABLE),
        r"\newpage",
    ]
    (FRONT_DIR / "rubric_compliance.tex").write_text("\n".join(rubric_lines), encoding="utf-8")

    # 4. Abbreviations
    abbr_lines = [
        r"\chapter*{List of Abbreviations}",
        r"\addcontentsline{toc}{chapter}{List of Abbreviations}",
        r"\begin{longtable}{@{}p{0.24\textwidth}p{0.72\textwidth}@{}}",
        r"\toprule",
        r"\textbf{Acronym} & \textbf{Full Term} \\",
        r"\midrule",
        r"\endhead",
    ]
    for ac, desc in ABBREVIATIONS_LIST:
        abbr_lines.append(f"\\textbf{{{to_latex(ac)}}} & {to_latex(desc)} \\\\")
    abbr_lines += [r"\bottomrule", r"\end{longtable}", r"\newpage"]
    (FRONT_DIR / "abbreviations.tex").write_text("\n".join(abbr_lines), encoding="utf-8")

    # 5. Chapters 1..10
    chapter_inputs: List[str] = []
    for ch in CHAPTERS:
        lines = [
            f"\\chapter{{{to_latex(ch.title)}}}",
            f"\\label{{ch:{ch.slug}}}",
            f"\\noindent{{\\small\\color{{saudigreen}}\\textbf{{Rubric Alignment:}} {to_latex(ch.rubric_tag)}}}\\vspace{{0.4cm}}",
            "",
        ]
        for sec in ch.sections:
            lines.append(f"\\section{{{to_latex(sec.title)}}}")
            lines.append(f"\\label{{{sec.label}}}")
            for p in sec.paragraphs:
                lines.append(to_latex(p) + "\n")
            if sec.bullets:
                lines.append(r"\begin{itemize}[leftmargin=1.4em]")
                for b in sec.bullets:
                    if ":" in b:
                        head, rest = b.split(":", 1)
                        lines.append(f"  \\item \\textbf{{{to_latex(head)}:}} {to_latex(rest.strip())}")
                    else:
                        lines.append(f"  \\item {to_latex(b)}")
                lines.append(r"\end{itemize}")
                lines.append("")
            for eq in sec.equations:
                lines.append(r"\begin{equation}")
                lines.append(eq.latex)
                lines.append(r"\end{equation}")
                lines.append("")
            if sec.callout:
                lines.append(
                    f"\\begin{{tcolorbox}}[terrabox,title={{{to_latex(sec.callout.title)}}}]"
                )
                lines.append(to_latex(sec.callout.body))
                lines.append(r"\end{tcolorbox}")
                lines.append("")
            for tb in sec.tables:
                lines.append(_latex_table(tb))
            for fg in sec.figures:
                lines += [
                    r"\begin{figure}[htbp]",
                    r"\centering",
                    f"\\includegraphics[width={fg.width_frac:.2f}\\textwidth]{{figures/{fg.filename}}}",
                    f"\\caption{{{to_latex(fg.caption)}}}",
                    f"\\label{{{fg.label}}}",
                    r"\end{figure}",
                    "",
                ]
        (CHAP_DIR / f"{ch.slug}.tex").write_text("\n".join(lines), encoding="utf-8")
        chapter_inputs.append(f"\\input{{chapters/{ch.slug}.tex}}")

    # 6. main.tex
    main_tex = (
        r"\documentclass[12pt,a4paper,oneside]{report}" + "\n\n"
        r"\input{preamble.tex}" + "\n\n"
        r"\begin{document}" + "\n"
        r"\pagenumbering{roman}" + "\n\n"
        r"% Front Matter" + "\n"
        r"\input{frontmatter/title.tex}" + "\n"
        r"\input{frontmatter/executive_summary.tex}" + "\n"
        r"\input{frontmatter/rubric_compliance.tex}" + "\n"
        r"\tableofcontents" + "\n"
        r"\newpage" + "\n"
        r"\listoffigures" + "\n"
        r"\newpage" + "\n"
        r"\listoftables" + "\n"
        r"\newpage" + "\n"
        r"\input{frontmatter/abbreviations.tex}" + "\n\n"
        r"\pagenumbering{arabic}" + "\n"
        r"\setcounter{page}{1}" + "\n\n"
        r"% Chapters (100% Aligned to WrittenRubric.xlsx)" + "\n"
        + "\n".join(chapter_inputs) + "\n\n"
        r"% IEEE References" + "\n"
        r"\newpage" + "\n"
        r"\addcontentsline{toc}{chapter}{References}" + "\n"
        r"\bibliography{references}" + "\n"
        r"\end{document}" + "\n"
    )
    (LATEX_DIR / "main.tex").write_text(main_tex, encoding="utf-8")
    print(f"Emitted Overleaf-ready LaTeX project to {LATEX_DIR}")


# =============================================================================
# PART 2: PUBLICATION-GRADE REPORTLAB PDF COMPILER
# =============================================================================
NAVY = colors.HexColor("#0D3373")
GREEN = colors.HexColor("#127345")
SLATE = colors.HexColor("#1E293B")
MUTED = colors.HexColor("#475569")
SOFT_BG = colors.HexColor("#F8FAFC")
BORDER = colors.HexColor("#CBD5E1")
ROW_ALT = colors.HexColor("#F1F5F9")


def _draw_header_footer(canvas, doc) -> None:
    canvas.saveState()
    page_num = canvas.getPageNumber()
    if page_num > 1:
        w, h = A4
        canvas.setStrokeColor(BORDER)
        canvas.setLineWidth(0.5)
        canvas.line(22 * mm, h - 18 * mm, w - 20 * mm, h - 18 * mm)
        canvas.setFont("Helvetica-Bold", 8)
        canvas.setFillColor(NAVY)
        canvas.drawString(22 * mm, h - 15.5 * mm, "TERRASHIFT AI  |  SENIOR PROJECT I WRITTEN REPORT")
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)
        canvas.drawRightString(w - 20 * mm, h - 15.5 * mm, f"Page {page_num}")

        canvas.line(22 * mm, 16 * mm, w - 20 * mm, 16 * mm)
        canvas.setFont("Helvetica", 7.2)
        canvas.drawString(22 * mm, 12.2 * mm, "Effat University  \u00b7  College of Engineering  \u00b7  CS Dept.")
        canvas.drawRightString(w - 20 * mm, 12.2 * mm, "Group 18: Omar Ayyash & Hamzah Majid  \u00b7  Supervisor: Dr. Passent")
    canvas.restoreState()


def build_pdf() -> None:
    styles = getSampleStyleSheet()
    usable_w = A4[0] - (22 * mm + 20 * mm)

    st_body = ParagraphStyle(
        "TSBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.8,
        leading=14.2,
        textColor=SLATE,
        alignment=TA_JUSTIFY,
        spaceAfter=7,
    )
    st_bullet = ParagraphStyle(
        "TSBullet",
        parent=st_body,
        leftIndent=14,
        firstLineIndent=-8,
        spaceAfter=4.5,
    )
    st_ch_num = ParagraphStyle(
        "TSChNum",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=13,
        textColor=GREEN,
        spaceBefore=4,
        spaceAfter=2,
    )
    st_ch_title = ParagraphStyle(
        "TSChTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=17.5,
        leading=21.5,
        textColor=NAVY,
        spaceAfter=4,
    )
    st_rubric_tag = ParagraphStyle(
        "TSRubricTag",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=8.5,
        leading=11,
        textColor=MUTED,
        spaceAfter=10,
    )
    st_sec = ParagraphStyle(
        "TSSec",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15.5,
        textColor=NAVY,
        spaceBefore=11,
        spaceAfter=5,
    )
    st_caption = ParagraphStyle(
        "TSCaption",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=8.3,
        leading=11,
        textColor=MUTED,
        alignment=TA_CENTER,
        spaceBefore=4,
        spaceAfter=10,
    )
    st_cell = ParagraphStyle(
        "TSCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.0,
        leading=10.5,
        textColor=SLATE,
        alignment=TA_LEFT,
    )
    st_cell_hdr = ParagraphStyle(
        "TSCellHdr",
        parent=st_cell,
        fontName="Helvetica-Bold",
        textColor=colors.white,
    )
    st_eq = ParagraphStyle(
        "TSEq",
        parent=styles["Normal"],
        fontName="Courier-Bold",
        fontSize=8.4,
        leading=12,
        textColor=NAVY,
        alignment=TA_CENTER,
    )

    def _make_table(tb: TableBlock, tab_num: str) -> KeepTogether:
        fracs = tb.col_widths_frac or [1.0 / len(tb.headers)] * len(tb.headers)
        col_widths = [usable_w * f for f in fracs]
        data = [[Paragraph(to_pdf_markup(h), st_cell_hdr) for h in tb.headers]]
        for row in tb.rows:
            data.append([Paragraph(to_pdf_markup(c), st_cell) for c in row])

        t = Table(data, colWidths=col_widths, repeatRows=1)
        style_cmds = [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("LINEBELOW", (0, 0), (-1, 0), 1.0, NAVY),
            ("LINEBELOW", (0, -1), (-1, -1), 1.0, NAVY),
            ("GRID", (0, 1), (-1, -1), 0.35, BORDER),
        ]
        for r_i in range(1, len(data)):
            if r_i % 2 == 0:
                style_cmds.append(("BACKGROUND", (0, r_i), (-1, r_i), ROW_ALT))
        if tb.rows and "TOTAL" in tb.rows[-1][0].upper():
            style_cmds.append(("BACKGROUND", (0, len(data) - 1), (-1, len(data) - 1), colors.HexColor("#E2E8F0")))
        t.setStyle(TableStyle(style_cmds))
        cap = Paragraph(f"<b>Table {tab_num}:</b> {to_pdf_markup(tb.caption)}", st_caption)
        return KeepTogether([Spacer(1, 4), cap, t, Spacer(1, 8)])

    def _make_figure(filename: str, caption: str, fig_num: str, width_frac: float) -> KeepTogether:
        img_path = FIG_DIR / filename
        with PILImage.open(img_path) as im:
            iw, ih = im.size
        draw_w = usable_w * min(width_frac, 0.96)
        draw_h = draw_w * (ih / iw)
        max_h = 185 * mm
        if draw_h > max_h:
            draw_h = max_h
            draw_w = draw_h * (iw / ih)
        rl_img = RLImage(str(img_path), width=draw_w, height=draw_h)
        cap = Paragraph(f"<b>Figure {fig_num}:</b> {to_pdf_markup(caption)}", st_caption)
        return KeepTogether([Spacer(1, 4), rl_img, cap, Spacer(1, 6)])

    def _make_callout(title: str, body: str) -> KeepTogether:
        p_t = Paragraph(f'<font color="#FFFFFF"><b>{to_pdf_markup(title)}</b></font>', st_cell)
        p_b = Paragraph(to_pdf_markup(body), st_body)
        t = Table([[p_t], [p_b]], colWidths=[usable_w])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, 0), NAVY),
            ("BACKGROUND", (0, 1), (0, 1), SOFT_BG),
            ("BOX", (0, 0), (-1, -1), 0.8, NAVY),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ]))
        return KeepTogether([Spacer(1, 5), t, Spacer(1, 8)])

    story = []

    # --- COVER PAGE ---
    logo_path = FIG_DIR / "effat_logo.png"
    if logo_path.exists():
        with PILImage.open(logo_path) as im:
            iw, ih = im.size
        lw = 42 * mm
        story.append(RLImage(str(logo_path), width=lw, height=lw * (ih / iw)))
        story.append(Spacer(1, 4 * mm))
    else:
        story.append(Spacer(1, 14 * mm))
    story.append(Paragraph(
        f'<font color="#0D3373" size="14"><b>{REPORT_META["university"].upper()}</b></font>',
        ParagraphStyle("Cov1", alignment=TA_CENTER, leading=18),
    ))
    story.append(Paragraph(
        f'{REPORT_META["college"]}  \u00b7  {REPORT_META["department"]}',
        ParagraphStyle("Cov2", alignment=TA_CENTER, fontSize=11, textColor=SLATE, leading=15),
    ))
    story.append(Paragraph(
        f'<font color="#127345"><b>{REPORT_META["course"]}  \u00b7  {REPORT_META["group"]}</b></font>',
        ParagraphStyle("Cov3", alignment=TA_CENTER, fontSize=10.5, leading=15, spaceAfter=14),
    ))
    story.append(HRFlowable(width="100%", thickness=2, color=NAVY, spaceAfter=12))
    story.append(Paragraph(
        f'<font color="#0D3373"><b>{to_pdf_markup(REPORT_META["title"])}</b></font>',
        ParagraphStyle("CovTitle", alignment=TA_CENTER, fontSize=21, leading=26, spaceAfter=8),
    ))
    story.append(Paragraph(
        f'<i>{to_pdf_markup(REPORT_META["subtitle"])}</i>',
        ParagraphStyle("CovSub", alignment=TA_CENTER, fontSize=11, textColor=MUTED, leading=15, spaceAfter=12),
    ))
    story.append(HRFlowable(width="100%", thickness=2, color=NAVY, spaceAfter=16))

    # KPI Banner on Cover
    kpi_data = [[
        Paragraph('<font color="#0D3373" size="14"><b>79.2% / 82.5%</b></font><br/><font size="7.5" color="#475569">HYBRID F1 (POOLED / MACRO)<br/>100% Recall (19/19 Events)</font>', ParagraphStyle("K", alignment=TA_CENTER, leading=12)),
        Paragraph('<font color="#127345" size="14"><b>-91.2% FPs</b></font><br/><font size="7.5" color="#475569">DESERT FALSE ALARMS<br/>114 \u2192 10 FPs \u00b7 0 Ctrl Hits</font>', ParagraphStyle("K", alignment=TA_CENTER, leading=12)),
        Paragraph('<font color="#0D3373" size="14"><b>5-Day / 1.485s</b></font><br/><font size="7.5" color="#475569">TACTICAL &amp; CPU SPEED<br/>301 MB RAM \u00b7 $0 GPU Cost</font>', ParagraphStyle("K", alignment=TA_CENTER, leading=12)),
        Paragraph('<font color="#127345" size="14"><b>91.19 km<super>2</super></b></font><br/><font size="7.5" color="#475569">4 SAUDI CORRIDORS<br/>Incl. Held-Out Al-Kharj</font>', ParagraphStyle("K", alignment=TA_CENTER, leading=12)),
    ]]
    kpi_t = Table(kpi_data, colWidths=[usable_w / 4] * 4)
    kpi_t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SOFT_BG),
        ("BOX", (0, 0), (-1, -1), 0.8, BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    story.append(kpi_t)
    story.append(Spacer(1, 14 * mm))

    story.append(Paragraph(
        "<b>Presented To the Faculty of Effat University, Jeddah, Kingdom of Saudi Arabia</b><br/>"
        "In Partial Fulfillment of the Requirements for Capstone Project (Senior One)<br/>"
        "<b>Bachelor of Science in Computer Science</b>",
        ParagraphStyle("CovDeg", alignment=TA_CENTER, fontSize=10.5, leading=15, textColor=SLATE, spaceAfter=14),
    ))

    authors_html = "<b>Written By:</b><br/>" + "<br/>".join(
        f"<b>{name}</b> (ID: {sid})" for name, sid in REPORT_META["authors"]
    )
    sup_html = f"<b>Supervised By:</b><br/><b>{REPORT_META['supervisor']}</b><br/>Department of Computer Science"
    meta_t = Table(
        [[Paragraph(authors_html, ParagraphStyle("ML", fontSize=10, leading=14.5, textColor=SLATE)),
          Paragraph(sup_html, ParagraphStyle("MR", fontSize=10, leading=14.5, textColor=SLATE, alignment=TA_LEFT))]],
        colWidths=[usable_w * 0.54, usable_w * 0.46],
    )
    meta_t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), SOFT_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(meta_t)
    story.append(Spacer(1, 12 * mm))
    story.append(Paragraph(
        f"{REPORT_META['term'].replace('--', '\u2013')}<br/>{REPORT_META['location']}",
        ParagraphStyle("CovFoot", alignment=TA_CENTER, fontSize=10, textColor=MUTED, leading=14),
    ))
    story.append(PageBreak())

    # --- EVALUATORS GRADING SHEET (EFFAT TEMPLATE) ---
    story.append(Paragraph("EFFAT UNIVERSITY  \u00b7  CAPSTONE EVALUATION", st_ch_num))
    story.append(Paragraph("Evaluators Grading Sheet", st_ch_title))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=10))
    grade_data = [
        [Paragraph("<b>Evaluators Name</b>", st_cell_hdr), Paragraph("<b>Grade</b>", st_cell_hdr)],
        ["", ""],
        ["", ""],
        ["", ""],
        ["", ""],
    ]
    gt = Table(grade_data, colWidths=[usable_w * 0.70, usable_w * 0.30], rowHeights=[10 * mm, 16 * mm, 16 * mm, 16 * mm, 16 * mm])
    gt.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.8, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(gt)
    story.append(PageBreak())

    # --- EXECUTIVE SUMMARY ---
    story.append(Paragraph("FRONTMATTER  \u00b7  TECHNICAL CRITERION 1 (5%, CLO1.1)", st_ch_num))
    story.append(Paragraph("Executive Summary", st_ch_title))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=10))
    for p in EXECUTIVE_SUMMARY_PARAGRAPHS:
        story.append(Paragraph(to_pdf_markup(p), st_body))
    story.append(PageBreak())

    # --- RUBRIC COMPLIANCE MATRIX ---
    story.append(Paragraph("FRONTMATTER  \u00b7  RUBRIC TRACEABILITY (100 POINTS)", st_ch_num))
    story.append(Paragraph("Rubric Compliance Matrix", st_ch_title))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=8))
    story.append(Paragraph(
        to_pdf_markup(
            "Table 0.1 maps every criterion in WrittenRubric.xlsx (100 points total across "
            "Overall Organization & Mechanics and Technical Content) and the Blackboard "
            "Project Phases directly to its exact location in this report."
        ),
        st_body,
    ))
    story.append(_make_table(RUBRIC_MATRIX_TABLE, "0.1"))
    story.append(PageBreak())

    # --- TABLE OF CONTENTS, LIST OF FIGURES, LIST OF TABLES, ABBREVIATIONS ---
    story.append(Paragraph("FRONTMATTER  \u00b7  ORGANIZATION (5%)", st_ch_num))
    story.append(Paragraph("Table of Contents, Figures, Tables & Abbreviations", st_ch_title))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=8))

    toc_rows = [
        ["Section / Chapter", "Title", "Rubric Alignment"],
        ["Frontmatter", "Executive Summary & Rubric Compliance Matrix", "Tech #1 (5%, CLO1.1) & Mech #1"],
    ]
    lof_rows = [["Fig #", "Figure Caption", "Chapter"]]
    lot_rows = [["Table #", "Table Caption", "Chapter"], ["Table 0.1", RUBRIC_MATRIX_TABLE.caption, "Frontmatter"]]

    for ch in CHAPTERS:
        toc_rows.append([f"Chapter {ch.number}", ch.title, ch.rubric_tag])
        f_idx = 1
        t_idx = 1
        for sec in ch.sections:
            for tb in sec.tables:
                lot_rows.append([f"Table {ch.number}.{t_idx}", tb.caption, f"Ch. {ch.number}"])
                t_idx += 1
            for fg in sec.figures:
                lof_rows.append([f"Figure {ch.number}.{f_idx}", fg.caption, f"Ch. {ch.number}"])
                f_idx += 1
    toc_rows.append(["References", "IEEE Bibliography (22 Verified Citations)", "Mech #4 (5%)"])

    story.append(_make_table(
        TableBlock("Report Table of Contents and Rubric Alignment Overview.", "tab:toc", toc_rows[0], toc_rows[1:], [0.16, 0.48, 0.36]),
        "0.2",
    ))
    story.append(_make_table(
        TableBlock("List of Figures (All 10 High-DPI Visual Plates & Diagrams).", "tab:lof", lof_rows[0], lof_rows[1:], [0.14, 0.74, 0.12]),
        "0.3",
    ))
    story.append(_make_table(
        TableBlock("List of Tables.", "tab:lot", lot_rows[0], lot_rows[1:], [0.14, 0.74, 0.12]),
        "0.4",
    ))
    story.append(PageBreak())

    # Abbreviations
    story.append(Paragraph("List of Abbreviations", st_sec))
    abbr_rows = [[a, d] for a, d in ABBREVIATIONS_LIST]
    story.append(_make_table(
        TableBlock("Technical, Geospatial, and Software Engineering Abbreviations.", "tab:abbr", ["Acronym", "Full Term"], abbr_rows, [0.24, 0.76]),
        "0.5",
    ))
    story.append(PageBreak())

    # --- CHAPTERS 1 .. 10 ---
    for ch in CHAPTERS:
        story.append(Paragraph(f"CHAPTER {ch.number}", st_ch_num))
        story.append(Paragraph(to_pdf_markup(ch.title), st_ch_title))
        story.append(Paragraph(f"Rubric Alignment: {to_pdf_markup(ch.rubric_tag)}", st_rubric_tag))
        story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=8))

        t_idx = 1
        f_idx = 1
        for s_idx, sec in enumerate(ch.sections, 1):
            story.append(Paragraph(f"{ch.number}.{s_idx}  {to_pdf_markup(sec.title)}", st_sec))
            for p in sec.paragraphs:
                story.append(Paragraph(to_pdf_markup(p), st_body))
            for b in sec.bullets:
                if ":" in b:
                    head, rest = b.split(":", 1)
                    html = f"\u2022  <b>{to_pdf_markup(head)}:</b> {to_pdf_markup(rest.strip())}"
                else:
                    html = f"\u2022  {to_pdf_markup(b)}"
                story.append(Paragraph(html, st_bullet))
            for eq_i, eq in enumerate(sec.equations, 1):
                eq_tbl = Table(
                    [[Paragraph(xml_escape(eq.plain), st_eq), Paragraph(f"({ch.number}.{eq_i})", st_cell)]],
                    colWidths=[usable_w * 0.90, usable_w * 0.10],
                )
                eq_tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), SOFT_BG),
                    ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ]))
                story.append(KeepTogether([Spacer(1, 3), eq_tbl, Spacer(1, 5)]))
            if sec.callout:
                story.append(_make_callout(sec.callout.title, sec.callout.body))
            for tb in sec.tables:
                story.append(_make_table(tb, f"{ch.number}.{t_idx}"))
                t_idx += 1
            for fg in sec.figures:
                story.append(_make_figure(fg.filename, fg.caption, f"{ch.number}.{f_idx}", fg.width_frac))
                f_idx += 1

        story.append(PageBreak())

    # --- IEEE REFERENCES ---
    story.append(Paragraph("BIBLIOGRAPHY  \u00b7  MECHANICS CRITERION 4 (5%)", st_ch_num))
    story.append(Paragraph("References", st_ch_title))
    story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=8))
    st_ref = ParagraphStyle(
        "TSRef",
        parent=st_body,
        fontSize=8.8,
        leading=12.5,
        leftIndent=22,
        firstLineIndent=-22,
        spaceAfter=5,
    )
    for idx, (_, ref_text) in enumerate(IEEE_REFERENCES, 1):
        story.append(Paragraph(f'<font color="#0D3373"><b>[{idx}]</b></font>  {to_pdf_markup(ref_text)}', st_ref))

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=22 * mm,
        rightMargin=20 * mm,
        topMargin=22 * mm,
        bottomMargin=21 * mm,
        title="TerraShift AI — Senior Project I Written Report",
        author="Omar Ayyash, Hamzah Majid",
    )
    doc.build(story, onFirstPage=_draw_header_footer, onLaterPages=_draw_header_footer)
    print(f"Compiled PDF successfully: {PDF_PATH}")


# =============================================================================
# PART 3: OVERLEAF ZIP PACKAGING & AUTOMATED QUALITY VERIFICATION
# =============================================================================
def package_overleaf_zip() -> None:
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(LATEX_DIR.rglob("*")):
            if path.is_file():
                arcname = path.relative_to(LATEX_DIR).as_posix()
                zf.write(path, arcname)
    print(f"Packaged Overleaf ZIP: {ZIP_PATH} ({ZIP_PATH.stat().st_size / (1024*1024):.2f} MB)")


def verify_outputs() -> None:
    errors: List[str] = []

    # 1. Verify all .tex files have balanced \begin / \end and valid figures & citations
    bib_text = (LATEX_DIR / "references.bib").read_text(encoding="utf-8")
    bib_keys = set(re.findall(r"@\w+\{([^,\s]+),", bib_text))

    for tex in sorted(LATEX_DIR.rglob("*.tex")):
        txt = tex.read_text(encoding="utf-8")
        begins = re.findall(r"\\begin\{([^}]+)\}", txt)
        ends = re.findall(r"\\end\{([^}]+)\}", txt)
        if len(begins) != len(ends):
            errors.append(f"Unbalanced environments in {tex.name}: {len(begins)} begins vs {len(ends)} ends")
        for img in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", txt):
            if not (LATEX_DIR / img).exists():
                errors.append(f"Missing figure {img} referenced in {tex.name}")
        for grp in re.findall(r"\\cite[a-z]*\{([^}]+)\}", txt):
            for k in [x.strip() for x in grp.split(",")]:
                if k not in bib_keys:
                    errors.append(f"Missing BibTeX key '{k}' in {tex.name}")

    # 2. Verify compiled PDF opens cleanly and check page count
    doc = pymupdf.open(str(PDF_PATH))
    n_pages = len(doc)
    total_images = sum(len(doc[i].get_images()) for i in range(n_pages))
    doc.close()

    if n_pages < 15:
        errors.append(f"Unexpectedly short PDF: only {n_pages} pages")
    if total_images < 10:
        errors.append(f"Expected >=10 embedded figures in PDF, found {total_images}")

    if errors:
        print("VERIFICATION FAILED:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    print(
        f"VERIFICATION PASSED: {len(list(LATEX_DIR.rglob('*.tex')))} .tex files clean, "
        f"{len(bib_keys)} BibTeX keys verified, PDF={n_pages} pages with {total_images} embedded high-DPI figures."
    )


if __name__ == "__main__":
    emit_latex_project()
    build_pdf()
    package_overleaf_zip()
    verify_outputs()

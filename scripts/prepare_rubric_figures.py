"""Prepare all 10 high-DPI figures for the Senior Project I Rubric-Aligned Written Report."""

import shutil
import zipfile
from datetime import datetime
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC_FIGS = ROOT / "reports" / "senior_project" / "figures"
OUT_FIGS = ROOT / "reports" / "senior_project_i_rubric" / "latex" / "figures"
OUT_FIGS.mkdir(parents=True, exist_ok=True)


def copy_existing_figures() -> None:
    for name in [
        "fig1_riyadh_multimodal_plate.png",
        "fig2_jeddah_multimodal_plate.png",
        "fig3_aljouf_multimodal_plate.png",
        "fig4_alkharj_heldout_plate.png",
        "fig5_leaderboard_pooled_vs_macro.png",
        "fig6_localization_sensitivity_curve.png",
    ]:
        src = SRC_FIGS / name
        dst = OUT_FIGS / name
        shutil.copy2(src, dst)
        print(f"Copied {name}")


def render_bmc_figure() -> None:
    pdf_path = ROOT / "TerraShift_AI_Business_Model_Canvas.pdf"
    doc = pymupdf.open(str(pdf_path))
    page = doc[0]
    mat = pymupdf.Matrix(300 / 72, 300 / 72)
    pix = page.get_pixmap(matrix=mat, alpha=False)
    out = OUT_FIGS / "fig7_business_model_canvas.png"
    pix.save(str(out))
    doc.close()
    print(f"Rendered {out.name} ({pix.width}x{pix.height})")


def extract_pptx_figures() -> None:
    pptx_path = ROOT / "TerraShift_Senior_Presentation_Omar_Ayyash.pptx"
    with zipfile.ZipFile(pptx_path, "r") as z:
        # Slide 12: System Context Diagram (Level-0)
        with z.open("ppt/media/slide_12.png") as f:
            img = Image.open(f).convert("RGB")
            w, h = img.size
            # Crop out top presentation bar to keep clean diagram content
            cropped = img.crop((int(w * 0.02), int(h * 0.16), int(w * 0.98), int(h * 0.95)))
            cropped.save(OUT_FIGS / "fig8_system_context_diagram.png", dpi=(300, 300))
            print(f"Extracted fig8_system_context_diagram.png ({cropped.size})")

        # Slides 13, 14, 15: UI/UX Workspaces (7 production workspaces)
        panels = []
        for sname in ["ppt/media/slide_13.png", "ppt/media/slide_14.png", "ppt/media/slide_15.png"]:
            with z.open(sname) as f:
                im = Image.open(f).convert("RGB")
                w, h = im.size
                # Keep the clean workspace cards below the slide title
                c = im.crop((int(w * 0.025), int(h * 0.18), int(w * 0.975), int(h * 0.96)))
                panels.append(c)

        # Stack all 3 UI/UX showcase rows vertically with subtle spacing
        target_w = max(p.width for p in panels)
        gap = 24
        total_h = sum(p.height for p in panels) + gap * (len(panels) - 1)
        canvas_img = Image.new("RGB", (target_w, total_h), (248, 250, 252))
        y = 0
        for p in panels:
            canvas_img.paste(p, (0, y))
            y += p.height + gap
        canvas_img.save(OUT_FIGS / "fig9_ui_ux_workspaces.png", dpi=(300, 300))
        print(f"Composed fig9_ui_ux_workspaces.png ({canvas_img.size})")


def generate_gantt_chart() -> None:
    tasks = [
        # (Label, Start, End, PhaseColor, MilestoneDateOrNone)
        ("P1.1 Project Proposal & Scope (Planning)", "2026-09-01", "2026-09-12", "#0D3373", None),
        ("P1.2 Business Model Canvas (Due 09/17)", "2026-09-06", "2026-09-17", "#0D3373", "2026-09-17"),
        ("P1.3 SDLC Gantt Chart & WBS (Due 09/17)", "2026-09-08", "2026-09-17", "#0D3373", "2026-09-17"),
        ("P1.4 Feasibility Study & Risk Plan (Due 09/24)", "2026-09-14", "2026-09-24", "#0D3373", "2026-09-24"),
        ("P2.1 Literature Review & Gap Analysis", "2026-09-20", "2026-10-10", "#127345", None),
        ("P2.2 CSE327 SRS: Personas, UC, FR/NFR (10/17)", "2026-09-25", "2026-10-17", "#127345", "2026-10-17"),
        ("P2.3 Midterm Exam & Gate Review (10/21)", "2026-10-15", "2026-10-21", "#B45309", "2026-10-21"),
        ("P2.4 System Architecture & UI/UX Design", "2026-10-18", "2026-11-05", "#127345", None),
        ("P3.1 STAC L2A & GEE AlphaEarth Implementation", "2026-10-25", "2026-11-18", "#0369A1", None),
        ("P3.2 IEEE L&T Term Paper (Due 11/26)", "2026-11-08", "2026-11-26", "#0369A1", "2026-11-26"),
        ("P3.3 7-Model Eval & Unit/UI Testing (12/06)", "2026-11-15", "2026-12-06", "#0369A1", "2026-12-06"),
        ("P3.4 Senior Project I Report & PPT (12/13-16)", "2026-12-01", "2026-12-16", "#7C3AED", "2026-12-16"),
        ("P4.1 Sentinel-1 SAR & Cadastre Integration", "2027-01-15", "2027-03-05", "#0F766E", None),
        ("P4.2 Arabic RTL & Sovereign Cloud Deployment", "2027-02-20", "2027-04-10", "#0F766E", None),
        ("P4.3 End-to-End System, UAT & Load Testing", "2027-04-01", "2027-05-05", "#DC2626", None),
        ("P4.4 Final Thesis Defense & Handover (May)", "2027-04-25", "2027-05-15", "#7C3AED", "2027-05-15"),
    ]

    fig, ax = plt.subplots(figsize=(11.8, 6.8), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("#F8FAFC")

    y_positions = list(range(len(tasks)))[::-1]

    for idx, (label, start_s, end_s, color, milestone_s) in enumerate(tasks):
        y = y_positions[idx]
        start_dt = mdates.date2num(datetime.strptime(start_s, "%Y-%m-%d"))
        end_dt = mdates.date2num(datetime.strptime(end_s, "%Y-%m-%d"))
        duration = max(end_dt - start_dt, 2.5)
        ax.barh(
            y,
            duration,
            left=start_dt,
            height=0.58,
            color=color,
            alpha=0.88,
            edgecolor="white",
            linewidth=1.0,
            zorder=3,
        )
        if milestone_s:
            m_dt = mdates.date2num(datetime.strptime(milestone_s, "%Y-%m-%d"))
            ax.scatter(
                [m_dt],
                [y],
                marker="D",
                s=48,
                color="#DC2626",
                edgecolor="white",
                linewidth=0.9,
                zorder=5,
            )

    ax.set_yticks(y_positions)
    ax.set_yticklabels([t[0] for t in tasks], fontsize=8.4, fontweight="normal", color="#0F172A")
    ax.xaxis_date()
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b '%y"))
    plt.xticks(fontsize=8.5, color="#334155")

    ax.grid(axis="x", linestyle="--", alpha=0.45, color="#94A3B8", zorder=0)
    ax.grid(axis="y", linestyle=":", alpha=0.25, color="#CBD5E1", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")

    ax.set_title(
        "TerraShift AI — Full-Year SDLC Schedule & Milestone Gantt Chart (Through Testing & Deployment)",
        fontsize=11.2,
        fontweight="bold",
        color="#0D3373",
        pad=14,
    )
    ax.set_xlabel("Full Academic Year SDLC Timeline (Planning -> Analysis -> Design -> Implementation -> Testing -> Defense)", fontsize=8.8, color="#334155", labelpad=8)

    legend_handles = [
        mpatches.Patch(color="#0D3373", label="Phase 1: System Analysis"),
        mpatches.Patch(color="#127345", label="Phase 2: SRS & Design"),
        mpatches.Patch(color="#0369A1", label="Phase 3: Build & Unit Testing"),
        mpatches.Patch(color="#0F766E", label="Phase 4: SAR & Scale-Out"),
        mpatches.Patch(color="#DC2626", label="System & UAT Testing"),
        mpatches.Patch(color="#7C3AED", label="Final Reports & Defense"),
    ]
    ax.legend(
        handles=legend_handles,
        loc="lower left",
        ncol=3,
        frameon=True,
        facecolor="white",
        edgecolor="#E2E8F0",
        fontsize=7.8,
    )

    plt.tight_layout()
    out = OUT_FIGS / "fig10_project_gantt_chart.png"
    plt.savefig(str(out), dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Generated {out.name}")


if __name__ == "__main__":
    copy_existing_figures()
    render_bmc_figure()
    extract_pptx_figures()
    generate_gantt_chart()
    print("All 10 figures prepared successfully.")

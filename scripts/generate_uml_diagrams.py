"""Generate crisp 300-DPI Software Engineering UML, DFD, State, Class, and ER diagrams
for Assignment 4 (CSE327 SRS) and the Effat University Final Report.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Ellipse

OUT_DIR = Path(__file__).resolve().parent.parent / "reports" / "senior_project_i_rubric" / "latex" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#0D3373"
GREEN = "#127345"
SLATE = "#1E293B"
SOFT = "#F8FAFC"
BORDER = "#94A3B8"
BLUE_BG = "#EFF6FF"
GREEN_BG = "#ECFDF5"
AMBER_BG = "#FFFBEB"


def _box(ax, x, y, w, h, title, lines=None, fc=SOFT, ec=NAVY, title_color=NAVY, fontsize=8):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.02", facecolor=fc, edgecolor=ec, linewidth=1.3, zorder=3)
    ax.add_patch(rect)
    if lines:
        ax.text(x + w / 2, y + h - 0.04, title, ha="center", va="top", fontsize=fontsize + 0.5, fontweight="bold", color=title_color, zorder=4)
        ax.plot([x + 0.01, x + w - 0.01], [y + h - 0.075, y + h - 0.075], color=ec, linewidth=0.7, zorder=4)
        body = "\n".join(lines)
        ax.text(x + 0.02, y + h - 0.095, body, ha="left", va="top", fontsize=fontsize - 0.8, color=SLATE, linespacing=1.32, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=fontsize, fontweight="bold", color=title_color, zorder=4)


def _arrow(ax, x1, y1, x2, y2, label="", color=SLATE, ls="-"):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.2, ls=ls, shrinkA=2, shrinkB=2),
        zorder=2,
    )
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my + 0.015, label, ha="center", va="bottom", fontsize=7.2, color=color,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85), zorder=5)


def make_use_case_uml():
    fig, ax = plt.subplots(figsize=(10.5, 5.6), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # System boundary
    boundary = FancyBboxPatch((0.25, 0.06), 0.50, 0.86, boxstyle="round,pad=0.01", facecolor="#F8FAFC", edgecolor=NAVY, linewidth=1.6, zorder=1)
    ax.add_patch(boundary)
    ax.text(0.50, 0.895, "TerraShift AI Platform (System Boundary)", ha="center", va="top", fontsize=10.5, fontweight="bold", color=NAVY)

    # Actors
    _box(ax, 0.02, 0.44, 0.18, 0.16, "Geospatial Analyst\n(ROSHN / MEWA / NCEC)", fc=GREEN_BG, ec=GREEN, title_color=GREEN, fontsize=8.2)
    _box(ax, 0.80, 0.62, 0.18, 0.14, "AWS STAC\nSentinel-2 L2A", fc=BLUE_BG, ec=NAVY, fontsize=8.2)
    _box(ax, 0.80, 0.40, 0.18, 0.14, "Google Earth Engine\n(AlphaEarth / DW)", fc=BLUE_BG, ec=NAVY, fontsize=8.2)
    _box(ax, 0.80, 0.18, 0.18, 0.14, "IPCC Carbon &\nPDF Ledger", fc=AMBER_BG, ec="#B45309", title_color="#B45309", fontsize=8.2)

    ucs = [
        (0.50, 0.78, "UC-1: Detect Land & Construction Changes"),
        (0.50, 0.65, "UC-2: Inspect Bitemporal Spectral Layers"),
        (0.50, 0.52, "UC-3: Verify 7-Model Benchmark & XAI"),
        (0.50, 0.39, "UC-4: Calculate IPCC Carbon & Export PDF"),
        (0.50, 0.26, "UC-5: Forecast Urban Growth to 2030"),
        (0.50, 0.13, "UC-6: Custom Pair Lab & 5-Day Watchlist"),
    ]
    for cx, cy, lbl in ucs:
        ell = Ellipse((cx, cy), 0.40, 0.095, facecolor="white", edgecolor=NAVY, linewidth=1.2, zorder=3)
        ax.add_patch(ell)
        ax.text(cx, cy, lbl, ha="center", va="center", fontsize=8.0, fontweight="bold", color=SLATE, zorder=4)
        _arrow(ax, 0.20, 0.52, cx - 0.20, cy, color=GREEN)

    _arrow(ax, 0.70, 0.78, 0.80, 0.69, color=NAVY)
    _arrow(ax, 0.70, 0.65, 0.80, 0.69, color=NAVY)
    _arrow(ax, 0.70, 0.78, 0.80, 0.47, color=NAVY)
    _arrow(ax, 0.70, 0.52, 0.80, 0.47, color=NAVY)
    _arrow(ax, 0.70, 0.39, 0.80, 0.25, color="#B45309")

    plt.title("TerraShift AI — Use Case UML Diagram (UC-1 through UC-6)", fontsize=11, fontweight="bold", color=NAVY, pad=6)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig11_use_case_uml.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_sequence_and_dfd():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.2), dpi=300)
    for ax in (ax1, ax2):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    # Left: Sequence / Scenario Diagram
    ax1.set_title("(a) End-to-End Inference Sequence Diagram (SSE)", fontsize=9.8, fontweight="bold", color=NAVY)
    actors = [("Analyst\nUI", 0.10), ("Next.js\nClient", 0.32), ("FastAPI\nEngine", 0.55), ("STAC /\nGEE", 0.78), ("PyTorch\n& Geod", 0.92)]
    for name, x in actors:
        _box(ax1, x - 0.08, 0.84, 0.16, 0.11, name, fc=BLUE_BG, ec=NAVY, fontsize=7.2)
        ax1.plot([x, x], [0.06, 0.84], color=BORDER, linestyle="--", lw=1.0, zorder=1)

    steps = [
        (0.76, 0.10, 0.32, "1. Draw AOI & Dates"),
        (0.67, 0.32, 0.55, "2. POST /analyze/stream"),
        (0.58, 0.55, 0.78, "3. Fetch L2A COGs + AE 64-D"),
        (0.49, 0.78, 0.55, "4. Co-registered Tensors"),
        (0.40, 0.55, 0.92, "5. Siamese + Spectral Guards"),
        (0.31, 0.92, 0.55, "6. Clipped WGS84 GeoJSON"),
        (0.22, 0.55, 0.32, "7. SSE Progress (8%->100%)"),
        (0.13, 0.32, 0.10, "8. MapLibre + PDF Dossier"),
    ]
    for y, x1, x2, lbl in steps:
        _arrow(ax1, x1, y, x2, y, lbl, color=NAVY if x1 < x2 else GREEN)

    # Right: Level-1 Data Flow Diagram (DFD)
    ax2.set_title("(b) Level-1 Data Flow Diagram (DFD)", fontsize=9.8, fontweight="bold", color=NAVY)
    _box(ax2, 0.03, 0.75, 0.24, 0.14, "External:\nAnalyst & AOI", fc=GREEN_BG, ec=GREEN, title_color=GREEN, fontsize=7.5)
    _box(ax2, 0.73, 0.75, 0.24, 0.14, "External:\nSTAC & GEE", fc=BLUE_BG, ec=NAVY, fontsize=7.5)
    _box(ax2, 0.37, 0.75, 0.26, 0.14, "P1: Ingest &\nSCL Cloud Mask", fc="white", ec=NAVY, fontsize=7.5)
    _box(ax2, 0.37, 0.48, 0.26, 0.15, "P2: Hybrid AI &\nSpectral Guards", fc="white", ec=NAVY, fontsize=7.5)
    _box(ax2, 0.37, 0.21, 0.26, 0.15, "P3: Geodesic Clip\n& IPCC Carbon", fc="white", ec=NAVY, fontsize=7.5)
    _box(ax2, 0.03, 0.21, 0.24, 0.14, "D1: Tile Cache\n(SQLite / NPY)", fc=AMBER_BG, ec="#B45309", title_color="#B45309", fontsize=7.5)
    _box(ax2, 0.73, 0.21, 0.24, 0.14, "Output:\nGeoJSON & PDF", fc=GREEN_BG, ec=GREEN, title_color=GREEN, fontsize=7.5)

    _arrow(ax2, 0.27, 0.82, 0.37, 0.82, "AOI")
    _arrow(ax2, 0.73, 0.82, 0.63, 0.82, "L2A+AE")
    _arrow(ax2, 0.50, 0.75, 0.50, 0.63, "Tensors")
    _arrow(ax2, 0.37, 0.55, 0.15, 0.35, "Cache", ls="--")
    _arrow(ax2, 0.50, 0.48, 0.50, 0.36, "Mask")
    _arrow(ax2, 0.63, 0.28, 0.73, 0.28, "Audit")

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig12_sequence_dfd.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_state_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 4.0), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    states = [
        (0.03, 0.45, 0.14, 0.22, "IDLE\n(0%)", SOFT, BORDER),
        (0.21, 0.45, 0.15, 0.22, "PLANNING\n(8%)", BLUE_BG, NAVY),
        (0.40, 0.45, 0.16, 0.22, "STAC & COG\n(18% -> 58%)", BLUE_BG, NAVY),
        (0.60, 0.45, 0.17, 0.22, "HYBRID AI\n(80%)", GREEN_BG, GREEN),
        (0.81, 0.45, 0.16, 0.22, "CLIP & DONE\n(96% -> 100%)", GREEN_BG, GREEN),
        (0.48, 0.08, 0.24, 0.18, "ERROR (RFC 7807)\nallow_synthetic=False", "#FEF2F2", "#DC2626"),
    ]
    for x, y, w, h, lbl, fc, ec in states:
        _box(ax, x, y, w, h, lbl, fc=fc, ec=ec, title_color=ec if ec != BORDER else SLATE, fontsize=8.0)

    _arrow(ax, 0.17, 0.56, 0.21, 0.56, "Start")
    _arrow(ax, 0.36, 0.56, 0.40, 0.56, "Valid AOI")
    _arrow(ax, 0.56, 0.56, 0.60, 0.56, "L2A OK")
    _arrow(ax, 0.77, 0.56, 0.81, 0.56, "Guards OK")
    _arrow(ax, 0.48, 0.45, 0.55, 0.26, "Missing COG", color="#DC2626", ls="--")
    _arrow(ax, 0.68, 0.45, 0.64, 0.26, "No GEE Auth", color="#DC2626", ls="--")

    plt.title("TerraShift AI — Pipeline State Transition Diagram (SSE Telemetry States)", fontsize=10.5, fontweight="bold", color=NAVY)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig13_state_diagram.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_class_and_er():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.4), dpi=300)
    for ax in (ax1, ax2):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    ax1.set_title("(a) Core Backend Class Diagram (FastAPI & ML)", fontsize=9.8, fontweight="bold", color=NAVY)
    _box(ax1, 0.03, 0.60, 0.42, 0.32, "TerraShiftPipeline", [
        "+ run_analysis(aoi, t1, t2, model)",
        "+ vectorize_geodesic(mask, bbox)",
        "+ compute_carbon_ipcc(ndvi_gain)",
    ], fc=BLUE_BG, ec=NAVY, fontsize=7.5)
    _box(ax1, 0.55, 0.60, 0.42, 0.32, "EarthEngineManager", [
        "+ allow_synthetic: bool = False",
        "+ fetch_alphaearth_64d(bbox, yr)",
        "+ fetch_dynamic_world(bbox, yr)",
    ], fc=GREEN_BG, ec=GREEN, title_color=GREEN, fontsize=7.5)
    _box(ax1, 0.03, 0.12, 0.42, 0.32, "SiameseUNetDetector", [
        "+ checkpoint: siamese_unet.pt",
        "+ forward(x_t1, x_t2) -> prob",
        "+ grad_cam_pp(layer) -> heatmap",
    ], fc="white", ec=NAVY, fontsize=7.5)
    _box(ax1, 0.55, 0.12, 0.42, 0.32, "SpectralPhysicalGuard", [
        "+ min_delta_ndbi: float = +0.025",
        "+ min_abs_ndvi: float = 0.12",
        "+ filter_desert_fps(mask, l2a)",
    ], fc="white", ec=NAVY, fontsize=7.5)
    _arrow(ax1, 0.45, 0.76, 0.55, 0.76, "uses")
    _arrow(ax1, 0.24, 0.60, 0.24, 0.44, "calls")
    _arrow(ax1, 0.35, 0.60, 0.65, 0.44, "applies")

    ax2.set_title("(b) Entity-Relationship (ER) Diagram", fontsize=9.8, fontweight="bold", color=NAVY)
    _box(ax2, 0.04, 0.62, 0.40, 0.30, "CORRIDOR_AOI (PK: id)", [
        "name, biome, bbox_wgs84",
        "area_km2, gt_events_count",
        "neg_control_zones",
    ], fc=BLUE_BG, ec=NAVY, fontsize=7.5)
    _box(ax2, 0.56, 0.62, 0.40, 0.30, "STAC_GRANULE (PK: id)", [
        "FK: corridor_id, scene_date",
        "cloud_pct, epsg_utm",
        "cog_urls_json",
    ], fc="white", ec=NAVY, fontsize=7.5)
    _box(ax2, 0.04, 0.12, 0.40, 0.30, "CHANGE_EVENT (PK: id)", [
        "FK: run_id, geom_geojson",
        "geodesic_area_m2, poc, roc",
        "delta_ndbi, delta_ndvi",
    ], fc=GREEN_BG, ec=GREEN, title_color=GREEN, fontsize=7.5)
    _box(ax2, 0.56, 0.12, 0.40, 0.30, "CARBON_AUDIT (PK: id)", [
        "FK: run_id, agb_bgb_soc",
        "net_tco2e_sink, delta_lst_c",
        "pdf_dossier_hash",
    ], fc=AMBER_BG, ec="#B45309", title_color="#B45309", fontsize=7.5)
    _arrow(ax2, 0.44, 0.77, 0.56, 0.77, "1 : N")
    _arrow(ax2, 0.24, 0.62, 0.24, 0.42, "1 : N")
    _arrow(ax2, 0.44, 0.27, 0.56, 0.27, "1 : 1")

    plt.tight_layout()
    plt.savefig(OUT_DIR / "fig14_class_er_diagrams.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_use_case_uml()
    make_sequence_and_dfd()
    make_state_diagram()
    make_class_and_er()
    print("Generated all 4 UML/DFD/State/Class/ER diagrams.")

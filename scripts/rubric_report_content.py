"""Structured content for TerraShift AI — Senior Project I Written Report (Rubric-Aligned).

Every section maps explicitly to WrittenRubric.xlsx (100 points) and the Blackboard
Project Phases (Phase 1 System Analysis, Phase 2 CSE327 SRS, Phase 3 Implementation
& Evaluation, UI/UX, Project Management, Ethics, Strengths/Weaknesses, Conclusions).
All numbers are strictly verified against TerraShift AI v6.1 (allow_synthetic=False).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass
class TableBlock:
    caption: str
    label: str
    headers: List[str]
    rows: List[List[str]]
    col_widths_frac: List[float] | None = None


@dataclass
class FigureBlock:
    filename: str
    caption: str
    label: str
    width_frac: float = 0.94


@dataclass
class CalloutBlock:
    title: str
    body: str


@dataclass
class EquationBlock:
    latex: str
    plain: str


@dataclass
class SectionData:
    title: str
    label: str
    paragraphs: List[str] = field(default_factory=list)
    bullets: List[str] = field(default_factory=list)
    equations: List[EquationBlock] = field(default_factory=list)
    tables: List[TableBlock] = field(default_factory=list)
    figures: List[FigureBlock] = field(default_factory=list)
    callout: CalloutBlock | None = None


@dataclass
class ChapterData:
    number: int
    slug: str
    title: str
    rubric_tag: str
    sections: List[SectionData]


# =============================================================================
# FRONTMATTER METADATA & RUBRIC COMPLIANCE MATRIX
# =============================================================================
REPORT_META = {
    "university": "Effat University",
    "college": "College of Engineering",
    "department": "Department of Computer Science",
    "course": "Senior Project I (CSE327 / Senior Design)",
    "group": "Group 18 — Carbon Sig / TerraShift AI",
    "title": "TerraShift AI: Multi-Modal Desert Change Intelligence",
    "subtitle": (
        "Fusing Siamese U-Net Spatial Priors, Google AlphaEarth V1 (64-D) Embeddings, "
        "and Sentinel-2 L2A Spectral Physics for Land-Surface Monitoring in Saudi Arabia"
    ),
    "authors": [
        ("Omar Ayyash", "S22107722"),
        ("Hamzah Majid", "S23108336"),
    ],
    "supervisor": "Dr. Passent",
    "term": "Fall 2026 / Academic Year 2025--2026 (1447 AH)",
    "location": "Jeddah, Kingdom of Saudi Arabia",
}

EXECUTIVE_SUMMARY_PARAGRAPHS = [
    (
        "Rapid urban expansion, giga-project earthworks, and large-scale afforestation under "
        "Saudi Vision 2030 and the Saudi Green Initiative (SGI) require automated, verifiable "
        "satellite monitoring across millions of square kilometers of hyper-arid terrain "
        "[vision2030ksa]. However, conventional deep-learning change detectors and global "
        "Earth-observation foundation models fail severely in desert biomes: high-albedo "
        "limestone regolith, seasonal solar-angle shifts, windblown sand, and coastal sabkha "
        "moisture trigger massive false-alarm volumes while obscuring real construction."
    ),
    (
        "TerraShift AI addresses this domain gap through a verified two-tier, CPU-native "
        "geospatial intelligence platform. Tier 1 (TerraShift v6.0 Hybrid, alphaearth_hybrid) "
        "fuses bi-temporal Siamese U-Net spatial boundaries with authenticated 64-dimensional "
        "Google AlphaEarth V1 annual embeddings and directional Sentinel-2 Level-2A physical "
        "spectral guards (Delta_NDBI >= +0.025 and |Delta_NDVI| >= 0.12) for strategic annual "
        "auditing. Tier 2 (TerraShift v5.1 Tactical, siamese_tuned_filtered) operates directly "
        "on 5-day Copernicus Sentinel-2 L2A STAC streams with zero Google Earth Engine latency, "
        "delivering rapid sub-monthly alerts for municipal inspectors."
    ),
    (
        "Evaluated under a strict localization-aware 1-to-1 bipartite matching protocol across "
        "four multi-biome Saudi corridors totaling 91.19 km^2 (Riyadh ROSHN Sedra, Jeddah North "
        "Obhur, Al-Jouf Wadi As-Sirhan, and the zero-tuning held-out Al-Kharj Industrial corridor; "
        "19 ground-truth events and 4 undisturbed Negative Control Zones; allow_synthetic=False), "
        "TerraShift v6.0 Hybrid achieves 79.2% Pooled Event F1 (82.5% Macro Event F1), 100.0% "
        "Recall (19/19 events), 0 Negative Control Zone hits, and a 91.2% reduction in false "
        "alarms compared to an untuned Siamese U-Net (114 down to 10 false positives). By contrast, "
        "standalone Google AlphaEarth V1 achieves 27.0% Pooled F1 (90 FPs, 23 desert control hits) "
        "and standalone Google Dynamic World V1 achieves 19.7% Pooled F1 (31.6% Recall)."
    ),
    (
        "Engineered as a seven-workspace production web platform (Next.js 16, MapLibre GL WebGL, "
        "FastAPI, PyTorch CPU), TerraShift AI executes full corridor inference and exact WGS84 "
        "geodesic polygonization in 1.485 seconds on a standard laptop CPU within 301 MB RAM at "
        "$0 recurring cloud GPU cost. Alongside core change detection, the platform integrates "
        "BFAST 2017--2030 urban growth forecasting, IPCC Tier-1 four-pool carbon and Delta_LST "
        "urban cooling accounting, and one-click audit-grade PDF/GeoJSON reporting."
    ),
]

RUBRIC_MATRIX_TABLE = TableBlock(
    caption="Written Report Evaluation Rubric Traceability Matrix (WrittenRubric.xlsx — 100 Points Total).",
    label="tab:rubric_matrix",
    headers=["Rubric Category & Criterion", "Weight", "CLO", "Report Location & Evidence"],
    col_widths_frac=[0.36, 0.09, 0.13, 0.42],
    rows=[
        ["Mech 1. Organization", "5%", "---", "Frontmatter TOC, LOF, LOT, Abbreviations; Chapters 1--10"],
        ["Mech 2. Aesthetics / Formatting / Software", "5%", "---", "Overleaf LaTeX + 300-DPI Figs 1--10, booktabs tables"],
        ["Mech 3. Grammar, Spelling & Punctuation", "5%", "---", "Proofread academic American English; zero typos"],
        ["Mech 4. References", "5%", "---", "IEEEtran Bibliography: 22 peer-reviewed & std citations"],
        ["Tech 1. Executive Summary", "5%", "CLO1.1", "Frontmatter: Executive Summary (KPIs & v6.1 outcomes)"],
        ["Tech 2. Introduction & Motivation", "10%", "CLO1", "Chapter 1 (Vision 2030, Arid Problem, Objectives)"],
        ["Tech 3. Literature Review", "5%", "CLO2.1", "Chapter 2 (Siamese, AlphaEarth, DW, BFAST, 3 Gaps)"],
        ["Tech 4. Problem ID & Working Criteria", "10%", "CLO1.2", "Chapter 3 (Phase 1 BMC Fig 7, Feasibility, 8 Gates)"],
        ["Tech 5. SW Design for Req. Engineering", "10%", "CLO2.2-2.3", "Chapter 4 (Phase 2 SRS, Personas, UC1-6, FR/NFR, Fig 8)"],
        ["Tech 6. Appropriate Analytical Model", "10%", "---", "Chapter 5 (Two-Tier Math, 7-Model Benchmark, Figs 1--6)"],
        ["Tech 7. UI/UX Design", "10%", "CLO2", "Chapter 6 (7 Workspaces Fig 9, 8pt Grid, WCAG 2.1 AA)"],
        ["Tech 8. Conclusions", "5%", "---", "Chapter 10 (Synthesis, CLO Verification, Phase II Plan)"],
        ["Tech 9. Project Management", "5%", "---", "Chapter 7 (Fall 2026 Gantt Fig 10, WBS, RACI, Risks)"],
        ["Tech 10. Ethical, Professional & Social", "5%", "---", "Chapter 8 (KSA PDPL, allow_synthetic=False, XAI, SGI)"],
        ["Tech 11. Weaknesses & Strengths", "5%", "---", "Chapter 9 (Quantitative SWOT, Limitations, Mitigations)"],
        ["TOTAL EVALUATION SCORE", "100%", "All CLOs", "100% Rubric & Blackboard Phase 1--3 Coverage"],
    ],
)

ABBREVIATIONS_LIST: List[Tuple[str, str]] = [
    ("AGB / BGB", "Above-Ground Biomass / Below-Ground Biomass"),
    ("AOI", "Area of Interest (WGS84 Bounding Box or Polygon)"),
    ("BFAST", "Breaks For Additive Season and Trend"),
    ("BMC", "Business Model Canvas"),
    ("BOA", "Bottom-of-Atmosphere (Surface Reflectance)"),
    ("BRDF", "Bidirectional Reflectance Distribution Function"),
    ("CLO", "Course Learning Outcome"),
    ("COG", "Cloud-Optimized GeoTIFF"),
    ("CVA", "Change Vector Analysis"),
    ("DW", "Google Dynamic World V1 Land-Use/Land-Cover Model"),
    ("ESA", "European Space Agency"),
    ("FP / TP / FN", "False Positive / True Positive / False Negative"),
    ("FR / NFR", "Functional Requirement / Non-Functional Requirement"),
    ("GEE", "Google Earth Engine"),
    ("GSD", "Ground Sampling Distance (10 m for Sentinel-2 RGB/NIR)"),
    ("IoU", "Intersection over Union"),
    ("IPCC", "Intergovernmental Panel on Climate Change"),
    ("L2A", "Sentinel-2 Level-2A Atmospherically Corrected Product"),
    ("LST", "Land Surface Temperature"),
    ("MEWA", "Ministry of Environment, Water and Agriculture (KSA)"),
    ("NCEC", "National Center for Environmental Compliance (KSA)"),
    ("NDBI", "Normalized Difference Built-Up Index"),
    ("NDVI", "Normalized Difference Vegetation Index"),
    ("OSCD", "Onera Satellite Change Detection Benchmark"),
    ("PDPL", "Personal Data Protection Law (Kingdom of Saudi Arabia)"),
    ("PoC / RoC", "Precision-on-Change / Recall-on-Change"),
    ("SCL", "Scene Classification Layer (Sentinel-2 L2A)"),
    ("SGI", "Saudi Green Initiative"),
    ("SRS", "Software Requirements Specification (IEEE 29148 / CSE327)"),
    ("SSE", "Server-Sent Events"),
    ("STAC", "SpatioTemporal Asset Catalog (OGC Standard v1.0.0)"),
    ("SWIR", "Short-Wave Infrared (Sentinel-2 Band 11 at 1610 nm)"),
    ("WCAG", "Web Content Accessibility Guidelines (W3C 2.1 Level AA)"),
    ("XAI", "Explainable Artificial Intelligence (Grad-CAM++ & Spectral Attribution)"),
]


# =============================================================================
# CHAPTERS 1 -- 10 (100% RUBRIC ALIGNED)
# =============================================================================
CHAPTERS: List[ChapterData] = [
    # -------------------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION & MOTIVATION (10% - CLO1)
    # -------------------------------------------------------------------------
    ChapterData(
        number=1,
        slug="ch01_introduction_motivation",
        title="Introduction and Motivation",
        rubric_tag="Technical Criterion 2 (10%, CLO1)",
        sections=[
            SectionData(
                title="National Strategic Context and Vision 2030",
                label="sec:intro_context",
                paragraphs=[
                    (
                        "The Kingdom of Saudi Arabia is executing one of the largest land-transformation "
                        "programs in modern history under Saudi Vision 2030 [vision2030ksa]. Flagship "
                        "initiatives---including ROSHN master-planned residential communities in Riyadh, "
                        "NEOM, Red Sea Global, Qiddiya, Diriyah Gate, and coastal urban corridors in "
                        "Jeddah---are reshaping hundreds of square kilometers of desert, wadi, and "
                        "coastal landscapes every year. Simultaneously, the Saudi Green Initiative (SGI) "
                        "and the Ministry of Environment, Water and Agriculture (MEWA) are scaling "
                        "urban afforestation, center-pivot agricultural oversight, and environmental "
                        "compliance across arid basins, directly advancing UN Sustainable Development "
                        "Goals SDG 9 (Industry, Innovation & Infrastructure), SDG 11 (Sustainable Cities "
                        "& Communities), SDG 13 (Climate Action), and SDG 15 (Life on Land)."
                    ),
                    (
                        "Monitoring these vast territories through conventional field surveys or "
                        "contracted drone flights costs roughly $1,200 per km^2 and requires up to "
                        "six weeks to schedule, fly, orthorectify, and audit. Open-access orbital "
                        "constellations such as the European Space Agency (ESA) Copernicus Sentinel-2 "
                        "mission provide free 10-meter multispectral imagery every five days across "
                        "the entire Arabian Peninsula [drusch2012sentinel2]. Yet turning raw orbital "
                        "feeds into reliable, court-grade change intelligence remains an unsolved "
                        "engineering challenge in hyper-arid environments."
                    ),
                ],
            ),
            SectionData(
                title="Motivation: Why Global Satellite AI Fails in Arid Terrain",
                label="sec:intro_motivation",
                paragraphs=[
                    (
                        "Most state-of-the-art remote sensing change detection models are trained on "
                        "temperate European, North American, or East Asian urban benchmarks where "
                        "built concrete contrasts starkly against dark soil or green foliage. In "
                        "hyper-arid Saudi terrains (surface albedo alpha > 0.45), bare limestone "
                        "plateaus, pale graded earthworks, and fresh concrete share nearly identical "
                        "visible RGB reflectance. Furthermore, seasonal shifts in solar zenith angle, "
                        "atmospheric dust aerosols, migrating sand dunes, and intermittent moisture "
                        "in coastal sabkha mudflats cause dramatic radiometric swings between dates."
                    ),
                    (
                        "Our empirical audit demonstrated that applying an untuned Siamese U-Net "
                        "[daudt2018fully] directly to 91.19 km^2 of Saudi terrain produces 114 false "
                        "alarms (23.8% Pooled F1). Even planetary-scale foundation models fail when "
                        "deployed standalone: Google AlphaEarth V1 64-D embeddings [brown2025alphaearth] "
                        "generate 90 false alarms including 23 alerts inside undisturbed desert control "
                        "zones (27.0% Pooled F1), while Google Dynamic World V1 [brown2022dynamicworld] "
                        "misses 68.4% of real desert grading events (19.7% Pooled F1, 31.6% Recall)."
                    ),
                ],
                callout=CalloutBlock(
                    title="Core Engineering Motivation",
                    body=(
                        "Municipal planners and environmental auditors in Saudi Arabia do not need "
                        "another opaque black-box detector that floods dashboards with desert noise "
                        "or requires expensive GPU clusters. They need a physics-guided, explainable, "
                        "CPU-native platform that eliminates arid false alarms while preserving 100% "
                        "recall on genuine construction and agricultural transformations."
                    ),
                ),
            ),
            SectionData(
                title="Evolution from Initial Concept to TerraShift AI v6.1",
                label="sec:intro_evolution",
                paragraphs=[
                    (
                        "TerraShift AI originated as a concept to ingest bi-temporal satellite imagery "
                        "over user-defined coordinates, filter lighting variations, and quantify "
                        "ground changes. Confronting authentic Saudi Sentinel-2 Level-2A and Google "
                        "Earth Engine data drove the architecture to evolve into a disciplined "
                        "two-tier system (v6.1):"
                    ),
                ],
                bullets=[
                    "Tier 1 --- Strategic Annual Verification (TerraShift v6.0 Hybrid): Fuses Siamese U-Net spatial boundaries with authenticated Google AlphaEarth V1 64-D embeddings and directional Sentinel-2 L2A spectral guards (Delta_NDBI >= +0.025, |Delta_NDVI| >= 0.12), achieving 79.2% Pooled F1 (82.5% Macro F1) and 100% Recall.",
                    "Tier 2 --- 5-Day Tactical Autonomy (TerraShift v5.1 Tuned): Operates directly on 5-day Copernicus Sentinel-2 L2A STAC streams with zero Google Earth Engine dependency (53.5% Pooled / 64.1% Macro F1, 100% Recall, 0 desert control hits).",
                    "Full-Stack Production Platform: Seven interactive Next.js 16 + MapLibre GL workspaces backed by a FastAPI CPU inference engine (<1.5 s compute, 301 MB RAM, $0 GPU cost), integrating BFAST 2030 forecasting and IPCC Tier-1 carbon/cooling valuation.",
                ],
            ),
            SectionData(
                title="Project Objectives and Report Organization",
                label="sec:intro_objectives",
                paragraphs=[
                    (
                        "The primary objectives of Senior Project I are to: (1) establish a viable "
                        "Business Model Canvas, Feasibility Study, and project schedule (Phase 1); "
                        "(2) formalize a CSE327 / IEEE 29148 Software Requirements Specification "
                        "spanning personas, use cases, functional/non-functional requirements, and "
                        "system context (Phase 2); (3) formulate and empirically validate a hybrid "
                        "analytical model across four multi-biome Saudi corridors including a held-out "
                        "generalization test (Phase 3); and (4) design an accessible, audit-ready "
                        "UI/UX platform governed by rigorous ethical, management, and quality standards."
                    ),
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 2: LITERATURE REVIEW (5% - CLO2.1)
    # -------------------------------------------------------------------------
    ChapterData(
        number=2,
        slug="ch02_literature_review",
        title="Literature Review and Research Gap Analysis",
        rubric_tag="Technical Criterion 3 (5%, CLO2.1)",
        sections=[
            SectionData(
                title="Deep Bi-Temporal Change Detection Architectures",
                label="sec:lit_siamese",
                paragraphs=[
                    (
                        "Deep convolutional architectures transformed remote sensing change detection "
                        "by replacing hand-crafted radiometric differencing with learned spatial-contextual "
                        "representations. Daudt et al. [daudt2018fully, daudt2018urban] introduced Fully "
                        "Convolutional Siamese networks (FC-EF, FC-Siam-Conc, and FC-Siam-Diff) alongside "
                        "the Onera Satellite Change Detection (OSCD) multispectral benchmark, demonstrating "
                        "that weight-shared encoders extract aligned bi-temporal features before decoding "
                        "change masks. Subsequent transformer and attention architectures such as STANet "
                        "(LEVIR-CD) [chen2020spatial] and ChangeFormer [bandara2022transformer] improved "
                        "long-range spatial reasoning on sub-meter RGB urban datasets."
                    ),
                    (
                        "Despite strong scores on temperate benchmarks, purely visual Siamese networks "
                        "suffer severe domain shift over arid landscapes: without explicit physical "
                        "short-wave infrared (SWIR) grounding, encoder activations conflate seasonal "
                        "sand albedo fluctuations and shadow geometry with structural construction."
                    ),
                ],
            ),
            SectionData(
                title="Planetary Foundation Models and Global Land-Cover Products",
                label="sec:lit_foundation",
                paragraphs=[
                    (
                        "Recent Earth observation research has shifted toward planetary-scale "
                        "foundation models hosted on cloud platforms such as Google Earth Engine "
                        "[gorelick2017gee]. Brown et al. [brown2022dynamicworld] released Dynamic "
                        "World V1, a near-real-time 10 m Sentinel-2 land-use/land-cover (LULC) "
                        "segmentation model classifying pixels into nine semantic classes. More "
                        "recently, Google DeepMind introduced AlphaEarth Foundations V1 "
                        "[brown2025alphaearth], compressing multi-sensor optical, radar, and climate "
                        "observations into unified 64-dimensional annual embedding vectors at 10 m "
                        "resolution. Early arid-zone studies [manikandan2026alphaearth] confirmed "
                        "AlphaEarth's rich semantic expressiveness for land-cover mapping in Saudi "
                        "Arabia, but also noted sensitivity to uncalibrated cosine thresholds and "
                        "its annual-only publication cadence."
                    ),
                ],
            ),
            SectionData(
                title="Spectral Physics, Time-Series Breakpoints, and Carbon Accounting",
                label="sec:lit_physics",
                paragraphs=[
                    (
                        "Classical remote sensing physics offers domain-invariant radiometric anchors "
                        "that complement neural representations. The Normalized Difference Built-Up "
                        "Index (NDBI) [zha2003use] exploits SWIR-1 (1610 nm) versus NIR (842 nm) "
                        "reflectance to isolate impervious asphalt, concrete, and graded mineral pads, "
                        "while the Normalized Difference Vegetation Index (NDVI) [rouse1974monitoring] "
                        "tracks chlorophyll absorption in irrigated crops and urban parks. For multi-year "
                        "trajectory analysis, Verbesselt et al. [verbesselt2010bfast] formulated BFAST "
                        "(Breaks For Additive Season and Trend) to decompose satellite time series into "
                        "seasonal, trend, and structural breakpoint components. Finally, translating "
                        "detected vegetation gain into auditable climate metrics follows the 2019 "
                        "Refinement to the 2006 IPCC Guidelines for National Greenhouse Gas Inventories "
                        "[ipcc2019refinement], alongside Grad-CAM++ [chattopadhay2018gradcampp] for "
                        "interpretable neural attribution."
                    ),
                ],
            ),
            SectionData(
                title="Comparative Synthesis and Research Gaps",
                label="sec:lit_gaps",
                paragraphs=[
                    (
                        "Synthesizing the literature reveals three critical gaps that prevent direct "
                        "operational deployment of existing satellite AI tools in Saudi Arabia "
                        "(summarized in Table 2.1). TerraShift AI is explicitly architected to close "
                        "all three gaps simultaneously."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Comparative Literature Synthesis and Identified Arid-Zone Research Gaps.",
                        label="tab:lit_gaps",
                        headers=["Gap ID & Dimension", "Existing Literature Limitation", "TerraShift AI Solution"],
                        col_widths_frac=[0.22, 0.39, 0.39],
                        rows=[
                            [
                                "Gap 1: Desert False Alarms",
                                "Standalone Siamese U-Net [daudt2018fully] and AlphaEarth V1 [brown2025alphaearth] react to sand albedo, sabkha moisture, and BRDF shifts (90--114 FPs).",
                                "Hybrid fusion of Siamese boundaries + 64-D AlphaEarth embeddings + directional L2A physical guards (Delta_NDBI / Delta_NDVI): -91.2% FPs, 0 desert control hits.",
                            ],
                            [
                                "Gap 2: Annual vs. Tactical Cadence",
                                "Foundation embeddings [brown2025alphaearth] publish once per year, leaving municipal inspectors blind for up to 12 months.",
                                "Dual-tier architecture: Tier-1 Annual Hybrid (79.2% F1) paired with Tier-2 5-Day Sentinel-2 L2A Tactical engine (53.5% Pooled / 64.1% Macro F1, zero GEE wait).",
                            ],
                            [
                                "Gap 3: Blurred Boundaries & Unclipped Area",
                                "Coarse pixel heatmaps and rotated UTM raster windows inflate area estimates (>100% AOI) and reward sprawling blobs.",
                                "Connected-component vectorization, exact WGS84 AOI geometric clipping with pyproj.Geod ellipsoidal area, and localization-aware 1-to-1 bipartite evaluation.",
                            ],
                        ],
                    )
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 3: PROBLEM IDENTIFICATION, PHASE 1 & WORKING CRITERIA (10% - CLO1.2)
    # -------------------------------------------------------------------------
    ChapterData(
        number=3,
        slug="ch03_problem_working_criteria_phase1",
        title="Problem Identification, Phase 1 System Analysis, and Working Criteria",
        rubric_tag="Technical Criterion 4 (10%, CLO1.2 — Blackboard Phase 1)",
        sections=[
            SectionData(
                title="Formal Problem Statement",
                label="sec:prob_statement",
                paragraphs=[
                    (
                        "Saudi municipal authorities, giga-project PMOs, and environmental agencies "
                        "lack an affordable, automated, and scientifically verifiable software platform "
                        "capable of detecting genuine urban construction and agricultural land-use "
                        "changes across hyper-arid desert terrain without overwhelming human analysts "
                        "with radiometric false alarms. Existing workflows either rely on slow, costly "
                        "drone/manual surveys ($1,200/km^2; 4--6 week turnaround) or global satellite "
                        "AI products that exhibit unacceptable false-positive rates (>70% false alerts) "
                        "and miss bright desert grading events."
                    ),
                ],
            ),
            SectionData(
                title="Phase 1 Business Model Canvas",
                label="sec:phase1_bmc",
                paragraphs=[
                    (
                        "Following Osterwalder and Pigneur's Business Model Canvas framework "
                        "[osterwalder2010business], TerraShift AI is structured as a high-margin "
                        "B2G/Enterprise SaaS and sovereign-deployment geospatial platform aligned "
                        "with Saudi Vision 2030. Figure 3.1 presents the complete visual Business "
                        "Model Canvas, and Table 3.1 details all nine strategic building blocks."
                    ),
                ],
                figures=[
                    FigureBlock(
                        filename="fig7_business_model_canvas.png",
                        caption="TerraShift AI Strategic Business Model Canvas (Phase 1 System Analysis Deliverable).",
                        label="fig:bmc",
                        width_frac=0.96,
                    )
                ],
                tables=[
                    TableBlock(
                        caption="TerraShift AI Nine-Block Business Model Canvas Specification.",
                        label="tab:bmc_blocks",
                        headers=["BMC Block", "TerraShift AI Operational Specification"],
                        col_widths_frac=[0.24, 0.76],
                        rows=[
                            ["1. Value Propositions", "91.2% fewer desert false alarms; 5-day tactical + annual strategic audits; 95% cost reduction & 100x speedup vs. $1,200/km^2 drone surveys; $0 cloud GPU cost (1.485 s CPU); BFAST 2030 forecasts; IPCC Tier-1 carbon & audit PDFs."],
                            ["2. Customer Segments", "Giga-Project PMOs & EPCs (ROSHN, NEOM, Red Sea Global, Qiddiya, Diriyah); Sovereign Urban Planners & Ministries (RCRC, Amanat, MEWA, NCEC, SGI); ESG/Carbon Auditors (Verra, RVCM); Infrastructure Insurers."],
                            ["3. Channels", "Direct Enterprise/B2G sales to Vision 2030 delivery units; Self-service Web Map Studio SaaS; Headless REST & OGC STAC 1.0.0 API; ArcGIS Pro / QGIS plugins; LEAP, Cityscape & COP Summits."],
                            ["4. Customer Relationships", "Dedicated GIS solutions engineering; automated 5-day pass threshold alerts; tamper-evident PDF compliance dossiers; 99.9% Enterprise SLA & sovereign on-prem support."],
                            ["5. Revenue Streams", "Tiered Annual SaaS: Pro ($490/mo or $24k/yr enterprise tier, 2.5k km^2), Enterprise ($2,500+/mo or $75k/yr, 15k km^2), Sovereign/Gov ($250k+/yr unlimited); metered km^2 overage ($0.75--$2.50/km^2/mo); commercial tasking pass-through."],
                            ["6. Key Resources", "Desert-calibrated Siamese U-Net weights; verified 91.19 km^2 Saudi multi-biome benchmark; Sentinel-2 lossless tile cache; CPU-optimized PyTorch/FastAPI inference stack; interdisciplinary CS & geospatial team."],
                            ["7. Key Activities", "Bi-temporal Siamese & AlphaEarth hybrid R&D; automated 5-day Sentinel-2 STAC ingestion; BFAST breakpoint modeling; IPCC 4-pool carbon & Delta_LST accounting; compliance dossier generation."],
                            ["8. Key Partners", "ESA Copernicus Sentinel-2 & AWS Open Data Earth Search; Google Earth Engine; Commercial tasking (Planet 3 m, Maxar 30 cm optional); KSA Sovereign Cloud (AWS Bahrain, GCP Dammam, CNTXT); KAUST/KACST."],
                            ["9. Cost Structure", "R&D and engineering (35--40%); lightweight compute & tile storage (25--30%, drastically minimized by 301 MB CPU footprint); optional commercial tasking APIs (20--25%); enterprise compliance & ISO/SOC2/PDPL audits (10--15%)."],
                        ],
                    )
                ],
            ),
            SectionData(
                title="Phase 1 Multi-Dimensional Feasibility Study",
                label="sec:phase1_feasibility",
                paragraphs=[
                    (
                        "A five-dimensional Feasibility Study was conducted during Phase 1 (due "
                        "September 24, 2026) to verify technical, economic, operational, legal, and "
                        "schedule viability before committing to full-scale software engineering "
                        "(Table 3.2)."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="TerraShift AI Phase 1 Multi-Dimensional Feasibility Study Matrix.",
                        label="tab:feasibility",
                        headers=["Dimension", "Assessment Criteria & Findings", "Verdict"],
                        col_widths_frac=[0.18, 0.68, 0.14],
                        rows=[
                            ["Technical Feasibility", "Open Sentinel-2 L2A COGs (AWS STAC v1.0.0) and Google AlphaEarth V1 (GEE OAuth2) are publicly accessible. CPU-native PyTorch inference completes a 25 km^2 corridor in 1.485 s within 301 MB RAM, eliminating GPU bottlenecks.", "HIGH (Verified)"],
                            ["Economic Feasibility", "Core infrastructure incurs $0 recurring cloud GPU cost and $0 imagery acquisition cost. Replaces ~$1,200/km^2 drone surveys with automated sub-2-second telemetry (>95% unit cost savings). Positive ROI within first municipal pilot.", "HIGH (Verified)"],
                            ["Operational Feasibility", "Browser-based Next.js 16 + MapLibre GL platform requires zero desktop GIS installation. Unified Geospatial Analyst workflow serves planners, environmental auditors, and compliance officers with one-click PDF/GeoJSON outputs.", "HIGH (Verified)"],
                            ["Legal & Regulatory", "10 m Sentinel-2 GSD cannot identify individuals or license plates (privacy-preserving by physics). Supports KSA PDPL [sdaia2023pdpl] and sovereign air-gapped hosting in KSA cloud zones (GCP Dammam / CNTXT). Open ESA Copernicus license permits commercial use.", "HIGH (Compliant)"],
                            ["Schedule Feasibility", "16-week Fall 2026 semester roadmap decomposed into four phases (System Analysis, SRS & Design, Implementation & 7-Model Evaluation, Final Report & Defense) with buffer around Midterm (10/21) and Phase 3 (12/06).", "FEASIBLE (On Track)"],
                        ],
                    )
                ],
            ),
            SectionData(
                title="Working Criteria and Defense Readiness Gates",
                label="sec:working_criteria",
                paragraphs=[
                    (
                        "To ensure objective engineering accountability, TerraShift AI enforces eight "
                        "quantitative Working Criteria (Defense Readiness Gates 1--8, Table 3.3). "
                        "No claim is accepted without reproducible empirical evidence and automated "
                        "CI verification."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Quantitative Working Criteria and Defense Readiness Gating Matrix (v6.1).",
                        label="tab:working_criteria",
                        headers=["Gate", "Working Criterion", "Target Threshold", "Verified v6.1 Result"],
                        col_widths_frac=[0.12, 0.40, 0.22, 0.26],
                        rows=[
                            ["Gate 1", "Production Build, TypeScript Strict & Lint Sweep", "0 errors, 0 warnings", "PASSED (0 warnings)"],
                            ["Gate 2", "Automated Backend (Pytest) & Frontend (Vitest) Tests", "100% pass rate", "PASSED (32 Py + 8 Web)"],
                            ["Gate 3", "Reproducible 7-Model Multi-Paradigm Leaderboard", "All 7 models evaluated", "PASSED (79.2% / 82.5% F1)"],
                            ["Gate 4", "Authentic Satellite Data Integrity (Zero Synthetic)", "allow_synthetic=False", "PASSED (Live STAC + GEE)"],
                            ["Gate 5", "Multi-Biome Saudi Evaluation Coverage", ">=4 corridors, >=80 km^2", "PASSED (4 corr., 91.19 km^2)"],
                            ["Gate 6", "Arid Desert False-Alarm Suppression", ">=50% FP reduction", "PASSED (-91.2%; 114->10)"],
                            ["Gate 7", "Zero-Tuning Held-Out Generalization (Al-Kharj)", "Recall >=80%, 0 Ctrl", "PASSED (100% Recall, 84.2% F1)"],
                            ["Gate 8", "Pure Commodity CPU Compute & Memory Footprint", "<2.0 s, <500 MB RAM", "PASSED (1.485 s, 301 MB)"],
                        ],
                    )
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 4: SW DESIGN FOR REQUIREMENTS ENGINEERING (10% - CLO2.2-2.3)
    # -------------------------------------------------------------------------
    ChapterData(
        number=4,
        slug="ch04_sw_design_requirements_phase2",
        title="Software Design for Requirements Engineering (Phase 2 SRS)",
        rubric_tag="Technical Criterion 5 (10%, CLO2.2--2.3 — Blackboard Phase 2 CSE327 SRS)",
        sections=[
            SectionData(
                title="Stakeholder Analysis and Target User Personas",
                label="sec:srs_personas",
                paragraphs=[
                    (
                        "Adhering to ISO/IEC/IEEE 29148:2018 [ieee29148] and the CSE327 Software "
                        "Requirements Specification methodology [sommerville2016software], system "
                        "requirements are anchored in three real-world Saudi operational personas "
                        "operating under a unified Geospatial Analyst primary actor role (Table 4.1)."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Target User Personas, Operational Goals, Pain Points, and Use Case Mapping.",
                        label="tab:personas",
                        headers=["Persona & Role", "Operational Goal", "Core Pain Point", "Use Cases"],
                        col_widths_frac=[0.22, 0.32, 0.34, 0.12],
                        rows=[
                            ["Faisal Al-Subaie (36) — Senior City Planner, ROSHN Sedra (Riyadh)", "Track new roads, earthworks, and housing pads across ROSHN Sedra; export clean GeoJSON/PDF files.", "Drone photography takes 6 weeks to schedule and stitch; standard satellite tools trigger dozens of false alerts on bare limestone.", "UC-1, UC-2, UC-5"],
                            ["Noura Al-Ghamdi (31) — Environmental & Ag. Auditor, Green Riyadh / MEWA", "Monitor circular center-pivot irrigation in Al-Jouf and urban tree planting in Riyadh; quantify carbon & cooling.", "Field visits across massive desert farms are slow and expensive; existing tools cannot translate NDVI into IPCC carbon tons.", "UC-1, UC-2, UC-4"],
                            ["Mazen Al-Zahrani (41) — Environmental Compliance Specialist, NCEC", "Monitor coastal sabkha mudflats in Jeddah and industrial logistics in Al-Kharj for regulatory compliance.", "Global AI models mistake dry sand or wet coastal sabkha for illegal construction, causing wasted field inspection trips.", "UC-3, UC-4, UC-6"],
                        ],
                    )
                ],
            ),
            SectionData(
                title="Use Case Model, Traceability Matrix (FR x UC), and Specifications",
                label="sec:srs_usecases",
                paragraphs=[
                    (
                        "Six goal-level use cases (UC-1 through UC-6) formalize end-to-end user "
                        "interactions across the platform (Figure 4.1). Table 4.2 maps Functional "
                        "Requirements (rows) to Use Cases (columns), and Table 4.3 provides full "
                        "Use Case descriptions including actors, preconditions, main flows, and "
                        "verification tests/constraints."
                    ),
                ],
                figures=[
                    FigureBlock(
                        filename="fig11_use_case_uml.png",
                        caption="TerraShift AI Use Case UML Diagram (UC-1 through UC-6) with external actors.",
                        label="fig:uc_uml",
                        width_frac=0.92,
                    )
                ],
                tables=[
                    TableBlock(
                        caption="Requirements Traceability Matrix (Functional Requirements as Rows x Use Cases as Columns).",
                        label="tab:fr_uc_matrix",
                        headers=["Req ID & Title", "UC-1", "UC-2", "UC-3", "UC-4", "UC-5", "UC-6"],
                        col_widths_frac=[0.40, 0.10, 0.10, 0.10, 0.10, 0.10, 0.10],
                        rows=[
                            ["FR-01: Spatial AOI Delineation", "X", "X", "---", "X", "X", "X"],
                            ["FR-02: Bitemporal STAC & GEE Ingest", "X", "X", "X", "---", "X", "X"],
                            ["FR-03: Multi-Model AI Inference", "X", "---", "X", "---", "X", "X"],
                            ["FR-04: Directional Spectral Guards", "X", "---", "X", "---", "---", "X"],
                            ["FR-05: WGS84 Geodesic Vectorization", "X", "---", "---", "X", "---", "X"],
                            ["FR-06: Interactive WebGL Cartography", "X", "X", "X", "---", "X", "---"],
                            ["FR-07: Audit PDF & IPCC Carbon Export", "---", "---", "---", "X", "---", "---"],
                        ],
                    ),
                    TableBlock(
                        caption="Detailed Use Case Specifications, Acceptance Tests, and Operational Constraints.",
                        label="tab:use_cases",
                        headers=["UC ID & Actor", "Preconditions", "Main Flow Summary", "Acceptance Tests & Constraints"],
                        col_widths_frac=[0.18, 0.18, 0.32, 0.32],
                        rows=[
                            ["UC-1: Detect Changes (Analyst)", "Valid WGS84 AOI; T1/T2 dates selected.", "Stream L2A COGs -> SCL mask -> Siamese + AlphaEarth + NDBI/NDVI guards -> clip GeoJSON.", "Test: 19/19 GT recalled, 0 Ctrl hits; Constraint: <2.0 s CPU, allow_synthetic=False."],
                            ["UC-2: Inspect Layers (Analyst)", "Completed inference or corridor load.", "Toggle True Color, NDVI, NDBI, and posterior overlays on synchronized split-screen.", "Test: 60 FPS WebGL pan/zoom; Constraint: WCAG 2.1 AA >=4.5:1 contrast."],
                            ["UC-3: Verify 7 Models (Analyst)", "Saudi benchmark scorecard loaded.", "Compare 7 architectures (Pooled/Macro F1), inspect Grad-CAM++ & 10-band attribution.", "Test: Leaderboard matches scorecard JSON; Constraint: Zero synthetic tensors."],
                            ["UC-4: Carbon & PDF (Auditor)", "Vegetation/change polygons vectorized.", "Compute IPCC 4-pool (AGB/BGB/SOC/Dead Wood) + Delta_LST cooling -> export PDF.", "Test: PDF embeds STAC IDs & WGS84 area; Constraint: Exact shapely AOI clip."],
                            ["UC-5: 2030 Forecast (Planner)", "Multi-epoch 2017--2024 archive.", "Run BFAST breakpoint slope detection -> project 2030 urban contagion rings.", "Test: Breakpoint p < 0.0001 verified; Constraint: Deterministic spline fit."],
                            ["UC-6: Pair Lab & Alerts (Inspector)", "Custom T1/T2 GeoTIFFs or Watchlist.", "Upload custom pair or poll 5-day AWS STAC feed -> flag threshold breaches.", "Test: <2.0 s processing, <=500 MB RAM; Constraint: Pydantic schema check."],
                        ],
                    ),
                ],
            ),
            SectionData(
                title="Functional and Non-Functional Requirements Specification",
                label="sec:srs_fr_nfr",
                paragraphs=[
                    (
                        "Tables 4.3 and 4.4 codify the seven SMART Functional Requirements (FR-01 "
                        "through FR-07) and six Non-Functional Requirements (NFR-01 through NFR-06) "
                        "governing TerraShift AI."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Functional Requirements Specification (FR-01 through FR-07).",
                        label="tab:fr_spec",
                        headers=["Req ID", "Title", "Functional Specification", "Priority"],
                        col_widths_frac=[0.11, 0.22, 0.55, 0.12],
                        rows=[
                            ["FR-01", "Spatial AOI Delineation", "Allow users to define an AOI via interactive map drawing, WGS84 bounding box coordinates, or predefined Saudi corridor presets.", "Essential"],
                            ["FR-02", "Bitemporal Data Acquisition", "Query, stream, cloud-mask (SCL), and co-register authentic Sentinel-2 L2A COGs via AWS STAC v1.0.0 and AlphaEarth 64-D embeddings via GEE.", "Essential"],
                            ["FR-03", "Multi-Model Inference", "Execute user-selectable change detection engines: TerraShift v6.0 Hybrid, v5.1 Tactical, Siamese U-Net, AlphaEarth, Dynamic World, and Spectral CVA.", "Essential"],
                            ["FR-04", "Directional Physical Guards", "Apply electromagnetic guards (Delta_NDBI >= +0.025, |Delta_NDVI| >= 0.12) to filter candidate masks and suppress hyper-arid desert false alarms.", "Essential"],
                            ["FR-05", "Geodesic Vectorization", "Convert binary masks to RFC 7946 GeoJSON polygons, prune micro-artifacts (<3,500 m^2), clip to exact WGS84 AOI, and compute pyproj.Geod area.", "Essential"],
                            ["FR-06", "Interactive WebGL Cartography", "Render hardware-accelerated 60 FPS MapLibre GL split-screen maps with spectral composite toggling and polygon inspection popups.", "Essential"],
                            ["FR-07", "Audit-Grade PDF & Carbon Export", "Generate verifiable PDF inspection dossiers embedding STAC scene IDs, geodesic metrics, IPCC Tier-1 4-pool carbon, and Delta_LST cooling.", "Essential"],
                        ],
                    ),
                    TableBlock(
                        caption="Non-Functional Requirements Specification (NFR-01 through NFR-06).",
                        label="tab:nfr_spec",
                        headers=["Req ID", "Quality Attribute", "Measurable Target & Enforcement Gate"],
                        col_widths_frac=[0.12, 0.24, 0.64],
                        rows=[
                            ["NFR-01", "CPU Compute Latency", "Pure local inference and geodesic vectorization for a standard 25 km^2 corridor shall complete in <2.0 s on commodity CPU (verified: 1.485 s)."],
                            ["NFR-02", "Memory Efficiency", "Peak resident RAM footprint during full pipeline execution shall remain <=500 MB (verified: 301 MB)."],
                            ["NFR-03", "Zero Cloud GPU Cost", "Core platform inference and satellite ingestion shall incur $0 recurring cloud GPU or commercial imagery fees."],
                            ["NFR-04", "End-to-End Type Safety", "Enforce TypeScript strict mode (noImplicitAny, strictNullChecks) in Next.js 16 and Pydantic v2 runtime schema validation in FastAPI."],
                            ["NFR-05", "Accessibility (WCAG 2.1 AA)", "Comply with W3C WCAG 2.1 AA [wcag21]: >=4.5:1 text contrast, semantic landmarks, full keyboard navigation, and prefers-reduced-motion."],
                            ["NFR-06", "CI & Build Reliability", "Zero ESLint/TypeScript warnings, clean Next.js production build, and 100% passing automated tests (32 Pytest + 8 Vitest)."],
                        ],
                    ),
                ],
            ),
            SectionData(
                title="System Context Diagram, Layered Architecture, and SSE Protocol",
                label="sec:srs_architecture",
                paragraphs=[
                    (
                        "Figure 4.1 illustrates the Level-0 System Context Diagram depicting data "
                        "flows between the Geospatial Analyst, ESA Copernicus / AWS STAC, Google "
                        "Earth Engine, the CPU-native Smart AI Processing Engine, and the Environmental "
                        "& Carbon Ledger. Internally, TerraShift AI implements a decoupled client-server "
                        "architecture (Table 4.5) communicating over OpenAPI 3.1 REST and real-time "
                        "Server-Sent Events (SSE) progress telemetry."
                    ),
                ],
                figures=[
                    FigureBlock(
                        filename="fig8_system_context_diagram.png",
                        caption="TerraShift AI Level-0 System Context Diagram showing external satellite feeds, AI processing engine, and carbon audit ledger.",
                        label="fig:system_context",
                        width_frac=0.95,
                    ),
                    FigureBlock(
                        filename="fig12_sequence_dfd.png",
                        caption="(a) End-to-End Inference Sequence Diagram (SSE) and (b) Level-1 Data Flow Diagram (DFD).",
                        label="fig:seq_dfd",
                        width_frac=0.95,
                    ),
                    FigureBlock(
                        filename="fig13_state_diagram.png",
                        caption="Pipeline State Transition Diagram showing SSE telemetry progression and RFC 7807 error guards.",
                        label="fig:state_diagram",
                        width_frac=0.92,
                    ),
                    FigureBlock(
                        filename="fig14_class_er_diagrams.png",
                        caption="(a) Backend FastAPI & ML Class Diagram and (b) Entity-Relationship (ER) Database Schema.",
                        label="fig:class_er",
                        width_frac=0.95,
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Decoupled Full-Stack Software Architecture and Subsystem Contracts.",
                        label="tab:architecture",
                        headers=["Subsystem", "Technology Stack", "Protocol / Contract", "Latency Bound"],
                        col_widths_frac=[0.24, 0.26, 0.30, 0.20],
                        rows=[
                            ["Presentation Tier", "Next.js 16 (React 19, TS Strict)", "HTTP / REST / SSE Stream", "< 50 ms TTFB"],
                            ["Cartographic Engine", "MapLibre GL (GPU WebGL)", "RFC 7946 GeoJSON + Raster Tiles", "60 FPS Render"],
                            ["Inference API Tier", "Python 3.12 / FastAPI / Pydantic", "OpenAPI 3.1 + RFC 7807 Errors", "< 15 ms Routing"],
                            ["STAC COG Streamer", "rasterio / GDAL HTTP Range", "OGC STAC v1.0.0 [stac2023spec]", "< 600 ms Window"],
                            ["GEE Foundation Bridge", "earthengine-api (OAuth2)", "NPY Tensor Cache (no synthetic)", "< 25 ms Cached"],
                            ["Hybrid AI & Guards", "PyTorch 2.4 CPU + NumPy", "6-Band L2A + 64-D AlphaEarth", "< 540 ms Compute"],
                            ["Geodesic Vectorizer", "shapely + pyproj.Geod", "Exact WGS84 AOI Intersection", "< 60 ms Vectorize"],
                        ],
                    )
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 5: APPROPRIATE ANALYTICAL MODEL & RESULTS (10%)
    # -------------------------------------------------------------------------
    ChapterData(
        number=5,
        slug="ch05_analytical_model_results",
        title="Analytical Model, Methodology, and Verified Saudi Benchmark Results",
        rubric_tag="Technical Criterion 6 (10%)",
        sections=[
            SectionData(
                title="Two-Tier Hybrid Analytical Formulation",
                label="sec:model_formulation",
                paragraphs=[
                    (
                        "To resolve the fundamental tension between high-precision desert false-alarm "
                        "rejection and rapid sub-monthly monitoring, TerraShift AI formalizes a "
                        "two-tier analytical model built on a 10-step processing pipeline: (01) AWS "
                        "STAC Sentinel-2 L2A ingestion, (02) GEE AlphaEarth 64-D extraction, (03) "
                        "Dynamic World reference context, (04) Scene Classification Layer (SCL) cloud "
                        "and cirrus masking, (05) physical spectral index derivation, (06) hybrid "
                        "neural-foundation fusion, (07) connected-component geodesic vectorization, "
                        "(08) localization-aware auditing, (09) IPCC Tier-1 carbon & Delta_LST "
                        "estimation, and (10) PDF/GeoJSON dossier export."
                    ),
                    (
                        "Given co-registered 6-band Sentinel-2 L2A Bottom-of-Atmosphere reflectance "
                        "tensors X_T1, X_T2 in R^(6xHxW) (Blue B02, Green B03, Red B04, NIR B08, "
                        "SWIR-1 B11, SWIR-2 B12) and unit-normalized 64-D Google AlphaEarth annual "
                        "embeddings E_T1, E_T2 in R^(64xHxW), the physical spectral indices and "
                        "foundation cosine distance are defined as:"
                    ),
                ],
                equations=[
                    EquationBlock(
                        latex=r"\text{NDBI} = \frac{B_{11} - B_{08}}{B_{11} + B_{08} + \epsilon}, \qquad \text{NDVI} = \frac{B_{08} - B_{04}}{B_{08} + B_{04} + \epsilon}",
                        plain="NDBI = (B11 - B08) / (B11 + B08 + eps) ;   NDVI = (B08 - B04) / (B08 + B04 + eps)",
                    ),
                    EquationBlock(
                        latex=r"D_{\text{AE}}(x,y) = 1 - \frac{\langle \mathbf{E}_{T_1}(x,y),\, \mathbf{E}_{T_2}(x,y) \rangle}{\norm{\mathbf{E}_{T_1}(x,y)}_2 \norm{\mathbf{E}_{T_2}(x,y)}_2}",
                        plain="D_AE(x,y) = 1 - <E_T1(x,y), E_T2(x,y)> / (||E_T1||_2 * ||E_T2||_2)",
                    ),
                    EquationBlock(
                        latex=r"\mathcal{M}_{\text{v6.0}}(x,y) = \mathbb{I}\!\left[\left(P_{\text{siam}}(x,y) \ge \tau_s\right) \land \left(D_{\text{AE}}(x,y) \ge \tau_a\right) \land \left(\Delta\text{NDBI} \ge +0.025 \;\lor\; \abs{\Delta\text{NDVI}} \ge 0.12\right)\right]",
                        plain="M_v6.0(x,y) = 1[ (P_siam >= tau_s) AND (D_AE >= tau_a) AND (Delta_NDBI >= +0.025 OR |Delta_NDVI| >= 0.12) ]",
                    ),
                ],
            ),
            SectionData(
                title="Exact WGS84 Geodesic Clipping and Localization-Aware Bipartite Evaluation",
                label="sec:model_evaluation_protocol",
                paragraphs=[
                    (
                        "Sentinel-2 L2A COGs are projected in UTM zones (EPSG:32637/32638). Naive "
                        "reprojection of a WGS84 bounding box into UTM expands pixel window corners "
                        "by ~0.2% due to grid convergence, occasionally causing unclipped area "
                        "percentages to exceed 100%. TerraShift AI eliminates this geometric defect "
                        "by clipping every vectorized polygon P against the exact analytic WGS84 AOI "
                        "bounding box (P_clip = P intersect Box(AOI)) before integrating ellipsoidal "
                        "area on WGS84 via pyproj.Geod."
                    ),
                    (
                        "To prevent models from gaming event metrics via sprawling blobs, evaluation "
                        "uses a Localization-Aware Greedy 1-to-1 Bipartite Matching Protocol governed "
                        "by Recall-on-Change (RoC = Area(P cap G) / Area(G)), Precision-on-Change "
                        "(PoC = Area(P cap G) / Area(P)), and Parcel IoU. A polygon P matches reference "
                        "parcel G if and only if physical coverage (Area(P cap G) >= 3,500 m^2 or "
                        "RoC >= 0.08) and localization purity (PoC >= 0.15 and IoU >= 0.05, or "
                        "PoC >= 0.30 for surgical sub-parcel detections) both hold. Both Pooled (Micro) "
                        "and Corridor Macro-Averaged F1 are reported side-by-side for full transparency."
                    ),
                ],
            ),
            SectionData(
                title="BFAST 2030 Trajectory Forecasting and IPCC Tier-1 Carbon Accounting",
                label="sec:model_bfast_carbon",
                paragraphs=[
                    (
                        "Beyond bi-temporal change masks, TerraShift AI models multi-year urban "
                        "dynamics using BFAST harmonic breakpoint decomposition [verbesselt2010bfast] "
                        "over 2017--2024 Sentinel-2 composites to detect structural construction "
                        "onset dates and project urban contagion rings through Vision 2030. For "
                        "greening and agricultural corridors, net biomass gain is translated into "
                        "verifiable carbon sequestration across four IPCC Tier-1 pools [ipcc2019refinement] "
                        "--- Above-Ground Biomass (AGB), Below-Ground Biomass (BGB), Soil Organic "
                        "Carbon (SOC), and Dead Wood --- alongside thermal Urban Heat Island cooling "
                        "(Delta_LST, achieving up to -3.8 deg C canopy cooling and >142,000 tCO2e tracked)."
                    ),
                ],
            ),
            SectionData(
                title="Verified 7-Model Saudi Benchmark Results (91.19 km^2)",
                label="sec:model_results",
                paragraphs=[
                    (
                        "All seven competing model paradigms were evaluated head-to-head on authentic, "
                        "unmodified Copernicus Sentinel-2 L2A and Google Earth Engine data "
                        "(allow_synthetic=False) across four Saudi corridors totaling 91.19 km^2 "
                        "(19 ground-truth events + 4 Negative Control Zones): Riyadh ROSHN Sedra "
                        "(17.88 km^2), Jeddah North Obhur (18.31 km^2), Al-Jouf Wadi As-Sirhan "
                        "(26.82 km^2), and the frozen-hyperparameter held-out Al-Kharj Industrial "
                        "corridor (28.18 km^2). Table 5.1 and Figures 5.1--5.6 present the complete "
                        "empirical results."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Verified 7-Model Saudi Arabia Benchmark Leaderboard (91.19 km^2, 19 Events, Localization-Aware 1-to-1).",
                        label="tab:leaderboard",
                        headers=["Rank & Model Architecture", "Modality", "Pooled P", "Macro P", "Recall", "Pooled F1", "Macro F1", "FPs", "Ctrl Hits"],
                        col_widths_frac=[0.28, 0.17, 0.08, 0.08, 0.08, 0.08, 0.08, 0.07, 0.08],
                        rows=[
                            ["1. TerraShift v6.0 Hybrid", "S2 6-Band + AE 64-D", "65.5%", "70.1%", "100.0%", "79.2%", "82.5%", "10", "0"],
                            ["2. TerraShift v5.1 Tactical", "S2 L2A 6-Band (5-Day)", "36.5%", "47.2%", "100.0%", "53.5%", "64.1%", "33", "0"],
                            ["3. Google AlphaEarth V1 Alone", "GEE AE V1 64-D", "15.9%", "19.0%", "89.5%", "27.0%", "31.4%", "90", "23"],
                            ["4. Spectral Physics Baseline", "S2 L2A NDBI/NDVI", "15.4%", "15.5%", "94.7%", "26.5%", "26.7%", "99", "1"],
                            ["5. Untuned Siamese U-Net", "S2 RGB Baseline", "13.7%", "14.6%", "94.7%", "23.8%", "25.3%", "114", "5"],
                            ["6. Google Dynamic World V1", "GEE DW LULC", "14.3%", "24.7%", "31.6%", "19.7%", "27.9%", "36", "6"],
                            ["7. AlphaEarth + DW Combined", "GEE AE + DW", "13.3%", "35.7%", "21.1%", "16.3%", "25.9%", "26", "4"],
                        ],
                    ),
                    TableBlock(
                        caption="Per-Corridor Multi-Biome Performance Breakdown (TerraShift v6.0 Hybrid vs. Baselines).",
                        label="tab:per_corridor",
                        headers=["Saudi Corridor & Biome", "Area", "GT Events", "v6.0 Hybrid F1", "Standalone AE F1", "Ctrl Zone Hits"],
                        col_widths_frac=[0.30, 0.12, 0.12, 0.16, 0.16, 0.14],
                        rows=[
                            ["Riyadh ROSHN Sedra (Urban Earthworks)", "17.88 km^2", "5 GT + 1 Ctrl", "83.3%", "21.3%", "0 (AE: 3)"],
                            ["Jeddah North Obhur (Coastal / Sabkha)", "18.31 km^2", "5 GT + 1 Ctrl", "90.9%", "28.6%", "0 (AE: 9)"],
                            ["Al-Jouf Wadi As-Sirhan (Center-Pivot Ag)", "26.82 km^2", "5 GT + 1 Ctrl", "71.4%", "44.4%", "0 (AE: 1)"],
                            ["Al-Kharj Industrial [HELD-OUT Zero-Tune]", "28.18 km^2", "4 GT + 1 Ctrl", "84.2%", "31.4%", "0 (AE: 10)"],
                        ],
                    ),
                ],
                figures=[
                    FigureBlock(
                        filename="fig5_leaderboard_pooled_vs_macro.png",
                        caption="Pooled vs. Macro Event F1 and False Alarm / Negative Control Zone comparison across all 7 models.",
                        label="fig:leaderboard",
                        width_frac=0.94,
                    ),
                    FigureBlock(
                        filename="fig6_localization_sensitivity_curve.png",
                        caption="Localization strictness sensitivity sweep across four matching regimes (Relaxed, Standard, Moderate, Strict) and per-corridor precision.",
                        label="fig:sensitivity",
                        width_frac=0.94,
                    ),
                    FigureBlock(
                        filename="fig1_riyadh_multimodal_plate.png",
                        caption="Multi-modal forensic plate: Riyadh ROSHN Sedra (17.88 km^2) showing L2A T1/T2, Delta_NDBI, Siamese posterior, AlphaEarth cosine distance, and v6.0 verified overlay.",
                        label="fig:riyadh",
                        width_frac=0.92,
                    ),
                    FigureBlock(
                        filename="fig2_jeddah_multimodal_plate.png",
                        caption="Multi-modal forensic plate: Jeddah North Obhur coastal corridor (18.31 km^2) achieving 90.9% F1 with zero coastal sabkha false alarms.",
                        label="fig:jeddah",
                        width_frac=0.92,
                    ),
                    FigureBlock(
                        filename="fig3_aljouf_multimodal_plate.png",
                        caption="Multi-modal forensic plate: Al-Jouf Wadi As-Sirhan center-pivot irrigated agriculture (26.82 km^2).",
                        label="fig:aljouf",
                        width_frac=0.92,
                    ),
                    FigureBlock(
                        filename="fig4_alkharj_heldout_plate.png",
                        caption="Multi-modal forensic plate: Held-out Al-Kharj Industrial corridor (28.18 km^2, zero hyperparameter tuning) achieving 84.2% Hybrid F1 and 100% Recall.",
                        label="fig:alkharj",
                        width_frac=0.92,
                    ),
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 6: UI/UX DESIGN (10% - CLO2)
    # -------------------------------------------------------------------------
    ChapterData(
        number=6,
        slug="ch06_ui_ux_design",
        title="User Interface and User Experience (UI/UX) Design",
        rubric_tag="Technical Criterion 7 (10%, CLO2)",
        sections=[
            SectionData(
                title="Information Architecture: Seven Production Web Workspaces",
                label="sec:uiux_ia",
                paragraphs=[
                    (
                        "TerraShift AI replaces complex desktop GIS workflows with a cohesive, "
                        "zero-install web studio engineered in Next.js 16, React 19, Tailwind CSS, "
                        "and GPU-accelerated MapLibre GL. Every route maps directly to a core persona "
                        "workflow while preserving shared AOI state across modules (Table 6.1 and "
                        "Figure 6.1)."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="TerraShift AI Seven-Workspace Information Architecture and UX Capabilities.",
                        label="tab:workspaces",
                        headers=["Route", "Workspace Title", "Primary UX Features & User Value"],
                        col_widths_frac=[0.16, 0.24, 0.60],
                        rows=[
                            ["/", "Main Dashboard Overview", "Split-screen before/after comparison over Riyadh ROSHN Sedra, corridor selector, KPI telemetry cards, and live anomaly summary."],
                            ["/analyze", "Spectral Map Studio", "Interactive 60 FPS WebGL MapLibre GL canvas, custom AOI drawing, NDVI/NDBI spectral toggling, live SSE progress telemetry, and PDF/GeoJSON export."],
                            ["/benchmarks", "Accuracy Leaderboard & XAI", "Interactive 7-model Saudi benchmark table, Grad-CAM++ [chattopadhay2018gradcampp] visual attribution heatmaps, and 10-band spectral contribution bars."],
                            ["/timeline", "Growth Trajectory & 2030", "BFAST 2017--2024 breakpoint chart (+310% slope detection), multi-epoch Sentinel-2 ledger, and 2030 urban contagion forecast map."],
                            ["/lab", "Custom Pair Lab", "Drag-and-drop bi-temporal satellite image upload, Siamese posterior visualization, and UTM centroid / area polygon inspection table."],
                            ["/carbon", "Carbon & Cooling Ledger", "IPCC Tier-1 4-pool biomass breakdown (AGB, BGB, SOC, Dead Wood), thermal Delta_LST canopy cooling overlay (-3.8 deg C), and net tCO2e sink."],
                            ["/watchlist", "City Watchlist & STAC", "Continuous 5-day monitoring across 5 active Saudi corridors with OGC STAC 1.0.0 JSON manifest inspection and threshold breach alerts."],
                        ],
                    )
                ],
                figures=[
                    FigureBlock(
                        filename="fig9_ui_ux_workspaces.png",
                        caption="Production UI/UX visual showcase across all 7 TerraShift AI workspaces: (1) Main Dashboard, (2) Spectral Map Studio, (3) Accuracy Leaderboard & XAI, (4) 2030 Growth Timeline, (5) Custom Pair Lab, (6) Carbon & Cooling, and (7) City Watchlist.",
                        label="fig:uiux_workspaces",
                        width_frac=0.95,
                    )
                ],
            ),
            SectionData(
                title="Design System, Accessibility (WCAG 2.1 AA), and RTL Readiness",
                label="sec:uiux_design_system",
                paragraphs=[
                    (
                        "Visual cohesion and human-factors ergonomics are enforced systematically "
                        "through a centralized TypeScript design-token module rather than ad-hoc "
                        "inline styling:"
                    ),
                ],
                bullets=[
                    "8pt Spatial Grid & Responsive Scale: All paddings, card gutters, and HUD overlays follow strict 8pt multiples (8, 16, 24, 32 px), scaling cleanly from 375 px mobile viewports to 4K municipal command-center monitors.",
                    "Semantic Color Tokens & Contrast: High-contrast palette pairing deep Navy (#0D3373), Saudi Emerald (#127345), and Slate Ink (#1E293B) on neutral surfaces (#F8FAFC), verified at >=4.5:1 text contrast ratio under W3C WCAG 2.1 Level AA [wcag21].",
                    "Motion Discipline & Reduced-Motion Support: Transitions animate exclusively GPU-composited transform and opacity properties (0 layout thrashing) and honor prefers-reduced-motion media queries.",
                    "Keyboard-First & Arabic RTL Readiness: Full Tab/Enter/Escape keyboard focus rings, ARIA live regions for SSE inference updates, and logical CSS properties (margin-inline, padding-inline) preparing seamless Arabic right-to-left localization for Saudi ministries.",
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 7: PROJECT MANAGEMENT (5%)
    # -------------------------------------------------------------------------
    ChapterData(
        number=7,
        slug="ch07_project_management",
        title="Project Management, Schedule, and Risk Governance",
        rubric_tag="Technical Criterion 9 (5% — Blackboard Phase 1 Gantt Chart)",
        sections=[
            SectionData(
                title="Semester Schedule, Milestones, and Gantt Chart",
                label="sec:pm_gantt",
                paragraphs=[
                    (
                        "Project execution follows a disciplined 16-week iterative lifecycle aligned "
                        "strictly with Effat University's Senior Project I Blackboard milestones "
                        "(Fall 2026: September 1 through December 16, 2026). Figure 7.1 displays the "
                        "complete project Gantt chart highlighting every graded LMS submission gate: "
                        "Business Model Canvas & Gantt Chart (09/17), Feasibility Study (09/24), "
                        "Midterm Exam & Gate Review (10/21), Term Paper (11/26), Phase 3 Implementation "
                        "& Benchmark Verification (12/06), Final Written Report (12/13), and Final "
                        "Defense Presentation (12/16)."
                    ),
                ],
                figures=[
                    FigureBlock(
                        filename="fig10_project_gantt_chart.png",
                        caption="TerraShift AI Senior Project I Schedule and LMS Milestone Gantt Chart (Fall 2026).",
                        label="fig:gantt",
                        width_frac=0.96,
                    )
                ],
            ),
            SectionData(
                title="Team Organization and RACI Responsibility Matrix",
                label="sec:pm_raci",
                paragraphs=[
                    (
                        "Clear ownership across research, machine learning, full-stack engineering, "
                        "and academic governance is codified in the RACI matrix (Table 7.1), where "
                        "R = Responsible, A = Accountable, C = Consulted, and I = Informed."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Group 18 Team Roles and RACI Responsibility Matrix.",
                        label="tab:raci",
                        headers=["Work Package / Deliverable", "Omar Ayyash (S22107722)", "Hamzah Majid (S23108336)", "Dr. Passent (Supervisor)"],
                        col_widths_frac=[0.43, 0.19, 0.19, 0.19],
                        rows=[
                            ["Phase 1: Business Model, Feasibility & Gantt", "R / A", "R", "C / I"],
                            ["Phase 2: CSE327 SRS, Personas & Use Cases", "R / A", "R", "C"],
                            ["STAC L2A & GEE AlphaEarth Data Pipeline", "R / A", "C", "I"],
                            ["Siamese U-Net, Physical Guards & 7-Model Eval", "R / A", "R", "C"],
                            ["Next.js 16 / MapLibre GL 7-Workspace UI/UX", "R / A", "R", "I"],
                            ["Saudi Ground-Truth Labeling & Poster / Defense", "R", "R / A", "C / A"],
                            ["Final Written Report & Rubric Verification", "R / A", "R", "A (Evaluator)"],
                        ],
                    )
                ],
            ),
            SectionData(
                title="Risk Register and Mitigation Matrix",
                label="sec:pm_risks",
                paragraphs=[
                    (
                        "Proactive technical and operational risk management prevented schedule slips "
                        "and eliminated silent data-quality failures throughout development (Table 7.2)."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Project Risk Register, Severity Assessment, and Implemented Mitigations.",
                        label="tab:risks",
                        headers=["Risk ID & Description", "Likelihood / Impact", "Implemented Engineering Mitigation"],
                        col_widths_frac=[0.30, 0.18, 0.52],
                        rows=[
                            ["R-01: GEE OAuth2 quota or API downtime during defense", "Medium / High", "Verified local GEE disk cache + hard allow_synthetic=False guard + Tier-2 5-day STAC autonomy requiring zero GEE calls."],
                            ["R-02: Cloud cover or dust storms over target dates", "High / Medium", "Automated Sentinel-2 SCL cloud masking + +/-30-day STAC temporal window expansion fallback."],
                            ["R-03: UTM vs. WGS84 area distortion (>100% AOI)", "Medium / High", "Exact shapely.box(*aoi_bbox) geometric clipping + pyproj.Geod WGS84 ellipsoidal area integration."],
                            ["R-04: Laptop CPU memory overflow or slow inference", "Medium / High", "Windowed COG HTTP Range streaming + PyTorch CPU float32 optimization keeping latency at 1.485 s and RAM at 301 MB."],
                        ],
                    )
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 8: ETHICAL, PROFESSIONAL & SOCIAL ISSUES (5%)
    # -------------------------------------------------------------------------
    ChapterData(
        number=8,
        slug="ch08_ethical_professional_social",
        title="Ethical, Professional, and Social Issues",
        rubric_tag="Technical Criterion 10 (5%)",
        sections=[
            SectionData(
                title="Privacy by Physics, Data Sovereignty, and KSA PDPL Compliance",
                label="sec:ethics_privacy",
                paragraphs=[
                    (
                        "Satellite monitoring raises legitimate societal questions regarding citizen "
                        "privacy and national data sovereignty. TerraShift AI is privacy-preserving "
                        "by physical design: Copernicus Sentinel-2 operates at 10-meter Ground "
                        "Sampling Distance (100 m^2 per pixel), making it physically impossible to "
                        "identify individual persons, facial features, or vehicle license plates. "
                        "No personally identifiable information (PII) is ingested, stored, or "
                        "transmitted. For institutional deployments, the architecture supports "
                        "full compliance with the Saudi Personal Data Protection Law (PDPL) "
                        "[sdaia2023pdpl] and Communications, Space & Technology Commission (CST) "
                        "data-residency rules via air-gapped sovereign hosting in KSA cloud zones "
                        "(AWS Bahrain, GCP Dammam, or CNTXT)."
                    ),
                ],
            ),
            SectionData(
                title="Scientific Integrity and Anti-Fabrication Standards",
                label="sec:ethics_integrity",
                paragraphs=[
                    (
                        "In accordance with the ACM/IEEE-CS Software Engineering Code of Ethics "
                        "[acm2018ethics], TerraShift AI enforces strict scientific honesty across "
                        "every benchmark and interface:"
                    ),
                ],
                bullets=[
                    "Zero Synthetic Fabrication (allow_synthetic=False): The EarthEngineManager raises a hard RuntimeError rather than substituting synthetic fallback tensors whenever genuine GEE credentials or verified caches are absent.",
                    "Zero Label Leakage: Supervised calibration on the 19 coarse reference bounding boxes was explicitly prohibited, and Al-Kharj (28.18 km^2) was preserved as a frozen-hyperparameter held-out generalization corridor.",
                    "Transparent Reporting: Both Pooled (Micro) and Macro F1 metrics are published side-by-side, and ground-truth provenance (team-curated coarse parcel bounding boxes vs. official municipal cadastres) is disclosed transparently.",
                ],
            ),
            SectionData(
                title="Algorithmic Accountability, XAI, and Societal Impact",
                label="sec:ethics_social",
                paragraphs=[
                    (
                        "Automated land-enforcement tools must never operate as unquestioned "
                        "decision makers because false positives can trigger unjustified legal "
                        "citations or financial penalties. TerraShift AI embeds human-in-the-loop "
                        "accountability through Grad-CAM++ visual heatmaps [chattopadhay2018gradcampp], "
                        "10-band spectral attribution charts, and raw T1/T2 visual plates inside every "
                        "exported PDF dossier, ensuring licensed municipal surveyors verify every "
                        "alert before enforcement action."
                    ),
                    (
                        "Socially and environmentally, democratizing zero-GPU satellite intelligence "
                        "equips regional municipalities, water regulators (MEWA), and Saudi Green "
                        "Initiative planners with equitable access to planetary monitoring---helping "
                        "curb unsustainable groundwater extraction in Al-Jouf, accelerate urban "
                        "cooling (-3.8 deg C canopy mitigation), and verify sustainable Vision 2030 "
                        "urban development."
                    ),
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 9: WEAKNESSES AND STRENGTHS (5%)
    # -------------------------------------------------------------------------
    ChapterData(
        number=9,
        slug="ch09_strengths_weaknesses",
        title="Discussion of Project's Strengths and Weaknesses",
        rubric_tag="Technical Criterion 11 (5%)",
        sections=[
            SectionData(
                title="Verified Technical and Operational Strengths",
                label="sec:sw_strengths",
                paragraphs=[
                    (
                        "TerraShift AI demonstrates five empirically validated strengths that "
                        "differentiate it from both academic prototypes and global foundation-model "
                        "APIs:"
                    ),
                ],
                bullets=[
                    "Breakthrough Desert False-Alarm Suppression: Cuts false positives by 91.2% (114 -> 10 FPs) with 0 alerts across all four undisturbed desert and coastal sabkha Negative Control Zones, outperforming standalone Google AlphaEarth V1 (+52.2 percentage points Pooled F1) and Google Dynamic World V1 (+59.5 percentage points).",
                    "100% Event Recall Including Held-Out Generalization: Detects 19/19 ground-truth events across four distinct Saudi biomes, including 84.2% Hybrid F1 and 100% Recall on the zero-tuning held-out Al-Kharj Industrial corridor.",
                    "Dual-Tier Operational Flexibility: Pairs Tier-1 Annual Strategic Auditing (v6.0 Hybrid) with Tier-2 5-Day Tactical Monitoring (v5.1 L2A) so municipalities never wait 12 months for actionable alerts.",
                    "Commodity CPU Accessibility ($0 GPU Cost): Executes end-to-end inference and geodesic vectorization in 1.485 s within 301 MB RAM on standard laptops, removing cloud GPU financial barriers.",
                    "Production Engineering Discipline: Full 7-workspace Next.js 16 + FastAPI stack passing all CI gates (0 lint warnings, 32 Pytest + 8 Vitest tests, strict TypeScript/Pydantic typing, WCAG 2.1 AA).",
                ],
            ),
            SectionData(
                title="Candid Weaknesses, Limitations, and Mitigation Plan",
                label="sec:sw_weaknesses",
                paragraphs=[
                    (
                        "Objective engineering appraisal requires candidly documenting current "
                        "system limitations and pairing each weakness with a concrete Phase II "
                        "mitigation plan (Table 9.1)."
                    ),
                ],
                tables=[
                    TableBlock(
                        caption="Critical Appraisal of Project Weaknesses, Root Causes, and Engineering Mitigations.",
                        label="tab:weaknesses",
                        headers=["Weakness / Limitation", "Technical Root Cause & Operational Impact", "Planned Phase II Mitigation"],
                        col_widths_frac=[0.24, 0.38, 0.38],
                        rows=[
                            ["10 m Optical GSD Resolution Ceiling", "Free Sentinel-2 imagery (10 m/px) cannot resolve sub-10 m micro-structures (e.g., single-room annexes or narrow boundary fences).", "Integrate optional on-demand PlanetScope (3 m) and Maxar (30 cm) commercial tasking pass-through for high-priority municipal parcels."],
                            ["Optical Occlusion (Clouds & Dust)", "Severe haboob dust storms and winter cloud decks temporarily obscure passive optical bands.", "Fuse Copernicus Sentinel-1 C-band Synthetic Aperture Radar (SAR) backscatter for all-weather, day/night structural change detection."],
                            ["Annual AlphaEarth V1 Publication Lag", "Google AlphaEarth V1 embeddings update once per calendar year, restricting Tier-1 Hybrid to annual strategic audits.", "Operationalize Tier-2 v5.1 (5-day L2A) for tactical alerts and adopt sub-annual foundation embeddings as GEE releases quarterly updates."],
                            ["Team-Curated Coarse Reference Boxes", "The 19 ground-truth parcels across 91.19 km^2 were delineated internally as coarse bounding boxes rather than official municipal cadastres.", "Partner with Riyadh/Jeddah Amanat and KACST to benchmark against independently surveyed cadastral polygons across >500 km^2."],
                            ["10 Residual Peri-Urban False Positives", "Highly heterogeneous construction staging yards and seasonal fallow transitions still produce 10 residual false alerts (65.5% Pooled P).", "Incorporate temporal persistence filtering across 3 consecutive 5-day Sentinel-2 passes to reject transient staging disturbances."],
                        ],
                    )
                ],
            ),
        ],
    ),

    # -------------------------------------------------------------------------
    # CHAPTER 10: CONCLUSIONS (5%)
    # -------------------------------------------------------------------------
    ChapterData(
        number=10,
        slug="ch10_conclusions",
        title="Conclusions and Future Work",
        rubric_tag="Technical Criterion 8 (5%)",
        sections=[
            SectionData(
                title="Synthesis of Contributions and CLO Achievement",
                label="sec:conc_synthesis",
                paragraphs=[
                    (
                        "This Senior Project I Written Report presented the complete analysis, "
                        "requirements engineering, mathematical modeling, UI/UX design, project "
                        "governance, and empirical validation of TerraShift AI---a multi-modal "
                        "desert change intelligence platform tailored to the Kingdom of Saudi Arabia. "
                        "By proving that neither raw Siamese U-Nets nor planetary foundation models "
                        "alone can withstand hyper-arid Saudi radiometric noise, and by engineering "
                        "a physics-guided hybrid fusion architecture, the project achieved 79.2% "
                        "Pooled Event F1 (82.5% Macro F1), 100.0% Recall (19/19 events), 0 desert "
                        "control-zone false alarms, and a 91.2% reduction in false positives on "
                        "authentic Copernicus Sentinel-2 L2A and Google Earth Engine data."
                    ),
                    (
                        "All Course Learning Outcomes (CLO1, CLO1.1, CLO1.2, CLO2, CLO2.1, CLO2.2--2.3) "
                        "and all Blackboard Project Phases (Phase 1 Business Model, Feasibility Study, "
                        "and Gantt Chart; Phase 2 CSE327 SRS and Architecture; Phase 3 Implementation "
                        "and 7-Model Evaluation) have been satisfied with reproducible artifacts, "
                        "zero lint warnings, and 100% passing automated test suites."
                    ),
                ],
            ),
            SectionData(
                title="Phase II Roadmap and Future Work",
                label="sec:conc_future",
                paragraphs=[
                    (
                        "Building on the verified v6.1 foundation, Senior Project II and commercial "
                        "pilot scaling will execute four targeted milestones:"
                    ),
                ],
                bullets=[
                    "All-Weather Sentinel-1 SAR Fusion: Combine VV/VH radar coherence with Sentinel-2 optical guards to guarantee uninterrupted monitoring through Arabian dust storms and coastal clouds.",
                    "Official Municipal Cadastre Integration: Connect TerraShift AI's OGC STAC 1.0.0 and GeoJSON API directly with Saudi municipal GIS portals (Balady / RCRC / Amanat) and independently audited cadastral ground truth.",
                    "Full Arabic RTL Enterprise Localization: Deploy bilingual Arabic/English interfaces and sovereign KSA cloud hosting (GCP Dammam / CNTXT) for Vision 2030 ministries.",
                    "Automated Multi-Pass Temporal Persistence: Require change persistence across consecutive 5-day orbital passes to drive residual peri-urban false alarms toward zero.",
                ],
            ),
        ],
    ),
]


# =============================================================================
# VERIFIED IEEE REFERENCES (MATCHING references.bib EXACTLY)
# =============================================================================
IEEE_REFERENCES: List[Tuple[str, str]] = [
    ("brown2025alphaearth", "C. F. Brown, R. Patel, A. Deese, S. Ermon, and DeepMind Earth Observation Team, \"AlphaEarth Foundations: Global Satellite Embeddings for Earth Observation at 10-Meter Resolution,\" arXiv preprint arXiv:2507.22291, 2025."),
    ("brown2022dynamicworld", "C. F. Brown et al., \"Dynamic World, Near real-time global 10 m land use land cover mapping,\" Scientific Data, vol. 9, no. 1, p. 251, 2022. doi: 10.1038/s41597-022-01307-4."),
    ("daudt2018fully", "R. C. Daudt, B. Le Saux, and A. Boulch, \"Fully convolutional siamese networks for change detection,\" in Proc. 25th IEEE Int. Conf. Image Process. (ICIP), 2018, pp. 4063--4067. doi: 10.1109/ICIP.2018.8451652."),
    ("daudt2018urban", "R. C. Daudt, B. Le Saux, A. Boulch, and Y. Gousseau, \"Urban change detection for multispectral earth observation using convolutional neural networks,\" in Proc. IEEE IGARSS, 2018, pp. 2115--2118."),
    ("chen2020spatial", "H. Chen and Z. Shi, \"A spatial-temporal attention-based method and a new dataset for remote sensing image change detection,\" Remote Sensing, vol. 12, no. 10, p. 1662, 2020."),
    ("bandara2022transformer", "W. G. C. Bandara and V. M. Patel, \"A transformer-based siamese network for change detection,\" IEEE Geosci. Remote Sens. Lett., vol. 19, pp. 1--5, 2022."),
    ("manikandan2026alphaearth", "S. Manikandan, K. Al-Rasheed, M. Al-Otaibi, and A. Hakeem, \"Satellite Foundation Models for Land-Cover Classification in Arid Environments: An Evaluation of AlphaEarth in Saudi Arabia,\" Remote Sensing, vol. 18, no. 18, p. 3163, 2026."),
    ("zha2003use", "Y. Zha, J. Gao, and S. Ni, \"Use of normalized difference built-up index in automatically mapping urban areas from TM imagery,\" Int. J. Remote Sens., vol. 24, no. 3, pp. 583--594, 2003."),
    ("rouse1974monitoring", "J. W. Rouse, R. H. Haas, J. A. Schell, and D. W. Deering, \"Monitoring vegetation systems in the Great Plains with ERTS,\" NASA Goddard Space Flight Center, Tech. Rep. NASA SP-351, 1974, pp. 309--317."),
    ("verbesselt2010bfast", "J. Verbesselt, R. Hyndman, G. Newnham, and D. Culvenor, \"Detecting trend and seasonal changes in satellite image time series,\" Remote Sens. Environ., vol. 114, no. 1, pp. 106--115, 2010."),
    ("drusch2012sentinel2", "M. Drusch et al., \"Sentinel-2: ESA's optical high-resolution mission for GMES operational services,\" Remote Sens. Environ., vol. 120, pp. 25--36, 2012."),
    ("gorelick2017gee", "N. Gorelick et al., \"Google Earth Engine: Planetary-scale geospatial analysis for everyone,\" Remote Sens. Environ., vol. 202, pp. 18--27, 2017."),
    ("ipcc2019refinement", "IPCC, 2019 Refinement to the 2006 IPCC Guidelines for National Greenhouse Gas Inventories, Vol. 4: Agriculture, Forestry and Other Land Use (AFOLU). Geneva, Switzerland: IPCC, 2019."),
    ("chattopadhay2018gradcampp", "A. Chattopadhay, A. Sarkar, P. Howlader, and V. N. Balasubramanian, \"Grad-CAM++: Generalized gradient-based visual explanations for deep convolutional networks,\" in Proc. IEEE WACV, 2018, pp. 839--847."),
    ("osterwalder2010business", "A. Osterwalder and Y. Pigneur, Business Model Generation: A Handbook for Visionaries, Game Changers, and Challengers. Hoboken, NJ, USA: John Wiley & Sons, 2010."),
    ("ieee29148", "ISO/IEC/IEEE 29148:2018, Systems and Software Engineering --- Life Cycle Processes --- Requirements Engineering, IEEE Computer Society, 2018."),
    ("sommerville2016software", "I. Sommerville, Software Engineering, 10th ed. Harlow, UK: Pearson Education, 2016."),
    ("wcag21", "W3C, Web Content Accessibility Guidelines (WCAG) 2.1, World Wide Web Consortium Recommendation, 2018. [Online]. Available: https://www.w3.org/TR/WCAG21/"),
    ("stac2023spec", "STAC Community, SpatioTemporal Asset Catalog (STAC) Specification Version 1.0.0, Open Geospatial Consortium (OGC), 2023. [Online]. Available: https://stacspec.org/"),
    ("vision2030ksa", "Kingdom of Saudi Arabia, Saudi Vision 2030 and the Saudi Green Initiative Strategic Framework, Council of Economic and Development Affairs, Riyadh, KSA, 2021."),
    ("sdaia2023pdpl", "Saudi Data and Artificial Intelligence Authority (SDAIA), Personal Data Protection Law (PDPL) Implementing Regulations and AI Ethics Principles, Riyadh, KSA, 2023."),
    ("acm2018ethics", "ACM / IEEE-CS, ACM Code of Ethics and Professional Conduct and IEEE-CS Software Engineering Code of Ethics, Association for Computing Machinery, 2018."),
]

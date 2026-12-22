
import streamlit as st
import hashlib
import os
import tempfile
import html
from datetime import datetime
from router import identify_media
from detector import analyze_media
# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="TruthLens AI | Aurora Intelligence",
    page_icon="✧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. AURORA GLASS DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --violet: #b69aff;
    --purple: #9170e8;
    --mint: #76e6d1;
    --lavender: #e0d5ff;
    --muted: #a9a5bd;
}

.stApp {
    background:
        radial-gradient(ellipse at 8% 5%,
            rgba(133, 88, 210, 0.20), transparent 34%),
        radial-gradient(ellipse at 92% 12%,
            rgba(64, 202, 178, 0.13), transparent 32%),
        radial-gradient(ellipse at 50% 95%,
            rgba(102, 79, 170, 0.12), transparent 40%),
        #0d0b16;

    color: #f5f0ff;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HEADER */

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #151123,
        #100e1d 60%,
        #111b22
    );
    border-right: 1px solid rgba(182,154,255,0.17);
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #d7c5ff !important;
}

/* HEADINGS */

h1, h2, h3 {
    color: #f4edff !important;
    font-family: 'Manrope', sans-serif;
}

p, label {
    color: #c3bed1;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    padding: 38px;
    border-radius: 25px;

    background:
        radial-gradient(circle at 85% 10%,
            rgba(91, 223, 197, 0.16), transparent 30%),
        linear-gradient(125deg,
            #28203e, #211a36 48%, #15302f);

    border: 1px solid rgba(190, 164, 255, 0.28);

    box-shadow:
        0 18px 60px rgba(0,0,0,0.28),
        inset 0 1px 0 rgba(255,255,255,0.07);

    margin-bottom: 25px;
}

.hero:after {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    right: -65px;
    top: -120px;
    border-radius: 50%;
    border: 1px solid rgba(118,230,209,0.28);
    box-shadow:
        0 0 0 25px rgba(118,230,209,0.035),
        0 0 0 55px rgba(182,154,255,0.035),
        0 0 0 85px rgba(182,154,255,0.025);
    pointer-events: none;
}

.hero-label {
    color: #91e7d4;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 4px;
}

.hero-title {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(34px, 5vw, 54px);
    font-weight: 800;
    letter-spacing: -2px;
    margin: 16px 0 8px;

    background: linear-gradient(
        90deg,
        #ffffff,
        #d2baff,
        #83e7d5
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: #d1c4ed;
    font-size: 17px;
    font-weight: 600;
}

.hero-description {
    color: #b9b1ca;
    max-width: 670px;
    line-height: 1.8;
    font-size: 14px;
    margin-top: 15px;
}

/* SECTION LABEL */

.eyebrow {
    font-size: 10px;
    letter-spacing: 3px;
    font-weight: 800;
    color: #bba1ff;
    margin-bottom: 8px;
}

/* GLASS PANELS */

.glass {
    background: linear-gradient(
        145deg,
        rgba(44, 35, 64, 0.84),
        rgba(22, 27, 39, 0.90)
    );

    border: 1px solid rgba(190, 164, 255, 0.18);
    border-radius: 19px;
    padding: 23px;

    box-shadow:
        0 12px 30px rgba(0,0,0,0.18),
        inset 0 1px 0 rgba(255,255,255,0.045);

    margin-bottom: 15px;
    transition: all .25s ease;
}

.glass:hover {
    border-color: rgba(118,230,209,0.45);
    box-shadow: 0 12px 35px rgba(118,230,209,0.07);
    transform: translateY(-2px);
}

.glass h3 {
    color: #d3c1ff !important;
}

/* STATUS PILL */

.status-pill {
    display: inline-block;
    padding: 8px 14px;
    border-radius: 30px;
    background: rgba(118,230,209,0.10);
    border: 1px solid rgba(118,230,209,0.30);
    color: #88ead7;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

/* METRICS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(47, 37, 67, 0.9),
        rgba(24, 29, 43, 0.95)
    );

    border: 1px solid rgba(182,154,255,0.22);
    border-radius: 17px;
    padding: 19px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.18);
}

div[data-testid="stMetricLabel"] {
    color: #bcb1d4 !important;
    font-size: 12px;
}

div[data-testid="stMetricValue"] {
    color: #bba5ff !important;
    font-weight: 800;
    font-family: 'Manrope', sans-serif;
}

/* UPLOADER */

div[data-testid="stFileUploader"] {
    background: rgba(31, 32, 49, 0.80);
    border: 1px dashed rgba(182,154,255,0.65);
    border-radius: 19px;
    padding: 20px;
    transition: .25s ease;
}

div[data-testid="stFileUploader"]:hover {
    border-color: #76e6d1;
    box-shadow: 0 0 24px rgba(118,230,209,0.10);
}

/* BUTTONS */

div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(
        100deg,
        #8865d5,
        #5c9f9a
    );

    color: white;
    border: 1px solid rgba(219,206,255,0.45);
    border-radius: 12px;
    min-height: 49px;
    font-weight: 800;
    letter-spacing: .6px;

    box-shadow: 0 7px 22px rgba(118,100,190,0.18);
    transition: .25s ease;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: linear-gradient(
        100deg,
        #a78bfa,
        #64cbb7
    );

    color: #ffffff;
    border-color: #d7fff6;
    box-shadow: 0 0 24px rgba(118,230,209,0.24);
}

/* TEXT AREA */

textarea {
    background: #151322 !important;
    color: #e3dcf5 !important;
    border: 1px solid rgba(182,154,255,0.3) !important;
    border-radius: 13px !important;
}

/* CODE */

div[data-testid="stCode"] {
    border: 1px solid rgba(118,230,209,0.3);
    border-radius: 12px;
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 13px;
}

/* DIVIDER */

hr {
    border-color: rgba(190,164,255,0.15);
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 28px;
    color: #89849e;
    font-size: 11px;
    letter-spacing: 2px;
    line-height: 2;
}

/* SMALL LABEL */

.mini-label {
    color: #8edecf;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 800;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:15px 0 20px;">
        <div style="font-size:32px;">✧</div>
        <h2 style="color:#cbb5ff !important;
        margin:5px 0;">TRUTHLENS</h2>
        <div style="font-size:10px;letter-spacing:2px;
        color:#91e7d4;">AURORA INTELLIGENCE</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### ◈ WORKSPACE")

    st.markdown("✧  Dashboard")
    st.markdown("◈  Media Intelligence")
    st.markdown("⌬  Verification Engine")
    st.markdown("▤  Evidence Vault")

    st.markdown("---")

    st.markdown("### ◈ SYSTEM STATUS")

    st.markdown(
        '<span class="status-pill">● FRONTEND ONLINE</span>',
        unsafe_allow_html=True
    )

    st.success("Media Router Connected")
    st.warning("AI Agents Pending")

    st.markdown("---")

    st.markdown("### ◈ INPUT FORMATS")

    st.write("◉  Image")
    st.write("◉  Video")
    st.write("◉  Audio")

    st.markdown("---")

    st.caption("TRUTHLENS AI • 2026")


# =========================================================
# 4. HERO SECTION
# =========================================================


st.markdown("""
<div class="hero">
    <div class="hero-label">
        ✧ THE DIGITAL INTELLIGENCE LAB
    </div>
    <div class="hero-title">TruthLens AI</div>
    <div class="hero-subtitle">See Beyond the Surface.</div>
    <div class="hero-description">
        An intelligent digital media verification platform
        designed to examine images, videos and audio through
        an integrated AI-powered detection workflow.
    </div>
    <br>
    <span class="status-pill">
        ● INTELLIGENCE CENTER READY
    </span>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 5. OVERVIEW
# =========================================================

st.markdown(
    '<div class="eyebrow">01 — OVERVIEW</div>',
    unsafe_allow_html=True
)

st.markdown("## Your Intelligence Workspace")

st.caption(
    "A unified environment for digital media inspection and verification."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("MEDIA CATEGORIES", "03", "Image / Video / Audio")

with col2:
    st.metric("MEDIA ROUTER", "ONLINE", "Connected")

with col3:
    st.metric("AI DETECTION", "PENDING", "Agent integration")


st.markdown("---")


# =========================================================
# 6. MEDIA UPLOAD
# =========================================================

st.markdown(
    '<div class="eyebrow">02 — MEDIA INTAKE</div>',
    unsafe_allow_html=True
)

st.markdown("## ✧ Enter the Media Lab")

st.markdown("""
<div class="glass">
    <div class="mini-label">SECURE DIGITAL ASSET INTAKE</div>
    <h3>Bring Your Media Into Focus</h3>
    <p>
        Upload your digital asset to begin the verification process.
        Images, videos and audio files are supported.
    </p>
    <p style="color:#91e7d4;font-size:11px;letter-spacing:1px;">
        JPG • PNG • WEBP • MP4 • AVI • MOV • MKV • MP3 • WAV • AAC • M4A
    </p>
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Choose or drop your digital media",
    type=[
        "jpg", "jpeg", "png", "webp",
        "mp4", "avi", "mov", "mkv",
        "mp3", "wav", "aac", "m4a"
    ],
    help="Supported image, video and audio formats."
)


if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()

    file_hash = hashlib.sha256(file_bytes).hexdigest()

    extension = os.path.splitext(uploaded_file.name)[1]

    temp_path = None

    # -----------------------------------------------------
    # ROUTER
    # -----------------------------------------------------

    try:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:

            temp_file.write(file_bytes)
            temp_path = temp_file.name

        detected_media_type = identify_media(temp_path)

    except Exception as error:

        st.error(f"Media router error: {error}")
        detected_media_type = "unsupported"

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

    # -----------------------------------------------------
    # FILE DETAILS
    # -----------------------------------------------------

    st.markdown("---")

    st.markdown(
        '<div class="eyebrow">03 — ASSET INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.markdown("## Digital Asset Details")

    a, b, c = st.columns(3)

    with a:
        st.metric(
            "FILE SIZE",
            f"{uploaded_file.size / 1024:.2f} KB"
        )

    with b:
        st.metric(
            "MEDIA TYPE",
            detected_media_type.upper()
        )

    with c:
        st.metric(
            "UPLOAD STATUS",
            "SUCCESS"
        )

    safe_filename = html.escape(uploaded_file.name)

    st.markdown(f"""
    <div class="glass">
        <div class="mini-label">IDENTIFIED DIGITAL ASSET</div>
        <h3>✧ {safe_filename}</h3>
        <p>Category: {detected_media_type.upper()}</p>
        <p>File fingerprint: Ready for verification</p>
    </div>
    """, unsafe_allow_html=True)

    # -----------------------------------------------------
    # PREVIEW
    # -----------------------------------------------------

    st.markdown("---")

    st.markdown(
        '<div class="eyebrow">04 — VISUAL INSPECTION</div>',
        unsafe_allow_html=True
    )

    st.markdown("## Media Preview")

    if detected_media_type == "image":

        st.image(
            file_bytes,
            caption=uploaded_file.name,
            use_container_width=True
        )

    elif detected_media_type == "video":

        st.video(file_bytes)

    elif detected_media_type == "audio":

        st.audio(file_bytes)

    else:

        st.error("Unsupported media format.")

    # -----------------------------------------------------
    # ANALYSIS
    # -----------------------------------------------------

    st.markdown("---")

    st.markdown(
        '<div class="eyebrow">05 — ANALYSIS STUDIO</div>',
        unsafe_allow_html=True
    )

    st.markdown("## ✧ Verification Workspace")

    st.markdown("""
    <div class="glass">
        <div class="mini-label">READY FOR ANALYSIS</div>
        <h3>Explore the Digital Evidence</h3>
        <p>
            Initiate the current verification workflow to identify
            the media category and calculate its SHA-256 fingerprint.
        </p>
    </div>
    """, unsafe_allow_html=True)

    current_key = uploaded_file.name + file_hash

    if st.button(
        "✧ INITIATE VERIFICATION",
        use_container_width=True
    ):

        st.session_state["analysis_key"] = current_key

    # -----------------------------------------------------
    # RESULTS
    # -----------------------------------------------------

    if st.session_state.get("analysis_key") == current_key:

        st.success("Current file verification steps completed.")

        r1, r2 = st.columns(2)

        with r1:

            st.markdown(f"""
            <div class="glass">
                <div class="mini-label">MEDIA CLASSIFICATION</div>
                <h2 style="color:#c3a9ff;">◈ {detected_media_type.upper()}</h2>
                <p>Router identification completed</p>
            </div>
            """, unsafe_allow_html=True)

        with r2:

            st.markdown("""
            <div class="glass">
                <div class="mini-label">DIGITAL FINGERPRINT</div>
                <h2 style="color:#83e5d2;">✓ GENERATED</h2>
                <p>SHA-256 calculation completed</p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### ◈ SHA-256 File Fingerprint")

        st.code(file_hash, language="text")

        st.info(
            "Media classification and hash generation are completed. "
            "Actual AI deepfake detection is pending integration of "
            "the image, video and audio agents. No authenticity "
            "percentage or final verdict is currently available."
        )

        # -------------------------------------------------
        # EVIDENCE REPORT
        # -------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="eyebrow">06 — EVIDENCE VAULT</div>',
            unsafe_allow_html=True
        )

        st.markdown("## Digital Evidence Report")

        report = f"""
TRUTHLENS AI
DIGITAL MEDIA VERIFICATION REPORT
================================================

REPORT DATE:
{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}

DIGITAL ASSET DETAILS
------------------------------------------------
File Name: {uploaded_file.name}
File Size: {uploaded_file.size} bytes
Media Category: {detected_media_type.upper()}

DIGITAL FINGERPRINT
------------------------------------------------
SHA-256:
{file_hash}

VERIFICATION SUMMARY
------------------------------------------------
Media Classification: Completed
SHA-256 Hash Generation: Completed
AI Deepfake Detection: Pending Integration
Authenticity Score: Not Available
Final Verdict: Not Determined

================================================
Generated by TruthLens AI
Agentic AI Digital Media Verification Platform
"""

        st.text_area(
            "EVIDENCE REPORT PREVIEW",
            report,
            height=300
        )

        st.download_button(
            "✧ DOWNLOAD EVIDENCE REPORT",
            data=report,
            file_name="TruthLens_Evidence_Report.txt",
            mime="text/plain",
            use_container_width=True
        )


else:

    # -----------------------------------------------------
    # EMPTY STATE
    # -----------------------------------------------------

    st.markdown("""
    <div class="glass">
        <div class="mini-label">MEDIA LAB / WAITING FOR INPUT</div>
        <h2 style="color:#c8b2ff;">✧ Your Workspace Is Ready</h2>
        <p>
            No digital asset has been added yet.
            Upload an image, video or audio file to begin
            your verification workflow.
        </p>
        <span class="status-pill">
            ● SYSTEM READY
        </span>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 7. FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div class="footer">
    ✧ TRUTHLENS AI
    <br>
    SEE BEYOND THE SURFACE
    <br>
    DIGITAL INTELLIGENCE • MEDIA AUTHENTICITY • FORENSICS
    <br><br>
    BUILDING A MORE TRUSTWORTHY DIGITAL WORLD
</div>
""", unsafe_allow_html=True)

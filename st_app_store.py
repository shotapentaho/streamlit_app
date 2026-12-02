"""CXLoop application store."""

import streamlit as st

from st_ui_theme import apply_theme


st.set_page_config(
    page_title="HotStore | CX Data & Analytics",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_theme()

st.markdown(
    """
    <style>
    .block-container {
        max-width: 1440px;
        padding: 2rem 3rem 1rem;
    }
    .hero {
        background: linear-gradient(135deg, #102a43 0%, #1f5fcc 100%);
        border-radius: 22px;
        color: white;
        padding: 2.5rem 3rem;
        margin: 0.5rem 0 2rem;
        box-shadow: 0 14px 35px rgba(31, 95, 204, 0.18);
    }
    .hero h1 {
        color: white !important;
        font-size: clamp(2rem, 5vw, 3.4rem);
        margin: 0;
        letter-spacing: -0.04em;
    }
    .hero p {
        color: #d9e8ff !important;
        font-size: 1.08rem;
        margin: 0.7rem 0 0;
        max-width: 760px;
    }
    .section-heading {
        margin: 1.8rem 0 0.2rem;
    }
    .section-heading h2 {
        margin-bottom: 0.15rem;
        letter-spacing: -0.025em;
    }
    .section-heading p {
        color: #667085 !important;
        margin-top: 0;
    }
    .app-card {
        min-height: 132px;
        border: 1px solid rgba(127, 145, 166, 0.28);
        border-radius: 16px;
        padding: 1.1rem 1.2rem 0.8rem;
        margin: 0.4rem 0 0.8rem;
        background: rgba(255, 255, 255, 0.72);
        box-shadow: 0 5px 16px rgba(16, 42, 67, 0.06);
    }
    .app-card h3 {
        font-size: 1rem;
        line-height: 1.35;
        margin: 0 0 0.45rem;
    }
    .app-card small {
        color: #667085 !important;
        display: block;
        margin-bottom: 0.75rem;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }
    .stLinkButton a {
        border-radius: 9px !important;
        font-weight: 600 !important;
    }
    .store-footer {
        border-top: 1px solid rgba(127, 145, 166, 0.25);
        color: #667085;
        margin-top: 3rem;
        padding: 1.5rem 0 0.5rem;
        text-align: center;
    }
    @media (max-width: 700px) {
        .block-container { padding: 1rem 1rem 0.5rem; }
        .hero { padding: 1.8rem 1.4rem; border-radius: 16px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st_generic_urls = {
    "☀️☁️❄️🧭 Weather, map, AQI": "https://weather.cxloop.co/",
    "🌍🕰️ Analog clocks global": "https://samaya.streamlit.app/",
    "📫 Autofill US Address": "https://us-address-autofill.streamlit.app/",
    "🔁 Converter MKS↔FPS, Force-Energy-Pressure-Temp": "https://convert-units-now.streamlit.app/",
    "QR Code Generator with Logo": "https://qr.cxloop.co",
    "🎾 Game Reminder (SMS - Only US/CA)": "https://game-practice-reminder.streamlit.app/",
    "📈 Explore CSV": "https://visual-csv.streamlit.app/",
    "📈 Simple and Compound Interest": "https://viz-simple-compound-interest.streamlit.app/",
    "🌨️ Air Quality Only": "https://breathe-quality.streamlit.app/",
    "📈 Linear Equation": "https://viz-linear-eqn.streamlit.app/",
    "📈 Quadratic Equation": "https://graphquadratic.streamlit.app/",
    "📐 Area of Sector (Circle)": "https://circle-sector.streamlit.app/",
    "Triangle by Coordinates": "https://viz-triangle.streamlit.app/",
    "Multi Log Curves": "https://viz-logarithm.streamlit.app/",
    "📐 Trigonometry Visualizer": "https://trigonometry.streamlit.app/",
    "HL7 Health Level Seven to CSV Parser": "https://parse-hl7-emr.streamlit.app/",
}

st_ml_dl_urls = {
    "📷 YOLOPlateVision: Plates, OCR, Vehicle Make & Model": "https://d-yoloplatevision.cxloop.co/app",
    "📷 CoreVision: Person, Object, Hand & Sign Detection": "https://d-corevision.cxloop.co/app/",
    "📊 CX DQA - Data Quality Agent": "https://dqa.cxloop.co",
    "📷 PolyRead: OCR & Instant Translation": "https://polyread.cxloop.co",
    "📻 Akashvani: Trusted News with Text to Speech": "https://akashvani.cxloop.co",
    "📄 Invoice Processing using EasyOCR": "https://invoices.cxloop.co",
    "📄 PDF Semantic Search with Q&A (LangChain + FAISS)": "https://ask-pdf-chain.cxloop.co/",
    "🚗 Auto Manual PDF Search with LLMs": "https://auto-manual-search.cxloop.co/",
    "📄 NLP on DuckDB: Analyze CSV/JSON": "https://nlp-query-duckdb.streamlit.app/",
    "📄 Search PDF with OpenAI, Gemini & HF": "https://ask-pdf.cxloop.co/",
    "LLM Agent: LangGraph & LangSmith": "https://agent-ai-lg-trace.streamlit.app/",
    "OpenAI Whisper Audio Converter": "https://whisper-wav-txt.streamlit.app/",
    "Automatic Speech Recognition (ASR)": "http://asr.cxloop.co",
    "Hand & Finger Gestures": "https://gestures.cxloop.co/",
    "📄 NLP NER with OpenAI": "https://ner-llm.cxloop.co/",
    "📄 NLP NER with spaCy": "https://ner-spacy.streamlit.app/",
    "📄 NLP Translator - Human Languages": "https://translator.cxloop.co/",
    "NLP Sentiment Analysis - Hugging Face": "https://get-sentiment.streamlit.app/",
    "NLP Sentiment Analysis - Models": "https://analyze-sentiment.streamlit.app/",
    "NLP Summarize Text": "https://summarize-info.streamlit.app/",
    "PyMuPDF PDF Text Extractor": "https://pdf-to-txt.streamlit.app/",
    "DL Bone Fracture Detection": "https://detect-bone-fracture.streamlit.app/",
    "DL Mood Detection from Selfie": "https://detect-mood-selfie.streamlit.app/",
    "ML Classifier - Decision Tree": "https://hot-decision-tree.streamlit.app/",
    "ML Clustering - K-Means": "https://hot-kmeans-clustering.streamlit.app/",
    "ML Linear Regression": "https://hot-linear-regression.streamlit.app/",
    "ML Classifier - Logistic Regression": "https://hot-logistic-regression.streamlit.app/",
    "ML Classifier - SVM": "https://viz-svm-classifier.streamlit.app/",
    "LLM Bot powered by OpenAI": "https://openai-hot-bot.streamlit.app/",
    "ML Dimensional Reduction - SOM": "https://self-org-map.streamlit.app/",
}


def app_card(name: str, url: str, key: str) -> None:
    """Render one application card with a native external link button."""
    host = url.split("//", 1)[-1].split("/", 1)[0]
    st.markdown(
        f'<div class="app-card"><h3>{name}</h3><small>{host}</small></div>',
        unsafe_allow_html=True,
    )
    st.link_button("Open app ↗", url, use_container_width=True, type="primary")


def render_section(
    title: str,
    subtitle: str,
    apps: dict[str, str],
    search_term: str,
    key_prefix: str,
) -> None:
    """Render a searchable two-column application section."""
    filtered_apps = {
        name: url
        for name, url in apps.items()
        if search_term.lower() in f"{name} {url}".lower()
    }
    st.markdown(
        f'<div class="section-heading"><h2>{title}</h2><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )
    if not filtered_apps:
        st.info("No apps match your search.")
        return
    columns = st.columns(2, gap="medium")
    for index, (name, url) in enumerate(filtered_apps.items()):
        with columns[index % 2]:
            app_card(name, url, f"{key_prefix}-{index}")


st.markdown(
    """
    <div class="hero">
        <h1>🔥 HotStore</h1>
        <p>Explore practical tools for weather, productivity, data, AI, NLP, and machine learning — all in one place.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

search_term = st.text_input(
    "Search the app store",
    placeholder="Try “PDF”, “weather”, “ML”, or “translator”...",
    label_visibility="collapsed",
)

total_apps = len(st_generic_urls) + len(st_ml_dl_urls)
st.caption(f"{total_apps} apps available · Select an app below to open it in a new tab.")

render_section(
    "Utilities & visual tools",
    "Everyday calculators, converters, visualizers, and data utilities.",
    st_generic_urls,
    search_term,
    "utility",
)
render_section(
    "AI, NLP, ML/DL & data analysis",
    "Explore computer vision, language models, document intelligence, and analytics.",
    st_ml_dl_urls,
    search_term,
    "ai",
)

st.markdown(
    """
    <div class="store-footer">
        <strong>© 2025 CX Data & Analytics LLC</strong><br>
        Built by CXLoop.co · Tools for curious minds
    </div>
    """,
    unsafe_allow_html=True,
)

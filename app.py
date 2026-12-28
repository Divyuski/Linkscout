
import streamlit as st
import html
from ml_detector import predict_url
from detector import extract_url_features

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Linkscout | Cybersecurity Intelligence",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "scan_history" not in st.session_state:
    st.session_state.scan_history = []

# =====================================================
# CUSTOM DESIGN
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080d19;
    --panel: #111b2e;
    --panel2: #16233a;
    --border: #263750;
    --text: #f1f5f9;
    --muted: #a6b5ca;
    --blue: #60a5fa;
    --green: #34d399;
    --red: #fb7185;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1250px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3, p, label {
    color: var(--text);
}

/* HEADER */

.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0 22px 0;
    border-bottom: 1px solid var(--border);
}

.brand {
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #ffffff;
}

.brand span {
    color: var(--blue);
}

.brand-caption {
    color: var(--muted);
    font-size: 11px;
    letter-spacing: 2px;
    margin-top: 4px;
}

.online {
    color: var(--green);
    border: 1px solid #23634f;
    background: #102c28;
    padding: 9px 14px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}

/* HERO */

.hero {
    padding: 48px 0 30px 0;
}

.eyebrow {
    color: var(--blue);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 14px;
}

.hero-title {
    font-size: clamp(32px, 5vw, 48px);
    font-weight: 800;
    letter-spacing: -2px;
    line-height: 1.15;
    color: #ffffff;
    margin: 0;
}

.hero-title span {
    color: var(--blue);
}

.hero-description {
    color: var(--muted);
    font-size: 15px;
    line-height: 1.8;
    max-width: 680px;
    margin-top: 15px;
}

/* SCANNER */

.scanner-card {
    background: linear-gradient(135deg, #14243d, #101a2d);
    border: 1px solid #304664;
    border-radius: 18px;
    padding: 26px;
    margin: 15px 0 30px 0;
}

.scanner-heading {
    font-size: 19px;
    font-weight: 700;
    color: white;
}

.scanner-subtitle {
    color: var(--muted);
    font-size: 13px;
    margin-top: 7px;
    margin-bottom: 12px;
}

div[data-testid="stTextInput"] input {
    background: #f8fafc !important;
    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;
    border: 2px solid #64748b !important;
    border-radius: 10px !important;
    min-height: 48px;
    font-size: 14px !important;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #64748b !important;
    -webkit-text-fill-color: #64748b !important;
}

div[data-testid="stFormSubmitButton"] button {
    background: #2563eb !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 48px;
    font-weight: 700 !important;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #1d4ed8 !important;
}

/* SECTION HEADINGS */

.section-heading {
    color: #ffffff;
    font-size: 20px;
    font-weight: 750;
    margin: 35px 0 16px 0;
}

.section-caption {
    color: var(--muted);
    font-size: 13px;
    margin-top: -10px;
    margin-bottom: 18px;
}

/* RESULT CARDS */

.result-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 22px;
    min-height: 125px;
}

.result-label {
    color: #b4c4d9;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.3px;
    margin-bottom: 15px;
}

.result-value {
    color: #ffffff;
    font-size: 25px;
    font-weight: 800;
}

.result-green {
    color: var(--green);
}

.result-red {
    color: var(--red);
}

/* FEATURE CARDS */

.feature-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 17px;
    margin-bottom: 12px;
    min-height: 95px;
}

.feature-label {
    color: #b4c4d9;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 12px;
}

.feature-value {
    color: #ffffff;
    font-size: 23px;
    font-weight: 750;
}

/* DETAILS */

.detail-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 17px 20px;
    color: #e2e8f0;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 12px;
}

.info-card {
    background: #142b45;
    border: 1px solid #315477;
    border-radius: 12px;
    padding: 16px 20px;
    color: #dbeafe;
    font-size: 13px;
    line-height: 1.7;
}

/* HISTORY */

.history-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 10px;
    overflow-wrap: anywhere;
}

.history-url {
    color: #e2e8f0;
    font-size: 13px;
    font-weight: 600;
}

.history-meta {
    color: var(--muted);
    font-size: 12px;
    margin-top: 8px;
}

.empty-state {
    background: var(--panel);
    border: 1px dashed #40536d;
    border-radius: 16px;
    text-align: center;
    padding: 38px 20px;
    margin-top: 20px;
}

.empty-title {
    color: white;
    font-size: 18px;
    font-weight: 700;
    margin-top: 12px;
}

.empty-description {
    color: var(--muted);
    font-size: 13px;
    margin-top: 8px;
}

/* FOOTER */

.footer {
    border-top: 1px solid var(--border);
    padding-top: 22px;
    margin-top: 55px;
    color: #94a3b8;
    font-size: 12px;
    text-align: center;
}
/* CLEAR HISTORY BUTTON */

div[data-testid="stButton"] button {
    background: #7f1d1d !important;
    color: #ffffff !important;
    border: 1px solid #ef4444 !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
}

div[data-testid="stButton"] button p {
    color: #ffffff !important;
}

div[data-testid="stButton"] button:hover {
    background: #991b1b !important;
    color: #ffffff !important;
    border-color: #f87171 !important;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="navbar">
    <div>
        <div class="brand">🔎 Link<span>scout</span></div>
        <div class="brand-caption">CYBERSECURITY INTELLIGENCE</div>
    </div>
    <div class="online">● SYSTEM ONLINE</div>
</div>
""", unsafe_allow_html=True)


# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">URL THREAT DETECTION PLATFORM</div>
    <div class="hero-title">
        Your first line of defence<br>
        against <span>phishing threats.</span>
    </div>
    <div class="hero-description">
        Analyse suspicious URLs using machine learning.
        Identify potentially malicious patterns before
        interacting with unfamiliar websites.
    </div>
</div>
""", unsafe_allow_html=True)


# =====================================================
# URL SCANNER
# =====================================================

st.markdown("""
<div class="scanner-card">
    <div class="scanner-heading">⌕ &nbsp; URL Security Scanner</div>
    <div class="scanner-subtitle">
        Enter a URL below to generate a machine-learning security report.
    </div>
</div>
""", unsafe_allow_html=True)

with st.form("url_scanner"):
    url = st.text_input(
        "Website URL",
        placeholder="https://example.com",
        label_visibility="collapsed"
    )

    submitted = st.form_submit_button(
        "Analyse URL  →",
        use_container_width=True
    )


# =====================================================
# ANALYSIS
# =====================================================

if submitted:

    if not url.strip():
        st.warning("Please enter a URL first.")

    elif not url.strip().lower().startswith(("http://", "https://")):
        st.warning("Please enter a complete URL beginning with http:// or https://.")

    else:
        try:
            with st.spinner("Analysing URL characteristics..."):

                prediction = predict_url(url)
                features = extract_url_features(url)

            is_phishing = prediction == "Phishing"

            category = "Potentially Phishing" if is_phishing else "Lower Risk"
            result_class = "result-red" if is_phishing else "result-green"

            reason = (
                "The machine learning model identified this URL as potentially phishing."
                if is_phishing else
                "The machine learning model did not classify this URL as phishing."
            )

            st.session_state.scan_history.insert(0, {
                "URL": url,
                "Prediction": prediction,
                "Category": category
            })

            st.session_state.scan_history = (
                st.session_state.scan_history[:10]
            )

            # RESULT HEADING

            st.markdown(
                '<div class="section-heading">Security Analysis Report</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="section-caption">Machine learning classification results</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"""
                <div class="result-card">
                    <div class="result-label">MODEL PREDICTION</div>
                    <div class="result-value {result_class}">
                        {html.escape(prediction)}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="result-card">
                    <div class="result-label">THREAT CLASSIFICATION</div>
                    <div class="result-value {result_class}" style="font-size:21px">
                        {html.escape(category)}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # DETECTION DETAILS

            st.markdown(
                '<div class="section-heading">Detection Details</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="detail-card">{reason}</div>',
                unsafe_allow_html=True
            )

            st.markdown("""
            <div class="info-card">
                <b>Security notice:</b> This is an ML-based prediction,
                not a guarantee of website safety. A lower-risk prediction
                does not mean a website is verified or trusted.
            </div>
            """, unsafe_allow_html=True)

            # FEATURE ANALYSIS

            st.markdown(
                '<div class="section-heading">URL Feature Analysis</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="section-caption">Technical characteristics extracted from the submitted URL</div>',
                unsafe_allow_html=True
            )

            display_features = [
                ("URL Length", features["url_length"]),
                ("Domain Length", features["domain_length"]),
                ("Dot Count", features["dot_count"]),
                ("Subdomains", features["subdomain_count"]),
                ("HTTPS Enabled", "Yes" if features["has_https"] else "No"),
                ("IP Address", "Yes" if features["has_ip"] else "No"),
                ("@ Symbol", "Yes" if features["has_at_symbol"] else "No"),
                ("Punycode", "Yes" if features["has_punycode"] else "No"),
                ("Suspicious Keyword", "Yes" if features["has_suspicious_keyword"] else "No")
            ]

            feature_columns = st.columns(3)

            for index, (label, value) in enumerate(display_features):
                with feature_columns[index % 3]:
                    st.markdown(f"""
                    <div class="feature-card">
                        <div class="feature-label">{html.escape(label)}</div>
                        <div class="feature-value">{html.escape(str(value))}</div>
                    </div>
                    """, unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Analysis error: {e}")


# =====================================================
# INITIAL EMPTY STATE
# =====================================================

if not submitted:

    st.markdown("""
    <div class="empty-state">
        <div style="font-size:38px;">🛡️</div>
        <div class="empty-title">Your security workspace is ready</div>
        <div class="empty-description">
            Submit a URL above to generate your first threat analysis report.
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# RECENT SCANS
# =====================================================

if st.session_state.scan_history:

    st.markdown(
        '<div class="section-heading">Recent Scan Activity</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">Your latest URL analysis sessions</div>',
        unsafe_allow_html=True
    )

    for item in st.session_state.scan_history:

        prediction_color = (
            "#fb7185" if item["Prediction"] == "Phishing"
            else "#34d399"
        )

        safe_url = html.escape(item["URL"])

        st.markdown(f"""
        <div class="history-card">
            <div class="history-url">{safe_url}</div>
            <div class="history-meta">
                Prediction:
                <span style="color:{prediction_color};font-weight:700">
                    {html.escape(item["Prediction"])}
                </span>
                &nbsp; • &nbsp;
                {html.escape(item["Category"])}
            </div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Clear Scan History", use_container_width=False):
        st.session_state.scan_history = []
        st.rerun()


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    <b style="color:#cbd5e1">LINKSCOUT</b><br><br>
    Machine Learning Based Phishing URL Detection<br>
    Built with Python · Streamlit · Scikit-learn · Flask
    <br><br>
    Educational Cybersecurity Prototype · 2026
</div>
""", unsafe_allow_html=True)

from html import escape
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


FRONTEND_DIR = Path(__file__).resolve().parents[1]
ASSETS_DIR = FRONTEND_DIR / "assets"
LOGO_PATH = ASSETS_DIR / "logo.png"
STYLES_PATH = ASSETS_DIR / "styles.css"


def load_global_css() -> None:
    if not STYLES_PATH.exists():
        raise FileNotFoundError(f"Global stylesheet not found: {STYLES_PATH}")
    css = STYLES_PATH.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def configure_page(title: str) -> None:
    st.set_page_config(
        page_title=f"{title} | AarogyaAI",
        page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else None,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    load_global_css()
    _enable_parallax()


def _enable_parallax() -> None:
    components.html(
        """
        <script>
        (() => {
          const parentWindow = window.parent;
          const root = parentWindow.document.documentElement;
          if (parentWindow.__aarogyaParallaxReady) return;
          parentWindow.__aarogyaParallaxReady = true;
          parentWindow.addEventListener("mousemove", (event) => {
            const x = event.clientX / parentWindow.innerWidth - 0.5;
            const y = event.clientY / parentWindow.innerHeight - 0.5;
            root.style.setProperty("--px", `${x * 12}px`);
            root.style.setProperty("--py", `${y * 8}px`);
            root.style.setProperty("--ox", `${x * -22}px`);
            root.style.setProperty("--oy", `${y * -16}px`);
            root.style.setProperty("--tx", `${x * 18}px`);
            root.style.setProperty("--ty", `${y * 12}px`);
          }, { passive: true });
        })();
        </script>
        """,
        height=0,
        width=0,
    )


def render_sidebar(active: str) -> None:
    with st.sidebar:
        if LOGO_PATH.exists():
            _, center, _ = st.columns([1, 1.15, 1])
            with center:
                st.image(str(LOGO_PATH), use_container_width=True)
        st.markdown(
            '<div class="brand-lockup"><strong>AarogyaAI</strong>'
            "<span>Preventive intelligence</span></div>",
            unsafe_allow_html=True,
        )
        destinations = [
            ("Home", "app.py", "01"),
            ("Assessment", "pages/2_Health_Assessment.py", "02"),
            ("Dashboard", "pages/3_Dashboard.py", "03"),
            ("Recommendations", "pages/4_Recommendations.py", "04"),
        ]
        for label, path, icon in destinations:
            if st.button(
                f"{icon}  {label}",
                key=f"nav_{label}",
                use_container_width=True,
                type="primary" if label == active else "secondary",
            ):
                st.switch_page(path)
        st.markdown(
            '<div class="sidebar-status"><i></i>AI screening service ready<br>'
            "Private by design. Built for preventive awareness.</div>",
            unsafe_allow_html=True,
        )


def render_page_header(title: str, subtitle: str, number: str) -> None:
    st.markdown(
        f'<div class="page-header"><div class="page-number">{escape(number)}</div><div>'
        f"<h1>{escape(title)}</h1><p>{escape(subtitle)}</p></div></div>",
        unsafe_allow_html=True,
    )


def section_heading(title: str, eyebrow: str, description: str = "") -> None:
    st.markdown(
        '<div class="section-heading"><div>'
        f'<div class="eyebrow">{escape(eyebrow)}</div><h2>{escape(title)}</h2></div>'
        f"<p>{escape(description)}</p></div>",
        unsafe_allow_html=True,
    )


def glass_card(
    title: str,
    body: str,
    icon: str = "",
    eyebrow: str = "",
) -> None:
    icon_html = f'<div class="glass-card__icon">{escape(icon)}</div>' if icon else ""
    eyebrow_html = (
        f'<div class="glass-card__eyebrow">{escape(eyebrow)}</div>' if eyebrow else ""
    )
    st.markdown(
        f'<div class="glass-card">{icon_html}{eyebrow_html}'
        f"<h3>{escape(title)}</h3><p>{escape(body)}</p></div>",
        unsafe_allow_html=True,
    )


def metric_card(label: str, value: str, detail: str, color: str = "#3B82F6") -> None:
    allowed_colors = {
        "#3B82F6", "#22C55E", "#F59E0B", "#EF4444", "#06B6D4", "#8B5CF6"
    }
    safe_color = color if color in allowed_colors else "#3B82F6"
    st.markdown(
        f'<div class="metric-card" style="--metric-color:{safe_color}">'
        f"<label>{escape(label)}</label><strong>{escape(value)}</strong>"
        f'<small><span class="metric-dot"></span>{escape(detail)}</small></div>',
        unsafe_allow_html=True,
    )


def recommendation_card(
    category: str,
    title: str,
    description: str,
    priority: str,
    icon: str,
) -> None:
    priority_key = priority.lower().replace(" ", "-")
    priority_class = (
        priority_key
        if priority_key in {"high-priority", "medium-priority", "low-priority"}
        else "low-priority"
    )
    st.markdown(
        '<div class="recommendation-card"><div class="recommendation-card__layout">'
        f'<div class="recommendation-card__icon">{escape(icon)}</div>'
        '<div class="recommendation-card__content">'
        f'<span class="priority {priority_class}">{escape(priority)}</span>'
        f"<h4>{escape(title)}</h4><p>{escape(description)}</p>"
        f'<div class="glass-card__eyebrow">{escape(category)}</div>'
        "</div></div></div>",
        unsafe_allow_html=True,
    )


def render_home() -> None:
    st.markdown(
        """
        <section class="hero">
          <div class="orb orb-one"></div><div class="orb orb-two"></div>
          <div class="hero-content">
            <div class="hero-badge">Preventive health intelligence</div>
            <h1>AarogyaAI</h1>
            <h2>AI-Powered Preventive Health Intelligence</h2>
            <p>Understand diabetes and heart-health risk signals in minutes, then turn
            complex health data into focused, practical next steps.</p>
            <div class="trust-row">
              <span class="trust-pill">Secure assessment</span>
              <span class="trust-pill">Instant risk analysis</span>
              <span class="trust-pill">Personalized guidance</span>
            </div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )
    # Center the CTA buttons
    cta_col1, cta_col2, cta_col3 = st.columns([1, 2, 1])
    with cta_col2:
        if st.button("Start Health Assessment", type="primary", use_container_width=True):
            st.switch_page("pages/2_Health_Assessment.py")

    section_heading(
        "Key Benefits",
        "What you receive",
        "A focused experience from assessment to practical action.",
    )
    features = [
        ("D", "Diabetes Prediction", "Model-estimated risk from core metabolic indicators."),
        ("H", "Heart Risk Analysis", "A focused view of cardiovascular risk signals."),
        ("P", "Personalized Guidance", "Practical next steps shaped by your health profile."),
        ("R", "Portable Reports", "A concise PDF summary to discuss with a clinician."),
    ]
    for column, (icon, title, body) in zip(st.columns(4, gap="medium"), features):
        with column:
            glass_card(title, body, icon=icon)

    section_heading(
        "How It Works",
        "Step-by-step",
        "Four simple steps. No dense charts or clinical jargon.",
    )
    steps = [
        ("01", "Enter Health Data", "Share essential health and lifestyle measures."),
        ("02", "AI Analysis", "Your profile is securely sent to the prediction service."),
        ("03", "Review Risk Signals", "See diabetes and heart risk estimates side by side."),
        ("04", "Take Focused Action", "Use personalized guidance to support healthier habits."),
    ]
    for column, (number, title, body) in zip(st.columns(4, gap="medium"), steps):
        with column:
            glass_card(title, body, eyebrow=number)

    section_heading(
        "Ready to Start?",
        "Call to action",
        "Take the first step towards better health awareness.",
    )
    # Center the final CTA
    final_cta1, final_cta2, final_cta3 = st.columns([1, 2, 1])
    with final_cta2:
        if st.button("Begin Your Health Assessment", type="primary", use_container_width=True):
            st.switch_page("pages/2_Health_Assessment.py")

    st.markdown(
        '<div class="disclaimer"><strong>Medical disclaimer</strong> '
        "AarogyaAI supports health awareness and preventive conversations. It does not "
        "diagnose disease, prescribe treatment, or replace qualified medical care.</div>",
        unsafe_allow_html=True,
    )


def risk_color(score: float) -> str:
    if score <= 30:
        return "#22C55E"
    if score <= 70:
        return "#F59E0B"
    return "#EF4444"


def require_prediction() -> None:
    if "prediction_results" not in st.session_state or "user_inputs" not in st.session_state:
        st.warning("Complete a health assessment before opening this page.")
        if st.button("Go to Health Assessment", type="primary"):
            st.switch_page("pages/2_Health_Assessment.py")
        st.stop()

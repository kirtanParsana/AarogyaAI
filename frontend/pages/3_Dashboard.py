import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from utils.report_generator import generate_health_report
from utils.ui import (
    configure_page,
    glass_card,
    metric_card,
    recommendation_card,
    render_page_header,
    render_sidebar,
    require_prediction,
    risk_color,
    section_heading,
)


configure_page("Dashboard")
render_sidebar("Dashboard")
require_prediction()

inputs = st.session_state["user_inputs"]
result = st.session_state["prediction_results"]

render_page_header(
    "Your Health Dashboard",
    "A clear view of your current model-estimated risk profile.",
    "03",
)

values = [
    ("Diabetes Risk", f'{result["diabetes_risk"]:.0f}%', result["diabetes_label"], risk_color(result["diabetes_risk"])),
    ("Heart Risk", f'{result["heart_risk"]:.0f}%', result["heart_label"], risk_color(result["heart_risk"])),
    ("BMI", f'{inputs["bmi"]:.1f}', "kg/m²", "#06B6D4"),
    ("Health Score", f'{result["confidence_score"] * 100:.0f}%', "Combined estimate", "#8B5CF6"),
]
section_heading(
    "Your Health Summary",
    "At a glance",
    "The most important signals from your latest assessment.",
)
metric_columns = st.columns(4, gap="medium")
for column, (label, value, detail, color) in zip(metric_columns, values):
    with column:
        metric_card(label, value, detail, color)


def gauge(value: float, title: str) -> go.Figure:
    color = risk_color(value)
    figure = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number={"suffix": "%", "font": {"size": 42, "color": "#F9FAFB"}},
            title={"text": title, "font": {"size": 17, "color": "#D1D5DB"}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 0, "tickcolor": "#4B5563", "tickfont": {"color": "#9CA3AF"}},
                "bar": {"color": color, "thickness": 0.28},
                "bgcolor": "rgba(255,255,255,0.03)",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 30], "color": "rgba(34,197,94,.16)"},
                    {"range": [30, 70], "color": "rgba(245,158,11,.16)"},
                    {"range": [70, 100], "color": "rgba(239,68,68,.16)"},
                ],
                "threshold": {
                    "line": {"color": color, "width": 4},
                    "thickness": 0.75,
                    "value": value,
                },
            },
        )
    )
    figure.update_layout(
        height=300,
        margin={"l": 28, "r": 28, "t": 70, "b": 20},
        paper_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter, sans-serif", "color": "#D1D5DB"},
    )
    return figure


section_heading(
    "Risk Analysis",
    "Model visualization",
    "Screening estimates are shown on a 0-100 risk scale.",
)
gauge_1, gauge_2 = st.columns(2, gap="large")
with gauge_1:
    st.plotly_chart(
        gauge(result["diabetes_risk"], "Diabetes Risk"),
        use_container_width=True,
        config={"displayModeBar": False},
    )
with gauge_2:
    st.plotly_chart(
        gauge(result["heart_risk"], "Heart Disease Risk"),
        use_container_width=True,
        config={"displayModeBar": False},
    )

# Row 3: Health Insights
section_heading(
    "AI Health Insights",
    "What stands out",
    "Plain-language observations based on your submitted profile.",
)
insight_columns = st.columns(min(len(result["insights"]), 3), gap="medium")
for index, insight in enumerate(result["insights"]):
    with insight_columns[index % len(insight_columns)]:
        glass_card(
            f"Insight {index + 1:02d}",
            str(insight),
            eyebrow="AI observation",
        )

# Row 4: Recommendations Preview
section_heading(
    "Recommended Next Steps",
    "Personalized guidance",
    "A preview of practical actions selected for your profile.",
)
preview_columns = st.columns(3, gap="medium")
for index, recommendation in enumerate(result["recommendations"][:3]):
    item = recommendation if isinstance(recommendation, dict) else {"text": recommendation}
    with preview_columns[index]:
        recommendation_card(
            str(item.get("category", "Health")),
            str(item.get("title", item.get("category", "Health action"))),
            str(item.get("text", "")),
            str(item.get("priority", "Medium Priority")),
            f"{index + 1:02d}",
        )

# Row 5: Download Report Section
section_heading(
    "Keep Your Results",
    "Health report",
    "Download a portable PDF or explore your complete action plan.",
)
report = generate_health_report(inputs, result, result["recommendations"])
action_1, action_2, action_3 = st.columns([1, 1, 1])
with action_1:
    glass_card(
        "Download Health Report",
        "Save a concise summary of your inputs, risk analysis, and recommendations.",
        icon="PDF",
    )
    st.download_button(
        "Download PDF Health Report",
        data=report,
        file_name="AarogyaAI_Health_Report.pdf",
        mime="application/pdf",
        type="primary",
        use_container_width=True,
    )
with action_2:
    glass_card(
        "Explore Your Action Plan",
        "Review all recommendations by nutrition, movement, sleep, and lifestyle.",
        icon="AI",
    )
    if st.button("View Personalized Recommendations", use_container_width=True):
        st.switch_page("pages/4_Recommendations.py")

st.markdown(
    '<div class="disclaimer"><strong>Medical disclaimer</strong> '
    "These results are model-generated screening estimates, not a diagnosis. "
    "Discuss concerning values or symptoms with a qualified healthcare professional.</div>",
    unsafe_allow_html=True,
)

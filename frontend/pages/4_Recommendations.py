from collections import defaultdict

import streamlit as st

from utils.ui import (
    configure_page,
    glass_card,
    recommendation_card,
    render_page_header,
    render_sidebar,
    require_prediction,
    section_heading,
)


configure_page("Recommendations")
render_sidebar("Recommendations")
require_prediction()

render_page_header(
    "Personalized Guidance",
    "Small, practical actions selected from your assessment profile.",
    "04",
)
section_heading(
    "Your Preventive Action Plan",
    "Recommended for you",
    "Start with high-priority actions and build consistency over time.",
)

recommendations = st.session_state.get("recommendations", [])
grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
for recommendation in recommendations:
    if isinstance(recommendation, str):
        grouped["Lifestyle"].append(
            {"text": recommendation, "priority": "Medium Priority"}
        )
    else:
        grouped[recommendation.get("category", "Lifestyle")].append(recommendation)

category_meta = {
    "Diet": ("Nutrition", "Build steadier energy and metabolic health.", "DI"),
    "Exercise": ("Movement", "Support cardiovascular fitness and insulin sensitivity.", "EX"),
    "Sleep": ("Recovery", "Protect restorative sleep and daily resilience.", "SL"),
    "Hydration": ("Hydration", "Maintain consistent fluid intake.", "HY"),
    "Lifestyle": ("Lifestyle", "Reduce avoidable risk through sustainable habits.", "LI"),
}

tabs = st.tabs(list(category_meta))
for tab, (category, (title, subtitle, icon)) in zip(tabs, category_meta.items()):
    with tab:
        st.markdown(f"### {title}")
        st.caption(subtitle)
        items = grouped.get(category, [])
        if not items:
            glass_card(
                "No action flagged",
                "Keep following balanced preventive-health habits.",
                icon=icon,
            )
        else:
            # Create responsive grid: 3 columns on desktop, 2 on tablet, 1 on mobile
            cols = st.columns(3, gap="medium")
            for idx, item in enumerate(items):
                priority = item.get("priority", "Low Priority")
                with cols[idx % 3]:
                    recommendation_card(
                        category,
                        str(item.get("title", category + " action")),
                        str(item.get("text", "")),
                        priority,
                        icon,
                    )
                    with st.expander("Why this matters"):
                        st.write(
                            item.get(
                                "reason",
                                "Consistent preventive habits can improve the health factors "
                                "associated with long-term cardiometabolic risk.",
                            )
                        )

st.markdown(
    '<div class="disclaimer"><strong>Use guidance thoughtfully.</strong> '
    "Do not change prescribed medication or treatment based on this application. "
    "A clinician can tailor these suggestions to your medical history.</div>",
    unsafe_allow_html=True,
)

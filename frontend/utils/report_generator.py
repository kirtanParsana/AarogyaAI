from io import BytesIO
from typing import Any

from fpdf import FPDF


DISCLAIMER = (
    "This report provides model-generated screening estimates for educational and "
    "preventive-health purposes. It is not a medical diagnosis and does not replace "
    "professional evaluation, testing, or treatment."
)


def _safe(value: Any) -> str:
    return str(value).encode("latin-1", "replace").decode("latin-1")


def generate_health_report(
    user_inputs: dict[str, Any],
    prediction_results: dict[str, Any],
    recommendations: list[Any],
) -> bytes:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()
    pdf.set_fill_color(16, 120, 117)
    pdf.rect(0, 0, 210, 34, "F")
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_xy(16, 11)
    pdf.cell(0, 10, "AarogyaAI Health Report")

    pdf.set_text_color(24, 43, 66)
    pdf.set_xy(16, 44)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 8, "User summary")
    pdf.set_font("Helvetica", "", 10)
    summary = [
        ("Age", f'{user_inputs["age"]} years'),
        ("Gender", user_inputs["gender"]),
        ("BMI", f'{user_inputs["bmi"]:.1f}'),
        ("Fasting glucose", f'{user_inputs["glucose"]:.0f} mg/dL'),
        ("Systolic blood pressure", f'{user_inputs["blood_pressure"]:.0f} mmHg'),
        ("Sleep", f'{user_inputs["sleep"]:.1f} hours/night'),
    ]
    for label, value in summary:
        pdf.set_x(16)
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(54, 7, _safe(label))
        pdf.set_font("Helvetica", "", 10)
        pdf.cell(0, 7, _safe(value), ln=True)

    pdf.ln(4)
    pdf.set_x(16)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 9, "Risk assessment", ln=True)
    risks = [
        (
            "Diabetes risk",
            prediction_results["diabetes_risk"],
            prediction_results["diabetes_label"],
        ),
        (
            "Heart disease risk",
            prediction_results["heart_risk"],
            prediction_results["heart_label"],
        ),
        (
            "Model confidence",
            prediction_results["confidence_score"] * 100,
            "Combined estimate",
        ),
    ]
    for label, score, level in risks:
        pdf.set_x(16)
        pdf.set_fill_color(237, 247, 246)
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(62, 10, _safe(label), border=0, fill=True)
        pdf.set_font("Helvetica", "", 11)
        pdf.cell(30, 10, f"{score:.0f}%", border=0, fill=True)
        pdf.cell(0, 10, _safe(level), border=0, fill=True, ln=True)
        pdf.ln(1)

    pdf.ln(4)
    pdf.set_x(16)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 9, "Personalized recommendations", ln=True)
    pdf.set_font("Helvetica", "", 10)
    for index, recommendation in enumerate(recommendations, start=1):
        text = recommendation if isinstance(recommendation, str) else recommendation.get("text", "")
        pdf.set_x(16)
        pdf.multi_cell(178, 6, _safe(f"{index}. {text}"))
        pdf.ln(1)

    pdf.ln(4)
    pdf.set_x(16)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Medical disclaimer", ln=True)
    pdf.set_x(16)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(76, 92, 111)
    pdf.multi_cell(178, 5, _safe(DISCLAIMER))

    output = pdf.output(dest="S")
    if isinstance(output, bytearray):
        return bytes(output)
    if isinstance(output, bytes):
        return output
    if isinstance(output, str):
        return output.encode("latin-1")
    buffer = BytesIO()
    buffer.write(output)
    return buffer.getvalue()

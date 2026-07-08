
import sys
from importlib.metadata import distributions
from pathlib import Path

output_file = Path(__file__).parent / "streamlit_check_output.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write(f"Python executable: {sys.executable}\n")
    try:
        import streamlit
        f.write(f"✅ Streamlit imported successfully!\n")
        f.write(f"   Streamlit version: {streamlit.__version__}\n")
        f.write(f"   Streamlit path: {Path(streamlit.__file__).parent}\n")
    except Exception as e:
        f.write(f"❌ Failed to import streamlit: {type(e).__name__}: {e}\n")
        f.write("\nInstalled packages:\n")
        for d in distributions():
            f.write(f"- {d.metadata['Name']}=={d.metadata['Version']}\n")
print(f"Output written to: {output_file}")

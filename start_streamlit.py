
import sys
from pathlib import Path
from streamlit.web import cli as stcli

frontend_dir = Path(__file__).parent / "frontend"
app_path = frontend_dir / "app.py"

sys.argv = ["streamlit", "run", str(app_path), "--server.port", "8501", "--server.headless", "true"]

print(f"🚀 Starting Streamlit at http://localhost:8501")
print(f"📄 App path: {app_path}")

stcli.main()

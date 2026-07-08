
import sys
from pathlib import Path
from streamlit.web import cli as stcli

# Redirect output to log file
log_file = Path(__file__).parent / "streamlit_server_log.txt"
f = open(log_file, "w", encoding="utf-8")
sys.stdout = f
sys.stderr = f

frontend_dir = Path(__file__).parent / "frontend"
app_path = frontend_dir / "app.py"

sys.argv = ["streamlit", "run", str(app_path), "--server.port", "8501", "--server.headless", "true"]

print(f"🚀 Starting Streamlit at http://localhost:8501")
print(f"📄 App path: {app_path}")
print(f"📝 Logs written to: {log_file}")

stcli.main()
f.close()

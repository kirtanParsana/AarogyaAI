
import sys
import signal
from pathlib import Path
from streamlit.web import cli as stcli

# Log file
log_file = Path(__file__).parent / "streamlit_main_log.txt"
f = open(log_file, "w", encoding="utf-8")
sys.stdout = f
sys.stderr = f

# Disable signal handlers for now
original_sigterm = signal.getsignal(signal.SIGTERM)
original_sigint = signal.getsignal(signal.SIGINT)
signal.signal(signal.SIGTERM, signal.SIG_IGN)
signal.signal(signal.SIGINT, signal.SIG_IGN)

frontend_dir = Path(__file__).parent / "frontend"
app_path = frontend_dir / "app.py"
sys.argv = ["streamlit", "run", str(app_path), "--server.port", "8501", "--server.headless", "true"]

print(f"🚀 Starting Streamlit at http://localhost:8501")
print(f"📄 App path: {app_path}")

try:
    stcli.main()
except KeyboardInterrupt:
    print("🛑 Stopped by user")
finally:
    signal.signal(signal.SIGTERM, original_sigterm)
    signal.signal(signal.SIGINT, original_sigint)
    f.close()

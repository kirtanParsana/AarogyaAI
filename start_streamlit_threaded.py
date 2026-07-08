
import sys
import time
import threading
from pathlib import Path
from streamlit.web import cli as stcli

# Log file
log_file = Path(__file__).parent / "streamlit_threaded_log.txt"
f = open(log_file, "w", encoding="utf-8")
sys.stdout = f
sys.stderr = f

# Streamlit thread
def run_streamlit():
    frontend_dir = Path(__file__).parent / "frontend"
    app_path = frontend_dir / "app.py"
    sys.argv = ["streamlit", "run", str(app_path), "--server.port", "8501", "--server.headless", "true"]
    print(f"🚀 Starting Streamlit thread...")
    print(f"📄 App path: {app_path}")
    stcli.main()

# Start Streamlit in a thread
st_thread = threading.Thread(target=run_streamlit, daemon=True)
st_thread.start()

# Keep main thread alive
print("✅ Streamlit thread started, keeping main thread alive...")
time.sleep(30)
print("⏰ 30 seconds passed, exiting...")
f.close()


import sys
from pathlib import Path
from streamlit.web import cli as stcli

log_file = Path(__file__).parent / "streamlit_help_log.txt"
f = open(log_file, "w", encoding="utf-8")
sys.stdout = f
sys.stderr = f

sys.argv = ["streamlit", "--help"]
stcli.main()
f.close()
print(f"Help log written to: {log_file}")

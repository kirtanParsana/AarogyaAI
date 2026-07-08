
import py_compile
from pathlib import Path

frontend_dir = Path(__file__).parent
success = 0
fail = 0

print(f"Compiling all .py files in {frontend_dir}...")
for py_file in frontend_dir.rglob("*.py"):
    if "__pycache__" in py_file.parts:
        continue
    try:
        py_compile.compile(str(py_file), doraise=True)
        print(f"OK: {py_file.relative_to(frontend_dir)}")
        success += 1
    except Exception as e:
        print(f"FAIL: {py_file.relative_to(frontend_dir)}: {type(e).__name__}: {e}")
        fail += 1

print(f"\nSummary: {success} succeeded, {fail} failed")

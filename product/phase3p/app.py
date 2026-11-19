"""JEJU DATA ATLAS 실제 Streamlit 진입점. cwd=phase3p에서 실행을 권장한다."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0,str(ROOT))
from phase3p.design.view import main

main()

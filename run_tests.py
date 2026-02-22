"""Script para ejecutar las pruebas unitarias."""
import sys
from pathlib import Path

# Añadir src y packages al path
project_root = Path(__file__).parent
src_path = project_root / "src"
packages_path = project_root / "packages"
sys.path.insert(0, str(src_path))
if packages_path.exists():
    sys.path.insert(0, str(packages_path))

import pytest

if __name__ == "__main__":
    sys.exit(pytest.main(["-v", "--tb=short", "src/tests"]))

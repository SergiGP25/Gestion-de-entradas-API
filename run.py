"""Script para ejecutar el servidor de desarrollo."""
import sys
from pathlib import Path

# Añadir src al path para encontrar el paquete app
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

# Si existe ./packages (instalación local), añadirlo al path
packages = project_root / "packages"
if packages.exists():
    sys.path.insert(0, str(packages))

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        reload_dirs=["src"],
    )

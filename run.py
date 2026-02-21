"""Script para ejecutar el servidor de desarrollo."""
import sys
from pathlib import Path

# Si existe ./packages (instalación local), añadirlo al path
packages = Path(__file__).parent / "packages"
if packages.exists():
    sys.path.insert(0, str(packages))

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )

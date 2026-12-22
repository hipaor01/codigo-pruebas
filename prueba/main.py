import os
import platform
import sys
from datetime import datetime, timezone


def main() -> int:
    """Imprime información básica para verificar que la imagen se ha construido y ejecuta bien."""
    print("Imagen de prueba para Artifact Registry")
    print("Versión:     2 (prueba de actualización del job)")
    print(f"Fecha UTC:   {datetime.now(timezone.utc).isoformat()}")
    print(f"Python:      {sys.version.split()[0]}")
    print(f"Plataforma:  {platform.platform()}")
    print(f"IMAGE_TAG:   {os.getenv('IMAGE_TAG', 'no definido')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

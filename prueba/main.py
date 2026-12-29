import json
import os
import platform
import sys
from datetime import datetime, timezone


def log_error_ejemplo() -> None:
    """Imprime un log de error estructurado (JSON en una línea) que Cloud Logging reconoce.

    Cloud Logging interpreta `severity` y `message` del JSON escrito en stdout/stderr,
    de modo que la entrada queda con severidad ERROR y puede disparar la alerta por mail.
    """
    entrada = {
        "severity": "ERROR",
        "message": "Error de ejemplo para probar la notificación por mail",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "error": {"type": "ValueError", "detail": "Fallo simulado, no es un error real"},
        "image_tag": os.getenv("IMAGE_TAG", "no definido"),
    }
    print(json.dumps(entrada, ensure_ascii=False), file=sys.stderr, flush=True)


def main() -> int:
    """Imprime información básica para verificar que la imagen se ha construido y ejecuta bien."""
    print("Imagen de prueba para Artifact Registry")
    print("Versión:     2 (prueba de actualización del job)")
    print(f"Fecha UTC:   {datetime.now(timezone.utc).isoformat()}")
    print(f"Python:      {sys.version.split()[0]}")
    print(f"Plataforma:  {platform.platform()}")
    print(f"IMAGE_TAG:   {os.getenv('IMAGE_TAG', 'no definido')}")
    log_error_ejemplo()
    return 0


if __name__ == "__main__":
    sys.exit(main())

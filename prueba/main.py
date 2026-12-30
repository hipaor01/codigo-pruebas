import os
import platform
import sys
from datetime import date, datetime, timezone


def main() -> int:
    """Imprime información básica para verificar que la imagen se ha construido y ejecuta bien."""
    print("Imagen de prueba para Artifact Registry")
    print("Versión:     2 (prueba de actualización del job)")
    print(f"Fecha UTC:   {datetime.now(timezone.utc).isoformat()}")
    print(f"Python:      {sys.version.split()[0]}")
    print(f"Plataforma:  {platform.platform()}")
    print(f"IMAGE_TAG:   {os.getenv('IMAGE_TAG', 'no definido')}")

    fecha = os.getenv("FECHA_PROCESO")
    if not fecha:
        print("ERROR: falta la variable de entorno FECHA_PROCESO (formato YYYY-MM-DD)", file=sys.stderr)
        return 1
    try:
        fecha_proceso = date.fromisoformat(fecha)
    except ValueError:
        print(f"ERROR: FECHA_PROCESO='{fecha}' no tiene formato YYYY-MM-DD", file=sys.stderr)
        return 1
    print(f"FECHA_PROCESO: {fecha_proceso.isoformat()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

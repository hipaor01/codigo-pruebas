import json
import os
import sys

import psycopg

# Variable de entorno que Cloud Run rellena desde Secret Manager (--set-secrets).
CREDENTIALS_ENV = "DB_CREDENTIALS"
REQUIRED_KEYS = ("host", "user", "password", "dbname")


def load_credentials() -> dict:
    """Lee y valida el JSON de credenciales: {host, user, password, dbname[, port]}."""
    raw = os.getenv(CREDENTIALS_ENV)
    if not raw:
        raise RuntimeError(f"La variable de entorno {CREDENTIALS_ENV} no está definida")
    creds = json.loads(raw)
    missing = [key for key in REQUIRED_KEYS if key not in creds]
    if missing:
        raise RuntimeError(f"Faltan claves en el secreto: {', '.join(missing)}")
    return creds


def main() -> int:
    """Conecta a PostgreSQL con las credenciales del secreto y consulta la versión del servidor."""
    creds = load_credentials()
    print(f"Conectando a {creds['host']}/{creds['dbname']} como {creds['user']}")
    with psycopg.connect(
        host=creds["host"],
        port=creds.get("port", 5432),
        user=creds["user"],
        password=creds["password"],
        dbname=creds["dbname"],
        connect_timeout=10,
    ) as conn:
        version = conn.execute("SELECT version()").fetchone()[0]
    print(f"Versión:     {version}")
    print(f"IMAGE_TAG:   {os.getenv('IMAGE_TAG', 'no definido')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

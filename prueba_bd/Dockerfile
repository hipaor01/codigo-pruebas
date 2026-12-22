FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# pyproject.toml es la única fuente de dependencias: se extraen de ahí en lugar de duplicarlas.
# Se copia solo este fichero primero para aprovechar la caché de capas.
COPY pyproject.toml .
RUN python -c "import tomllib; print('\n'.join(tomllib.load(open('pyproject.toml','rb'))['project']['dependencies']))" > /tmp/requirements.txt \
    && pip install -r /tmp/requirements.txt \
    && rm /tmp/requirements.txt

# Usuario sin privilegios
RUN useradd --create-home appuser
USER appuser

COPY --chown=appuser:appuser main.py .

CMD ["python", "main.py"]

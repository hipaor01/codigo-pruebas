FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Usuario sin privilegios
RUN useradd --create-home appuser
USER appuser

COPY --chown=appuser:appuser main.py .

CMD ["python", "main.py"]

FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && python -m spacy download en_core_web_sm
COPY src ./src
COPY config ./config
RUN useradd --create-home --uid 10001 appuser
USER appuser
CMD ["python", "-m", "src.pii_demo", "--environment", "dev"]

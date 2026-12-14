FROM python:3.14-slim

# Same Python and package versions the test suite passes with (scripts/test.sh); unpinned installs fail to resolve.
RUN pip install --no-cache-dir --default-timeout=120 \
        httpx==0.29.0 pypdf==7.3.0 python-docx==1.2.0 pypdfium2==5.15.2 pillow==13.0.0 neo4j==6.4.1 \
        fastapi==0.165.2 opentelemetry-api==1.45.3 python-multipart==0.0.34 uvicorn==0.56.0 langgraph==1.2.25 \
    && useradd --create-home --shell /usr/sbin/nologin ragify

WORKDIR /app
COPY --chown=ragify:ragify RAG/CODE/ .
USER ragify

CMD exec uvicorn backend.main:build_app --factory --host 0.0.0.0 --port "${PORT:-8000}" --proxy-headers --forwarded-allow-ips="*"

# Imagem da API do App de Biblioteca (FastAPI + SQLite).
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATABASE_URL=sqlite:////data/library.db

WORKDIR /app

# Instala as dependências antes de copiar o código: se só o código mudar,
# o Docker reaproveita esta camada e o build fica rápido.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY *.py .

# O banco fica num volume, para não se perder quando o container é recriado.
RUN mkdir /data && useradd --create-home api && chown api /data
USER api
VOLUME /data

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

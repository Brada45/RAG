
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y curl && \
    rm -rf /var/lib/apt/lists/*

ENV OLLAMA_URL=http://host.docker.internal:11434

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py ./main.py
COPY src/ ./src/
COPY data/ ./data/
COPY dokumentacija_md/ ./dokumentacija_md/

EXPOSE 8000

CMD ["sh", "-c", "python src/build_knowledge_base.py && exec uvicorn main:app --host 0.0.0.0 --port 8000"]

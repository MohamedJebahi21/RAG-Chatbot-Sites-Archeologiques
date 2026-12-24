FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HF_HOME=/cache/huggingface

WORKDIR /app

# CPU-only PyTorch keeps the image several GB smaller than the default CUDA build.
RUN pip install --index-url https://download.pytorch.org/whl/cpu torch
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

# Build the vector store from data/, then start the chat.
CMD ["sh", "-c", "python ingest.py && streamlit run app.py --server.address=0.0.0.0 --server.port=8501"]

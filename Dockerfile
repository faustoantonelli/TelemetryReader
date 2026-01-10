FROM python:3.9-slim

# Installazione dipendenze di sistema per asammdf
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Installazione librerie Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia tutto il progetto
COPY . .

# Esegue lo script
CMD ["python", "scripts/process_mf4.py"]
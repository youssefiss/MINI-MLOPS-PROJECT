FROM python:3.11-slim

# create non-root user
RUN groupadd --gid 1000 appuser \
 && useradd --uid 1000 --gid appuser --shell /bin/bash -m appuser

WORKDIR /app

# copy only requirements first for layer caching
COPY requirements*.txt /app/

# system deps for common wheels (adjust if not needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential gcc libpq-dev curl \
 && rm -rf /var/lib/apt/lists/*

# install python deps
RUN pip install --no-cache-dir -r requirements.txt

# copy app
COPY src/ ./src


# ensure non-root
USER appuser

# default command (adjust to your CLI module)
CMD ["python", "-m", "monproj.cli"]

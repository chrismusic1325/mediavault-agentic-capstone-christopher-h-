FROM python:3.12-slim
WORKDIR /workspace
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 CAPSTONE_STATE=/tmp/capstone-state
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -m -u 10001 runner
COPY . /workspace
USER runner
CMD ["python", "-m", "pytest", "-p", "no:cacheprovider", "eval", "-q"]

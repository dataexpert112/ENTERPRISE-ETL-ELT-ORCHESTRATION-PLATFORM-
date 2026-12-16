FROM apache/airflow:2.10.5-python3.11
USER root
COPY requirements.txt /tmp/requirements.txt
RUN apt-get update && apt-get install -y git && apt-get clean && rm -rf /var/lib/apt/lists/*
USER airflow
RUN pip install --no-cache-dir -r /tmp/requirements.txt


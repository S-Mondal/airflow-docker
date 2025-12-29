FROM ${AIRFLOW_IMAGE_NAME:-apache/airflow:3.1.5}

COPY requirements.txt .
RUN pip3 install --no-cache-dir --user -r requirements.txt
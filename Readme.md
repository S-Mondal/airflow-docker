# Airflow with Docker and create python Dag with 3 tasks

## Steps:
Step 1: mkdir ./logs ./condig ./plugins ./data && echo -e "AIRFLOW_UID=$(id -u)" > .env (to create files and proper ownership)\
Step 2: docker compose up airflow-init (wait until `airflow-init-1 exited with code 0` comes up)\
Step 3: docker compose up -d\
Step 4: Browse `http://localhost:8080` and login with `airflow/airflow` and search for the dag name and trigger.

Enjoy!!
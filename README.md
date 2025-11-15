🚀 ETL Pipeline with Apache Airflow Using Docker

This project demonstrates how to build and orchestrate a complete ETL (Extract → Transform → Load) workflow using Apache Airflow, running inside a Dockerized environment.

The ETL pipeline processes IMDB movie data, performs data cleaning and filtering, generates final outputs, and sends an alert email with the processed file attached.

This is ideal for Data Engineering, ETL automation, and Airflow practice.




🚀 What This DAG Does

The DAG performs a daily automated ETL workflow consisting of:

1️⃣ Check File (BashOperator)

Uses shasum to verify that the input CSV exists and is readable.

2️⃣ Clean Data (PythonOperator)

Reads IMDB-Movie-Data.csv

Adds a process_date column

Fills missing values

Saves clean output: IMDB-Movie-Data_cleaned.csv

3️⃣ Filter Movies Released in 2016 (PythonOperator)

Reads cleaned dataset

Filters rows where Year == 2016

Saves output to the output/ folder

4️⃣ Send Email Notification (EmailOperator)

Sends an email with:

Subject: Daily Report Alert

Body message

Output file attached → IMDB-Movie-Data_2016.csv



📬 Email Configuration

SMTP settings are provided through environment variables in your Docker Compose file:

environment:
            - LOAD_EX=n
            - EXECUTOR=Local
            - AIRFLOW__SMTP__SMTP_HOST=smtp.gmail.com
            - AIRFLOW__SMTP__SMTP_USER=benstokes0721@gmail.com
            - AIRFLOW__SMTP__SMTP_PASSWORD=***************
            - AIRFLOW__SMTP__SMTP_PORT=587
            - AIRFLOW__SMTP__SMTP_MAIL_FROM=Airflow
            - AIRFLOW__SMTP__SMTP_STARTTLS=True
            - AIRFLOW__SMTP__SMTP_SSL=False
            - AIRFLOW__SMTP__SMTP_FROM_EMAIL=benstokes0721@gmail.com



This allows sending alert emails through Gmail.




DAG Flow
check_file
      ↓
pre_process_clean
      ↓
filter_2016
      ↓
send_email






PS C:\Users\voora> E:
PS E:\> cd .\docker-airflow-master\
PS E:\docker-airflow-master> docker-airflow-master>docker-compose -f ./docker-compose-LocalExecutor.yml 





after adding mount points 
(bash_command="shasum ~/input/IMDB_movies.csv",)
in local executer yaml file we need to (volumes:
            - ./dags:/usr/local/airflow/dags
            - ./input:/usr/local/airflow/input
            - ./output;/usr/local/airflow/output) we need to restart

PS C:\Users\voora> E:
PS E:\> cd .\docker-airflow-master\
PS E:\docker-airflow-master> docker-airflow-master>docker-compose -f ./docker-compose-LocalExecutor.yml down


✨ Summary

✔ Dockerized Apache Airflow (puckel/docker-airflow)
✔ Scheduled ETL DAG with daily runs
✔ BashOperator for file validation
✔ PythonOperator for data cleaning & filtering
✔ EmailOperator for sending report alerts
✔ Clean project structure with input/output folders
✔ Easy to run on any system with Docker


It is ideal for learning ETL pipelines, orchestration, and Airflow.
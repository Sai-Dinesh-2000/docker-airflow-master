from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.bash_operator import BashOperator
from airflow.operators.python_operator import PythonOperator
from clean import pre_process
from filter import filter_movies
from airflow.operators.email_operator import EmailOperator

#BshOperator to check if a file exists
#PythonOperator to read the file and print its contents
#email operator to send an email if the file does not exist



default_args = {
    "owner" : "airflow",
    "start_date" : datetime(2025, 11, 14)
}

with DAG(dag_id='test_dag', default_args=default_args, schedule_interval='@daily') as dag:
    #task1
    check_file = BashOperator(
        task_id='check_file',
        bash_command="shasum ~/input/IMDB-Movie-Data.csv",
        retries=2,
        retry_delay=timedelta(minutes=1)
    
    )



    #task2 cleaning the file
    pre_process_clean = PythonOperator(
        task_id='pre_process_clean',
        python_callable=pre_process
    )


    #task3 filtering the movies
    filter_2016 = PythonOperator(
        task_id='filter_2016',
        python_callable=filter_movies
    )

    #task4 send email 
    send_email = EmailOperator(
        task_id='send_email',
        to = 'madavivoora@gmail.com',
        subject = 'Daily report Alert',
        html_content = '<h3> The dinesh DAG has been executed successfully, THis is testing, creating alerts ',
        files = ['/usr/local/airflow/output/IMDB-Movie-Data_2016.csv'],
        cc = ['alekya.pegasian@gmail.com']
        )

    check_file >> pre_process_clean >> filter_2016 >> send_email
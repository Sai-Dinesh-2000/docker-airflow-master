import pandas as pd 
import datetime

def pre_process():
    print("before adding date column ")
    df = pd.read_csv('~/input/IMDB-Movie-Data.csv')
    df['process_date'] = datetime.datetime.today()
    df = df.fillna('n/a')

    df.to_csv('~/input/IMDB-Movie-Data_cleaned.csv')
    print("file is cleaned after adding date column ")
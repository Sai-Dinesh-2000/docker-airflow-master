import pandas as pd

def filter_movies():
    print("applying filter released in 2016")
    df = pd.read_csv('~/input/IMDB-Movie-Data_cleaned.csv')
    df = df[df['Year'] == 2016]
    df.to_csv('~/output/IMDB-Movie-Data_2016.csv')

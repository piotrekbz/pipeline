import sqlite3
import pandas as pd

def load(df):
    conn = sqlite3.connect()
    df.to_sql('transactions' , conn , if_exists='replace', index= False )
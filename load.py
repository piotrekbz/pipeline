import sqlite3
import pandas as pd

def load(df):
    conn = sqlite3.connect('data/ecommerce.db')
    df.to_sql('transactions' , conn , if_exists='replace', index= False )

    revenue_by_country = df.groupby('Country')['Revenue'].sum().reset_index()
    revenue_by_country.to_sql('revenue_by_country', conn, if_exists='replace', index=False)
    
    monthly_revenue = df.groupby('Month')['Revenue'].sum().reset_index()
    monthly_revenue.to_sql('monthly_revenue', conn, if_exists='replace', index=False)
    
    top_customers = df.groupby('CustomerID')['Revenue'].sum().reset_index()
    top_customers.to_sql('top_customers', conn, if_exists='replace', index=False)
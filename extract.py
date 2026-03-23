import pandas as pd

def extract(filepath):
    df = pd.read_csv(filepath , encoding='latin-1')
    return df
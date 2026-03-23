from extract import extract
from transform import transform
from load import load

def pipeline():
    df = extract('data/data.csv')
    df = transform(df)
    load(df)


if __name__ == '__main__':
    pipeline()

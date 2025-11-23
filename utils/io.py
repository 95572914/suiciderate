import pandas as pd

def load_data(path="data\world_suicide_rates.csv"):
    """
    Load dataset from CSV 
    """
    df = pd.read_csv(path)
    return df

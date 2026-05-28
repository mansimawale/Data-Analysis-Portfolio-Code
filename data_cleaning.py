import pandas as pd

def load_dataset(filepath):
    """
    Load CSV dataset
    """
    df = pd.read_csv(filepath)
    return df

def clean_data(df):
    """
    Basic data cleaning
    """
    
    # Remove duplicates
    df = df.drop_duplicates()

    # Fill missing numeric values
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns

    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    return df

def dataset_summary(df):
    """
    Display dataset summary
    """

    print("\nDATASET SHAPE")
    print(df.shape)

    print("\nCOLUMN NAMES")
    print(df.columns.tolist())

    print("\nMISSING VALUES")
    print(df.isnull().sum())

    print("\nSTATISTICAL SUMMARY")
    print(df.describe())

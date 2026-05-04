import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    df = pd.read_excel(path)

    # Clean nulls
    df.fillna("", inplace=True)

    return df
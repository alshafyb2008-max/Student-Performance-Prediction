import pandas as pd
from pathlib import Path

def read_data_set (file_path) :

 if not Path(file_path).exists():
        raise FileNotFoundError(f"File not found: {file_path}")

 df=pd.read_csv(file_path)
 return df

  
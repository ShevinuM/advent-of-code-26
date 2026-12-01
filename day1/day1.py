import pandas as pd 
print(pd.read_csv("./inp2.txt")['id'].value_counts().head(3).index.to_series().prod())

import pandas as pd 
print(pd.read_csv("./day1/inp2.txt")['id'].value_counts().head(3).index.to_series().prod())
print(pd.read_csv("./day1/inp2.txt")['id'].value_counts().tail(3).index.to_series().prod())


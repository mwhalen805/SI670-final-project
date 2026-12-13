import pandas as pd

bfile = "data\\upgrade0.parquet"
ufile = "data\\upgrade18.parquet"

bdf = pd.read_parquet(bfile)
udf = pd.read_parquet(ufile)

print(bdf.head())
print(udf.head())
import pandas as pd

df = pd.read_csv("orders.csv")
# print(df.dtypes)
print(df[df["OrderID"]==1003])
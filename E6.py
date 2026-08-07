import pandas as pd

df = pd.read_csv("/home/hunter/Downloads/Electrical Data/MOSFET_ID_VDS.csv")

print(df.columns)
print(df.shape)
print(df.describe())
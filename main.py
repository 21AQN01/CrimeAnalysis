import pandas as pd
import geopandas
from sympy import re
import folium
import cartopy
import sklearn

# Open communities.names to grab attributes from file
with open("data\\communities.names", "r") as f:
    col = f.read()

# Grab the names via regex
col_names = re.findall(r"^\s*\d+\.\s*([^:]+):",col,flags=re.MULTILINE)

print(col_names)

# df = pd.read_csv("data\\communities.data", header=None, na_values=['?'], sep=",")
# df.to_csv("data\\communities_output.csv", index=False)

# print(df.head())



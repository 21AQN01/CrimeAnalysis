
import pandas as pd
import re
from sklearn.model_selection import train_test_split

# open communities.names to grab attributes from file
with open("/data/communities.names", "r") as f:
    col = f.read()

# grab the names via regex
col_names = re.findall(r"@attribute\s+(\S+)\s+", col, flags=re.IGNORECASE)

# import the main data file and insert the names as headers
df = pd.read_csv(
    "/data/communities.data",
    header=None,
    names=col_names,
    na_values=['?'],
    sep=","
)

df.to_csv("/data/communities_output.csv", index=False)

# --data cleaning--

# dropping unnecessary columns
df = df.drop(columns=[
    "state",
    "county",
    "community",
    "communityname",
    "fold"
])

# separating to X (features) and y (target)
X = df.drop(columns=["ViolentCrimesPerPop"])
y = df["ViolentCrimesPerPop"]

# Creating training/testing split with 70/30 ratio
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# fill missing values with training median
X_train = X_train.fillna(X_train.median())
X_test = X_test.fillna(X_train.median())

# save training and testing datasets
X_train.to_csv("/data/X_train.csv", index=False)
X_test.to_csv("/data/X_test.csv", index=False)
y_train.to_csv("/data/y_train.csv", index=False)
y_test.to_csv("/data/y_test.csv", index=False)

print("Data preparation done.")

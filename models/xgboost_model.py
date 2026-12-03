from xgboost import XGBRegressor
import pandas as pd
import numpy as np

X_train = pd.read_csv("/data/X_train.csv")
X_test = pd.read_csv("/data/X_test.csv")
y_train = pd.read_csv("/data/y_train.csv").squeeze()
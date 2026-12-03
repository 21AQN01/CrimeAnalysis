import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

X_train = pd.read_csv("/data/X_train.csv")
X_test = pd.read_csv("/data/X_test.csv")
y_train = pd.read_csv("/data/y_train.csv").squeeze()

linReg = LinearRegression().fit(X_train, y_train)

y_pred = linReg.predict(X_test)



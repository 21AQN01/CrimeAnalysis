from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import numpy as np

X_train = pd.read_csv("/data/X_train.csv")
X_test = pd.read_csv("/data/X_test.csv")
y_train = pd.read_csv("/data/y_train.csv").squeeze()

#Chnage this is not RF funciton!!!!
rf = RandomForestRegressor(n_estimators=100, random_state=42).fit(X_train, y_train)

y_pred = rf.predict(X_test)

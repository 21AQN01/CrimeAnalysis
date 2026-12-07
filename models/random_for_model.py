from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import numpy as np
from sklearn import model_selection
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

X_train = pd.read_csv("/data/X_train.csv")
X_test = pd.read_csv("/data/X_test.csv")
y_train = pd.read_csv("/data/y_train.csv").squeeze()
y_test = pd.read_csv("/data/y_test.csv").squeeze()

# Random forest model
model = RandomForestRegressor(n_estimators=250, random_state=42)

# cross-validate 5-folds
cv = model_selection.cross_validate(model, X_train, y_train, cv=5, scoring=['r2', 'neg_root_mean_squared_error', 'neg_mean_absolute_error'], return_train_score=True)

# print scores, R^2, RMSE, and MAE for the cross-validation
print("Random Forest Scores:\n")
print("CV R2:", cv["test_r2"])
print("Average R2:", cv["test_r2"].mean())
print("Average RMSE:", -cv["test_neg_root_mean_squared_error"].mean())
print("Average MAE:", -cv["test_neg_mean_absolute_error"].mean())

# now fit the training data and predict on the test set
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# print scores, R^2, RMSE, and MAE for the test set
print("\nTest set scores:\n")
print("Test R2:", r2_score(y_test, y_pred))
print("Test RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))
print("Test MAE:", mean_absolute_error(y_test, y_pred))

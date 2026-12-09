# Regression model to predict beam deflection
# Needs deflection.csv in the same folder.

# import library
import pandas as pd

# import data
deflection = pd.read_csv('deflection.csv')

# view data
print(deflection.head())

# info of data
deflection.info()

# summary statistics
print(deflection.describe())

# check for missing value
print(deflection.isnull().sum())

# check for categories
print(deflection.nunique())

# columns name
print(deflection.columns)

# define y
y = deflection['deflection_mm']

# define X
# NOTE: as in the original notebook, X includes 'deflection_mm' (the target itself),
# so the model "sees" the answer. For a genuine prediction model, remove 'deflection_mm'
# from this list (and from new_set at the bottom).
X = deflection[['load_kN_per_m', 'span_m', 'E_MPa', 'I_mm4', 'deflection_mm']]

# split data
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=2529, train_size=0.7)

# verify shape
print(X_train.shape, X_test.shape, y_train.shape, y_test.shape)

# select model
from sklearn.linear_model import LinearRegression
model = LinearRegression()

# train model
model.fit(X_train, y_train)

# predict with model
y_predict = model.predict(X_test)

# model evaluation
from sklearn.metrics import mean_absolute_error, mean_absolute_percentage_error, mean_squared_error

# model MAE
print("MAE =", mean_absolute_error(y_test, y_predict))

# model MAPE
print("MAPE =", mean_absolute_percentage_error(y_test, y_predict))

# model MSE
print("MSE =", mean_squared_error(y_test, y_predict))

# future prediction
X_new = X.sample()
print(X_new)

# predict for X_new
print("Prediction for random sample =", model.predict(X_new))

# compare actual and predicted for one row
sample = X.iloc[[2]]
actual_deflection = y.iloc[2]

predicted_deflection = model.predict(sample)[0]

print("Actual Deflection =", actual_deflection)
print("Predicted Deflection =", round(predicted_deflection, 2))

# predict for a new set of values
new_set = pd.DataFrame([[10, 10, 10, 10, 10]], columns=X.columns)
pred = model.predict(new_set)

print("Predicted Deflection =", round(pred[0], 2), "mm")

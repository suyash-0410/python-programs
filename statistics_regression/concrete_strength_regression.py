# Regression model to predict cement (concrete) compressive strength
# Needs concrete1.csv in the same folder.

# import library
import pandas as pd

# import data
cement = pd.read_csv('concrete1.csv')
# remove stray spaces from column names (e.g. a trailing space on the strength column)
cement.columns = cement.columns.str.strip()

# info of data
cement.info()

# view data
print(cement.head())

# summary statistics
print(cement.describe())

# check for missing value
print(cement.isnull().sum())

# check for categories
print(cement.nunique())

# columns name
print(cement.columns)

# define y
y = cement['Concrete Compressive Strength(MPa, megapascals)']

# define X
X = cement[['Cement (kg in a m^3 mixture)', 'Water (kg in a m^3 mixture)',
            'Coarse Aggregate (kg in a m^3 mixture)', 'Fine Aggregate (kg in a m^3 mixture)']]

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
actual_strength = y.iloc[2]

predicted_strength = model.predict(sample)[0]

print("Actual Strength =", actual_strength)
print("Predicted Strength =", round(predicted_strength, 2))

# predict for a new mix
new_mix = pd.DataFrame([[420, 168, 1150, 800]], columns=X.columns)
pred = model.predict(new_mix)

print("Predicted Strength =", round(pred[0], 2), "MPa")

# save data to Excel (needs openpyxl)
cement.to_excel("concrete_data.xlsx", index=False)

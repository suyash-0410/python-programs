# Statistics and Regression Programs

These two Python programs are part of my Civil Engineering coursework on data analysis for construction materials. Concrete and aggregate tests produce numbers, and these programs help me summarise those numbers and see how the mix proportions affect strength.

The first program is a descriptive statistics exercise on a small set of specific gravity and strength values. The second is a regression model that predicts concrete compressive strength from the mix proportions. I wrote them to learn the methods and to check how the results behave, not as a replacement for proper lab analysis.

## Programs in this folder

| File | What it does | Typical use |
|---|---|---|
| `statistical_analysis.py` | Mean, standard deviation and mode for specific gravity and strength, plus two simple classification checks | Summarising a set of lab test results |
| `concrete_strength_regression.py` | Linear regression model for compressive strength using four mix ingredients, with error measures on a test set | Seeing how cement, water and aggregates relate to strength |

## 1. Statistical Analysis (`statistical_analysis.py`)

This program uses NumPy and SciPy. The data is typed directly into the code as two arrays, and it is meant to be replaced with lab results.

**Data used**

- Specific gravity: 2.60, 2.65, 2.62, 2.64, 2.63
- Compressive strength (MPa): 32, 35, 34, 33, 36

**Calculations**

The mean is the sum of the values divided by how many there are:

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$$

The standard deviation uses NumPy's default, which divides by n rather than n − 1. This treats the five values as the whole population, not a sample:

$$\sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(x_i - \bar{x})^2}$$

For the mode, the program calls SciPy's `stats.mode`.

**Results for the data above**

- Mean specific gravity: 2.628
- Standard deviation of specific gravity: 0.017
- Mean strength: 34.00 MPa
- Standard deviation of strength: 1.41

**Mode**

No strength value repeats in this data set, so there is no true mode. SciPy returns the smallest value, 32, and the program prints it in array form. Once real test data with repeated values is used, this line will give a meaningful result.

**Classification checks**

The program applies two simple rules of its own:

- If the mean specific gravity is 2.6 or more, the aggregate is labelled normal weight. Otherwise it is labelled lightweight.
- If the mean strength is 33 MPa or more, the cement is labelled "Good Strength". Otherwise it is labelled "Low Strength".

These thresholds are chosen in the code for the exercise. They are not taken from a code of practice, so do not use the labels as a quality decision on a real project.

**Limitations**

- The sample is only five values, which is too small to say much about the population.
- Population standard deviation is used, which gives a slightly smaller value than the sample version.
- The classification labels depend on the mean only and ignore the spread of the data.

## 2. Concrete Strength Regression (`concrete_strength_regression.py`)

This program builds a multiple linear regression model to predict concrete compressive strength from the mix proportions. It uses pandas for the data and scikit-learn for the model and error measures.

**Data needed**

The program reads a file called `concrete1.csv`, which must be in the same folder as the program. It uses these columns:

- Cement (kg in a m³ mixture)
- Water (kg in a m³ mixture)
- Coarse Aggregate (kg in a m³ mixture)
- Fine Aggregate (kg in a m³ mixture)
- Concrete Compressive Strength (MPa, megapascals), which is the value to predict

Column names are cleaned first by removing stray spaces, which avoids errors caused by a trailing space in the header.

**Steps the program follows**

1. Loads the data and prints its structure, summary statistics, missing values, and the number of unique values in each column.
2. Splits the data into a training set (70 percent) and a test set (30 percent). The split uses `random_state=2529`, so it gives the same split each time.
3. Fits a linear regression model to the training data. The model has the form:

$$\text{Strength} = b_0 + b_1 \cdot \text{Cement} + b_2 \cdot \text{Water} + b_3 \cdot \text{Coarse} + b_4 \cdot \text{Fine}$$

4. Predicts strength for the test set and compares the predictions with the actual values.
5. Prints three error measures:

- Mean absolute error (MAE): the average of the absolute differences between actual and predicted strength. It is in MPa.

$$MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i - \hat{y}_i|$$

- Mean squared error (MSE): the average of the squared differences. Large errors count more heavily.

$$MSE = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2$$

- Mean absolute percentage error (MAPE): the average absolute error as a fraction of the actual value.

$$MAPE = \frac{1}{n}\sum_{i=1}^{n}\left|\frac{y_i - \hat{y}_i}{y_i}\right|$$

6. Predicts strength for one randomly chosen row from the data. Because no seed is set, a different row is chosen each run.
7. Compares the actual and predicted strength for row number 3 (index 2).
8. Predicts strength for a new mix of 420 kg cement, 168 kg water, 1150 kg coarse aggregate and 800 kg fine aggregate.
9. Saves the cleaned data to `concrete_data.xlsx`.

**Limitations**

- The model is linear. The relationship between mix proportions and strength is often curved, especially for water-cement ratio, so a linear model may miss part of the pattern.
- The model does not use the water-cement ratio or the age of the concrete as inputs. Both strongly affect strength, so adding them would likely improve the model.
- The error figures depend on one random split. Changing `random_state` can change them noticeably.
- The new mix prediction is only as reliable as the range of mixes in the data. Predicting well outside that range is unreliable.
- The program does not print the coefficients or the R² value. These can be added to show how each ingredient contributes.

## Requirements

- Python 3.8 or newer
- `numpy` and `scipy` for `statistical_analysis.py`
- `pandas`, `scikit-learn` and `openpyxl` for `concrete_strength_regression.py`

Install them with:

```bash
pip install numpy scipy pandas scikit-learn openpyxl
```

## How to run

Open a terminal in this folder and run either program by name:

```bash
python statistical_analysis.py
```

```bash
python concrete_strength_regression.py
```

Before running the regression program, make sure `concrete1.csv` is in the same folder. Otherwise the program will stop with a file-not-found error.

## Checking the results

Compare the summary numbers with a hand calculation for the small data set in `statistical_analysis.py`. For the regression, check that the error measures are reasonable compared with the range of strength values in the data, and try a few different `random_state` values to see how stable the results are.

## Author

Suyash Waghchoure
B.E. Civil Engineering, JIT Nashik (Savitribai Phule Pune University)

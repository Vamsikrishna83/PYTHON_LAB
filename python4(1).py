import pandas as pd

# i) Create and display a one-dimensional array-like object (Series)
data = [10, 20, 30, 40, 50]
series = pd.Series(data)
print("Pandas Series:")
print(series)

# ii) Convert Series to Python list and check type
python_list = series.tolist()
print("\nSeries converted to list:", python_list)
print("Type:", type(python_list))

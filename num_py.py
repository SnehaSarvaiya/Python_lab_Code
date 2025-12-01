import numpy as np
import pandas as pd

# 1. Create a 2D NumPy array
arr = np.array([
    [10, 20, 30],
    [5, 15, 25],
    [8, 18, 28]
])

print("Array:\n", arr)

# 2. Row-wise and column-wise sums
row_sums = arr.sum(axis=1)      # sum for each row [web:289][web:292]
col_sums = arr.sum(axis=0)      # sum for each column

print("Row-wise sums:", row_sums)
print("Column-wise sums:", col_sums)

# 3. Convert to Pandas DataFrame
df = pd.DataFrame(arr, columns=["A", "B", "C"])   # headers optional [web:290][web:293]
print("\nDataFrame:\n", df)

# 4. Normalization (min-max scaling column-wise)
df_norm = (df - df.min()) / (df.max() - df.min())   # values scaled to [0,1] per column [web:291][web:294]
print("\nNormalized DataFrame:\n", df_norm)

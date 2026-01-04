import numpy as np
arr = np.array([1,2,3,np.nan,4,np.nan, 5])
print(np.isnan(arr))

#replacing nan values
cleaned_arr = np.nan_to_num(arr, nan=100)
print(cleaned_arr)


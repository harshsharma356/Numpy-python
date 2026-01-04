import numpy as np
#1d
arr_1d = np.array([1,2,3,4,5,6])
new_arr1d = np.delete(arr_1d,0)
print(arr_1d)
print(new_arr1d)
#2d
arr_2d = np.array([[1,2,3],[4,5,6]])
new_arr2d = np.delete(arr_2d, 0 , axis=0)
print(arr_2d)
print(new_arr2d)

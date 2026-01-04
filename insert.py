import numpy as np
#inserting in 1d
arr_1d = np.array([1,2,3,4,5,6])
new_arr_1d = np.insert(arr_1d,2, 100)
print(arr_1d)
print(new_arr_1d)

#insetim=ng in 2d
arr_2d = np.array([[1,2,3],[4,5,6]])
new_arr_2d_0 = np.insert(arr_2d, 1, [5,6,7],axis=0)
new_arr_2d_1 = np.insert(arr_2d, 1, [5,6],axis=1)
print(arr_2d)
print(new_arr_2d_0)
print(new_arr_2d_1)

import numpy as np
#1d array
arr_1d = np.array([10,20,30,40,50])
print(arr_1d)
#2d array
arr_2d = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])
print(arr_2d)


#multi-dimensional array


#arrays wiht 0s
zeros = np.zeros((3,3))
print(zeros)


#arrays with 1s
ones = np.ones((2,2))
print(ones)


#filled arrays
filled = np.full((2,2),7)
print(filled)

#arange funciton
aranged_arr = np.arange(1,10,2)
print(aranged_arr)

#creating identity matrix
identity = np.eye(3)
print(identity)
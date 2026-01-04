import numpy as np

price = np.array([100,200,300])
print(price)
#single value
final_price = price - (price*0.1)
print(final_price)

#2d 
matrix = np.array([[1,2,3],[4,5,6]])
vector = np.array([10,20,30])

result = matrix+vector
print(result)

#error
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([10,20])

result_error =arr1+arr2
price(result_error)
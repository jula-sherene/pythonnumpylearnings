import numpy as np

#  arr = np.array([[[1, 3, 5], 
#               [2, 4, 6]],
#              [[5, 6, 7],
#            [4, 3, 5]]])
# The result includes the start index, but excludes the end index.
arr = np.array([1, 2, 3, 4, 5, 6, 7])
#print(arr[1:5]) 
#print(arr[4:]) #Slice elements from index 4 to the end of the array:

#print(arr[:4]) #Slice elements from the beginning to index 4 (not included)
#print(arr[-3:-1]) #Use the minus operator to refer to an index from the end:
#print(arr[1:5:2]) #Return every other element from index 1 to index 5, Start:Stop:Step
#start = 1 → begin at index 1 (value 2)
#stop = 5 → stop before index 5 (value 6)
#step = 2 → every 2nd element
#arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
#print(arr[::2])

#print(arr[1, 1:4]) #From the second element, slice elements from index 1 to index 4 (not included)

#arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], dtype='S')
#arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], dtype='i4')
#arr = np.array(['apple', 'banana', 'cherry'])

#arr = np.array([1.1, 2.1, 3.1])

#newarr = arr.astype(int)

#print(newarr)
#print(newarr.dtype)

#arr = np.array([1, 0, 3])

#newarr = arr.astype(bool)

#print(newarr)
#print(newarr.dtype)

#Copy: Make a view, change the original array, and display both arrays:

# arr = np.array([1, 2, 3, 4, 5])
# x = arr.copy() #copy's the original array 
# arr[0] = 42 #change the value, it doesn't affect the original array
# print(arr)
# print(x)

# #View: The view SHOULD be affected by the changes made to the original array.
# arr = np.array([1, 2, 3, 4, 5])
# x = arr.view() #copy's the original array 
# arr[0] = 42 #changes the value and it affects the original array
# print(arr)
# print(x)

# arr = np.array([1, 2, 3, 4, 5])
# x = arr.copy() 
# y = arr.view()

# print(x.base)
# print(y.base)

#Print the shape of a 2-D array:
# arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
# print(arr.shape)

# arr = np.array([1, 2, 3, 4, 5], ndmin=6)
# print(arr)
# print(arr.shape)

#Convert the following 1-D array with 12 elements into a 2-D array.
#The outermost dimension will have 4 arrays, each with 3 elements:
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
# newarr = arr.reshape(4, 3)
# print(newarr)

newarr = arr.reshape(2, 3, 2)
print(newarr)


import numpy as np

a = [1,2,3]
print("Print python list:", a) #O/P: [1, 2, 3]
print(type(a)) #O/P: <class 'list'>
b = np.array(a)
print("Print NumPy array:", b) #O/P: [1 2 3]
print(type(b)) #O/P: <class 'numpy.ndarray'>

# Square a array
# Square using Python list
squared_list=[i**2 for i in a]
print("squared_list using Python list:", squared_list) #O/P: [1, 4, 9]

# Square using NumPy array
squared_array = b**2
print("squared_array using NumPy array:", squared_array) #O/P: [1 4 9]



#Find time taken during excution
l = range(1000000)
# %timeit [i**2 for i in l]  # ~300 ms

l_np = np.array(range(1000000))
# %timeit l_np**2            # ~900 µs


# DIMENSIONS:

a = np.array([[1,2,3,5], 
              [4,5,6,8], 
              [7,8,9,155]])
print("Dimensions of a:", a.ndim) #O/P: 2
print("Shape of a:", a.shape) #O/P: (3, 4) -> 3 rows and 4 columns
print("Size of a:", a.size) #O/P: 12 -> Total number of elements in the array (3 rows * 4 columns = 12)

b = np.array([[1,2,3], 
              [4,5,6]])
print("Dimensions of b:", b.ndim) #O/P: 2
print("Shape of b:", b.shape) #O/P: (2, 3) -> 2 rows and 3 columns
print("Size of b:", b.size) #O/P: 6 -> Total number of elements in the array (2 rows * 3 columns = 6)

c = np.array([[[1,2,3]]])
print("Dimensions of c:", c.ndim) #O/P: 3
print("Shape of c:", c.shape) #O/P: (1, 1, 3) -> 1 block, 1 row and 3 columns
print("Size of c:", c.size) #O/P: 3 -> Total number of elements in the array (1 block * 1 row * 3 columns = 3)

e = np.array([[1,2,3]])
print("Dimensions of e:", e.ndim) #O/P: 2
print("Shape of e:", e.shape) #O/P: (1, 3) -> 1 row and 3 columns
print("Size of e:", e.size) #O/P: 3 -> Total number of elements in the array (1 row * 3 columns = 3)

d = np.array([1,2,3])
print("Dimensions of d:", d.ndim) #O/P: 1 -> 1D array (1 row and 3 columns) -> [1, 2, 3]
print("Shape of d:", d.shape) #O/P: (3,) -> 3 elements in a single dimension (1D array)
print("Size of d:", d.size) #O/P: 3 -> Total number of elements in the array (3 elements in a single dimension = 3)


# For 3D

a = np.array([
    [[1,2,3,44], [4,5,6,77], [7,8,9,155]],
    [[10,11,12,13], [13,14,15,16], [16,17,18,19]],
    [[19,20,21,22], [22,23,24,25], [25,26,27,28]]
])

print("3 Dimensions of a:", a.ndim) #O/P: 3
print("3 Shape of a:", a.shape) #O/P: (3, 3, 4) -> 3 blocks, 3 rows and 4 columns
print("3 Size of a:", a.size) #O/P: 36 -> Total number of elements in the array (3 blocks * 3 rows * 4 columns = 36)


#Arrange
print("-----------------Arrange-----------------")
a = np.arange(-5,9,0.5)
print("Arrange 1D array:", a) #O/P: [-5.  -4.5 -4.  -3.5 -3.  -2.5 -2.  -1.5 -1.  -0.5  0.   0.5  1.   1.5 2.   2.5  3.   3.5  4.   4.5  5.   5.5  6.   6.5 7.   7.5 8. 8.5]

# Dtype and astype
a = np.array([1,2,3,4,5])
print("Dtype of a:", a.dtype) #O/P: int64 (or int32 depending on the system) -> The data type of the elements in the array is integer (int)
b = a.astype(float)
print("Astype of b:", b.dtype) #O/P: float64 -> The data type of the elements in the array is now float (float64)
c=np.array(a, dtype=float)
print("Dtype of c:", c.dtype) #O/P: float64 -> The data type of the elements in the array is now float (float64)
print("Dtype of a:", a.dtype) #O/P: int64 (or int32 depending on the system) -> The data type of the elements in the original array a remains unchanged as integer (int)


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


#Arange
print("-----------------Arange-----------------")
a= np.arange(0,10,2)
print("Arange 1D array:", a) #O/P: [0 2 4 6 8] -> A 1D array containing even numbers from 0 to 9 (0, 2, 4, 6, 8)

a = np.arange(0,6,0.5)
print("Arange 1D array with float step:", a) #O/P: [0.  0.5 1.  1.5 2.  2.5 3.  3.5 4.  4.5 5.  5.5] -> A 1D array containing numbers from 0 to just before 6 with a step of 0.5 (0, 0.5, 1, ..., 5.5)

a = np.arange(10,2,-1)
print("Arange 1D array with negative step:", a) #O/P: [10 9 8 7 6 5 4 3 2] -> A 1D array containing numbers from 10 to just before 2 with a step of -1 (10, 9, 8, ..., 2)   

#reshape
print("-----------------Reshape-----------------")
a = np.arange(12).reshape(3,4)
print("Reshaped array a:", a) #O/P: [[ 0  1  2  3]
                            #     [ 4  5  6  7]
                            #     [ 8  9 10 11]] -> A 2D array with 3 rows and 4 columns, containing numbers from 0 to 11 arranged in row-major order (first filling rows, then columns)    

print("Find dimensions of a:", a.ndim) #O/P: 2 -> The array a has 2 dimensions (it is a 2D array)

#Type conversion
print("-----------------Type conversion-----------------")
a = np.array([1,2,3,4,5], dtype=float)
print("Array a with float dtype:", a) #O/P: [1. 2. 3. 4. 5.] -> A 1D array containing the numbers from 1 to 5, but now they are represented as floating-point numbers (1.0, 2.0, ..., 5.0)
#Find the type of the elements in the array a
print("Dtype of a:", a.dtype) #O/P: float64

a = np.array([1,2,3,4,5, True], dtype=int)
print("Array a with int dtype:", a) #O/P: [1 2 3 4 5 1] -> A 1D array containing the numbers from 1 to 5 and the boolean value True, which is converted to 1 when the data type is set to integer (int)
print("Dtype of a:", a.dtype) #O/P: int64 (or int   32 depending on the system) -> The data type of the elements in the array a is integer (int)

a= np.array([1,2,3,4,5], dtype=bool)
print("Array a with bool dtype:", a) #O/P: [ True  True  True  True  True] -> A 1D array containing the numbers from 1 to 5, but now they are represented as boolean values (True) because any non-zero integer is considered True in boolean context
print("Dtype of a:", a.dtype) #O/P: bool -> The data type of the elements in the array a is boolean (bool)

a = np.array([1,2,3,4,5, "KP"]) # Auto conversion to string dtype
print("Array a with str dtype:", a) #O/P: ['1' '2   '3' '4' '5'] -> A 1D array containing the numbers from 1 to 5, but now they are represented as strings ('1', '2', ..., '5') because the data type is set to string (str)
print("Dtype of a:", a.dtype) #O/P: <U2 -> The data type of the elements in the array a is Unicode string of length 2 (<U2), which means each element is a two-character string (in this case, the strings '1', '2', ..., '5' and 'KP')

#Auto conversion works in the order of boolean -> integer -> float -> complex -> string. If there is a mix of these types in the array, NumPy will convert them to the type that can accommodate all values without loss of information, following this hierarchy. 

#Use of dtype and astype
#dtype - create new array with speciic type
a = np.array([1,2,3,4,5], dtype=float)
print("Array a with float dtype:", a) #O/P: [1. 2. 3. 4. 5.] -> A 1D array containing the numbers from 1 to 5, but now they are represented as floating-point numbers (1.0, 2.0, ..., 5.0)
print("Dtype of a:", a.dtype) #O/P: float64 -> The data

#astype - convert existing array to specific type
a = np.array([1,2,3,4,5])
b = a.astype(str)
print("Array b with str dtype:", b) #O/P: ['1' '2' '3' '4' '5'] -> A 1D array containing the numbers from 1 to 5, but now they are represented as strings ('1', '2', ..., '5') because the astype method is used to convert the data type of the existing array a to string (str)
print("Dtype of b:", b.dtype) #O/P: <U2 -> The data type of the elements in the array b is Unicode string of length 2 (<U2) after using astype to convert from integer to string

#Indexing
print("-----------------Indexing-----------------")
a = np.array([1,2,3,4,5])
print("Element at index 0:", a[0]) #O/P: 1 -> The element at index 0 of the array a is 1
print("Element at index 2:", a[2]) #O/P: 3 -> The element at index 2 of the array a is 3
print("Element at index -1:", a[-1]) #O/P: 5 -> The element at index -1 of the array a is 5
print("Print multiple elements using indexing:", a[[2,4]]) #O/P: [3 5] -> A 1D array containing the elements at indices 2 and 4 of the array a, which are 3 and 5 respectively  

#Slicing
print("-----------------Slicing-----------------")
#Extract portion of array by specifying range of indices
#Syntax: array[start:stop:step]
a = np.array([1,2,3,4,5])
print("Slice from index 1 to 3:", a[1:4]) #O/P: [2 3 4] -> A 1D array containing the elements from index 1 to index 3 (inclusive) of the array a, which are 2, 3, and 4 respectively
print("Slice from index 0 to 4 with step 2:", a[0:5:2]) #O/P: [1 3 5] -> A 1D array containing the elements from index 0 to index 4 (inclusive) of the array a, with a step of 2, which are 1, 3, and 5 respectively
print("Slice from index 1 to end:", a[1:]) #O/P: [2 3 4 5] -> A 1D array containing the elements from index 1 to the end of the array a, which are 2, 3, 4, and 5 respectively
print("Slice from start to index 3:", a[:4]) #O/P: [1 2 3 4] -> A 1D array containing the elements from the start of the array a to index 3 (inclusive), which are 1, 2, 3, and 4 respectively
print("Slice with negative indices:", a[-4:-1]) #O/P: [2 3 4] -> A 1D array containing the elements from index -4 to index -2 (inclusive) of the array a, which are 2, 3, and 4 respectively
print("Slice with negative step:", a[4:0:-1]) #O/P: [5 4 3 2] -> A 1D array containing the elements from index 4 to index 1 (inclusive) of the array a, in reverse order due to the negative step, which are 5, 4, 3, and 2 respectively
print("Slice with reverse step:", a[::-1]) #O/P: [5 4 3 2 1] -> A 1D array containing all the elements of the array a in reverse order, starting from the last element (index -1) to the first element (index 0) due to the negative step, which are 5, 4, 3, 2, and 1 respectively    
print("Slice with negative indices:", a[-1:-3:-1]) #O/P: [5 4] -> A 1D array containing the elements from index -1 to index -3 (inclusive) of the array a, in reverse order due to the negative step, which are 5 and 4 respectively
print("Slice with negative indices return empty array :", a[-1:-4]) #O/P: [] -> An empty array is returned because the slice a[-1:-4] is trying to access elements from index -1 to index -4 (inclusive) in forward order, but since index -4 comes before index -1 in the array, it results in an empty slice. 


#Reshaping
print("-----------------Reshaping-----------------")
a = np.arange(12).reshape(3,4)
print("Original array a:", a) #O/P: [[ 0  1  2  3]
                            #     [ 4  5  6  7]
                            #     [ 8  9 10 11]] -> A 2D array with 3 rows and 4 columns, containing numbers from 0 to 11 arranged in row-major order (first filling rows, then columns)
print("Reshaped array a to 4x3:", a.reshape(4,3)) #O/P: [[ 0  1  2]
                                                #     [ 3  4  5]
                                                #     [ 6  7  8]
                                                #     [ 9 10 11]] -> A reshaped version of the original array a, now with 4 rows and 3 columns, containing the same numbers from 0 to 11 arranged in row-major order (first filling rows, then columns)


#Rounding
# Round elements of array to specified number of decimals
print("-----------------Rounding-----------------")
a = np.array([1.23456789, 2.3456789, 3.456789])
print("Original array a:", a) #O/P: [1.23456789 2.3456789  3.456789  ] -> A 1D array containing the original floating-point numbers with high precision
print("Rounded array a to 2 decimals:", np.round(a, 2)) #O/P: [1.23 2.35 3.46] -> A 1D array containing the elements of the original array a rounded to 2 decimal places, which are 1.23, 2.35, and 3.46 respectively   


#Conditions
print("-----------------Conditions-----------------")
a = np.array([1,2,3,4,5])
print("Elements greater than 3:", a[a > 3]) #O/P: [4 5] -> A 1D array containing the elements of the original array a that are greater than 3, which are 4 and 5 respectively
print("Elements less than or equal to 3:", a[a <= 3]) #O/P: [1 2 3] -> A 1D array containing the elements of the original array a that are less than or equal to 3, which are 1, 2, and 3 respectively
print("Elements equal to 2 or 4:", a[(a == 2) | (a == 4)]) #O/P: [2 4] -> A 1D array containing the elements of the original array a that are equal to 2 or 4, which are 2 and 4 respectively
print("Elements not equal to 3:", a[a != 3]) #O/P: [1 2 4 5] -> A 1D array containing the elements of the original array a that are not equal to 3, which are 1, 2, 4, and 5 respectively
print("Elements less than 4:", a < 4) #O/P: [ True  True  True False False] 
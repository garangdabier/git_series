#This is a new file and my first commit
import numpy as np

# 1. Define a 3x3 invertible matrix
A = np.array([
    [1, 2, 3],
    [0, 1, 4],
    [5, 6, 0]
])

# 2. Calculate the matrix inverse
A_inverse = np.linalg.inv(A)

print("Original Matrix A:\n", A)
print("\nInverted Matrix (A^-1):\n", A_inverse)



print("Hello World")

#This is a new change
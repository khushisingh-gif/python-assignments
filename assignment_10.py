# Assignment 10: Create a matrix and perform different operations
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("Addition (A + B):\n", A + B)
print("Subtraction (A - B):\n", A - B)
print("Element-wise multiplication (A * B):\n", A * B)
print("Matrix multiplication (A @ B):\n", np.dot(A, B))
print("Transpose of A:\n", A.T)
print("Determinant of A:", round(np.linalg.det(A), 2))
print("Inverse of A:\n", np.linalg.inv(A))

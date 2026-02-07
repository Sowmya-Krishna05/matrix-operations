import numpy as np

def add(A, B):
    return A + B

def subtract(A, B):
    return A - B

def multiply(A, B):
    return np.dot(A, B)

def transpose(A):
    return A.T

def determinant(A):
    if A.shape[0] != A.shape[1]:
        raise ValueError("Determinant requires a square matrix")
    return np.linalg.det(A)

def inverse(A):
    if A.shape[0] != A.shape[1]:
        raise ValueError("Inverse requires a square matrix")
    return np.linalg.inv(A)

def eigen(A):
    if A.shape[0] != A.shape[1]:
        raise ValueError("Eigenvalues require a square matrix")
    values, vectors = np.linalg.eig(A)
    return values, vectors

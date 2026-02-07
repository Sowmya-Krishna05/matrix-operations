import numpy as np

def save_matrix(matrix, filename):
    np.savetxt(filename, matrix, delimiter=",")

def load_matrix(filename):
    return np.loadtxt(filename, delimiter=",")

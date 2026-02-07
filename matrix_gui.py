import tkinter as tk
from tkinter import messagebox, filedialog
import numpy as np
from matrix_core import *
from file_handler import *

def parse_matrix(text):
    return np.array([list(map(float, row.split())) for row in text.strip().split("\n")])

def show_result(result):
    output.delete("1.0", tk.END)
    output.insert(tk.END, result)

def perform(operation):
    try:
        A = parse_matrix(inputA.get("1.0", tk.END))
        if operation in ["add", "sub", "mul"]:
            B = parse_matrix(inputB.get("1.0", tk.END))

        if operation == "add":
            res = add(A, B)
        elif operation == "sub":
            res = subtract(A, B)
        elif operation == "mul":
            res = multiply(A, B)
        elif operation == "trans":
            res = transpose(A)
        elif operation == "det":
            res = determinant(A)
        elif operation == "inv":
            res = inverse(A)
        elif operation == "eig":
            vals, vecs = eigen(A)
            res = f"Eigenvalues:\n{vals}\n\nEigenvectors:\n{vecs}"

        show_result(res)

    except Exception as e:
        messagebox.showerror("Error", str(e))

app = tk.Tk()
app.title("Matrix Operations Tool")

tk.Label(app, text="Matrix A").grid(row=0, column=0)
tk.Label(app, text="Matrix B").grid(row=0, column=1)

inputA = tk.Text(app, height=8, width=25)
inputB = tk.Text(app, height=8, width=25)
inputA.grid(row=1, column=0)
inputB.grid(row=1, column=1)

buttons = [
    ("Add", "add"), ("Subtract", "sub"), ("Multiply", "mul"),
    ("Transpose", "trans"), ("Determinant", "det"),
    ("Inverse", "inv"), ("Eigen", "eig")
]

for i, (name, op) in enumerate(buttons):
    tk.Button(app, text=name, width=15, command=lambda o=op: perform(o)).grid(row=2+i//3, column=i%3)

output = tk.Text(app, height=10, width=55)
output.grid(row=5, column=0, columnspan=3)

app.mainloop()

import streamlit as st
import numpy as np
from matrix_core import *

st.title("🔢 Matrix Operations Tool")

def parse(text):
    return np.array([list(map(float, r.split())) for r in text.strip().split("\n")])

A_text = st.text_area("Matrix A (row-wise)")
B_text = st.text_area("Matrix B (if required)")

operation = st.selectbox(
    "Choose Operation",
    ["Add", "Subtract", "Multiply", "Transpose", "Determinant", "Inverse", "Eigenvalues"]
)

if st.button("Compute"):
    try:
        A = parse(A_text)

        if operation in ["Add", "Subtract", "Multiply"]:
            B = parse(B_text)

        if operation == "Add":
            res = add(A, B)
        elif operation == "Subtract":
            res = subtract(A, B)
        elif operation == "Multiply":
            res = multiply(A, B)
        elif operation == "Transpose":
            res = transpose(A)
        elif operation == "Determinant":
            res = determinant(A)
        elif operation == "Inverse":
            res = inverse(A)
        elif operation == "Eigenvalues":
            vals, vecs = eigen(A)
            st.write("Eigenvalues:", vals)
            st.write("Eigenvectors:", vecs)
            st.stop()

        st.success("Result")
        st.write(res)

    except Exception as e:
        st.error(str(e))

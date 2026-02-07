import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for Matrix {name}: "))
    cols = int(input(f"Enter number of columns for Matrix {name}: "))

    print(f"Enter elements for Matrix {name} row-wise:")
    elements = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        if len(row) != cols:
            raise ValueError("Incorrect number of elements")
        elements.append(row)

    return np.array(elements)

def display_matrix(matrix, title="Result"):
    print(f"\n{title}:")
    print("-" * 30)
    print(matrix)
    print("-" * 30)

def matrix_operations():
    while True:
        print("\n🔹 MATRIX OPERATIONS MENU 🔹")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Transpose")
        print("5. Determinant")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        try:
            if choice == '1':
                A = input_matrix("A")
                B = input_matrix("B")
                display_matrix(A + B, "A + B")

            elif choice == '2':
                A = input_matrix("A")
                B = input_matrix("B")
                display_matrix(A - B, "A - B")

            elif choice == '3':
                A = input_matrix("A")
                B = input_matrix("B")
                display_matrix(np.dot(A, B), "A × B")

            elif choice == '4':
                A = input_matrix("A")
                display_matrix(A.T, "Transpose of A")

            elif choice == '5':
                A = input_matrix("A")
                if A.shape[0] != A.shape[1]:
                    print("❌ Determinant requires a square matrix")
                else:
                    print(f"\nDeterminant: {np.linalg.det(A):.2f}")

            elif choice == '6':
                print("👋 Exiting Matrix Tool. Goodbye!")
                break

            else:
                print("❌ Invalid choice. Try again.")

        except Exception as e:
            print(f"⚠️ Error: {e}")

if __name__ == "__main__":
    matrix_operations()

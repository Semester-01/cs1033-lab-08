# Exercise L8.E2 - Matrix Inverse via Minor, Cofactor, Adjoint, and Determinant
import sys
from pathlib import Path


def read_matrices(filename):
    """Read square matrices from matrix_data.txt."""
    with open(filename, "r", encoding="utf-8") as infile:
        lines = [line.strip() for line in infile if line.strip()]

    count = int(lines[0])
    matrices = []
    pos = 1
    for _ in range(count):
        n = int(lines[pos])
        pos += 1
        matrix = []
        for _ in range(n):
            row = [float(x.strip()) for x in lines[pos].split(",")]
            matrix.append(row)
            pos += 1
        matrices.append(matrix)
    return matrices


def get_minor(matrix, row_idx, col_idx):
    """Return the (row_idx, col_idx) minor submatrix."""
    return [
        [matrix[r][c] for c in range(len(matrix)) if c != col_idx]
        for r in range(len(matrix))
        if r != row_idx
    ]


def compute_determinant(matrix):
    """Compute determinant (direct for small matrices, Gaussian elimination for larger n)."""
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    # Partial-pivoting Gaussian elimination keeps runtime fast even for n = 10
    mat = [row[:] for row in matrix]
    det = 1.0
    for i in range(n):
        pivot_row = max(range(i, n), key=lambda r: abs(mat[r][i]))
        if abs(mat[pivot_row][i]) < 1e-12:
            return 0.0
        if pivot_row != i:
            mat[i], mat[pivot_row] = mat[pivot_row], mat[i]
            det = -det
        pivot = mat[i][i]
        det *= pivot
        for r in range(i + 1, n):
            factor = mat[r][i] / pivot
            for c in range(i, n):
                mat[r][c] -= factor * mat[i][c]
    return det


def compute_transpose(matrix):
    """Return the transpose of a square matrix."""
    n = len(matrix)
    return [[matrix[r][c] for r in range(n)] for c in range(n)]


def compute_inverse(matrix):
    """Compute inverse matrix using A^-1 = (1 / det(A)) * Adj(A)."""
    n = len(matrix)
    det = compute_determinant(matrix)
    if abs(det) < 1e-12:
        raise ValueError("Matrix is singular and cannot be inverted")

    if n == 2:
        a, b = matrix[0]
        c, d = matrix[1]
        inv = [[d / det, -b / det], [-c / det, a / det]]
    else:
        cofactors = []
        for r in range(n):
            cof_row = []
            for c in range(n):
                minor = get_minor(matrix, r, c)
                sign = -1.0 if (r + c) % 2 else 1.0
                cof_row.append(sign * compute_determinant(minor))
            cofactors.append(cof_row)
        adjoint = compute_transpose(cofactors)
        inv = [[adjoint[r][c] / det for c in range(n)] for r in range(n)]

    # Avoid printing -0.00
    return [[0.0 if abs(v) < 1e-12 else v for v in row] for row in inv]


def display_inverses(inverses):
    """Print each inverse matrix with field width 7 and 2 decimal places."""
    for idx, inv in enumerate(inverses, start=1):
        print(f"Inverse of Matrix {idx}:")
        for row in inv:
            print("".join(f"{elem:7.2f}" for elem in row))


def main():
    default_file = Path(__file__).resolve().parent.parent / "data" / "matrix_data.txt"
    filepath = Path(sys.argv[1]) if len(sys.argv) >= 2 else default_file
    matrices = read_matrices(filepath)
    inverses = [compute_inverse(m) for m in matrices]
    display_inverses(inverses)


if __name__ == "__main__":
    main()

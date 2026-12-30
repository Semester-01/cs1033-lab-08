# Lab 08 - Circuits and Matrices

CS1033 Programming Fundamentals  
Department of Computer Science and Engineering, University of Moratuwa

## Overview

Two evaluated exercises applying modular Python functions to AC circuit analysis and linear algebra:

1. **L8.E1** - Series & parallel R-L-C circuit analyser (`src/rlc_circuit.py`)
2. **L8.E2** - $n \times n$ matrix inversion via minors, cofactors, adjoint, and determinant (`src/matrix_inverse.py`)

## Repository Layout

```text
.
├── data/
│   ├── input.txt        # L8.E1 sample RLC circuits
│   ├── result.txt       # L8.E1 computed output
│   └── matrix_data.txt  # L8.E2 sample invertible matrices
├── src/
│   ├── rlc_circuit.py
│   └── matrix_inverse.py
└── README.md
```

---

## Exercise L8.E1 - R-L-C Circuit Analysis

Implements `analyseSeriesCircuit(R, L, C, V, f)` and `analyseParallelCircuit(R, L, C, V, f)` converting inductance from mH to H and capacitance from $\mu\text{F}$ to F, returning $(Z_L, Z_C, Z_{\text{total}}, I, \phi^\circ)$ rounded to 1 decimal place and writing them to `result.txt`.

```mermaid
flowchart TD
    A([Start]) --> B[/Read input file path and open file/]
    B --> C{More circuit lines?}
    C -- No --> H[/Write all results to result.txt/]
    H --> Z([Stop])
    C -- Yes --> D["Parse Type, R, L_mH, C_uF, V, f"]
    D --> E{"Type == 'series'?"}
    E -- Yes --> F["analyseSeriesCircuit(R, L, C, V, f)<br/>Compute ZL, ZC, Ztotal, I, phi(deg)"]
    E -- No --> G["analyseParallelCircuit(R, L, C, V, f)<br/>Compute ZL, ZC, Ztotal, I, phi(deg)"]
    F --> I["Format values to 1 decimal place"]
    G --> I
    I --> C
```

### Sample Output (`data/result.txt`)

```text
47.1 31.8 19.4 5.1 51.9
53.5 16.6 24.0 10.0 -88.6
12.6 318.3 12.7 4.0 75.3
```

---

## Exercise L8.E2 - Matrix Inverse

Reads $n \times n$ invertible matrices ($2 \le n \le 10$) from `matrix_data.txt` and computes $A^{-1} = \frac{1}{|A|}\operatorname{Adj}(A)$ using six dedicated functions (`read_matrices`, `get_minor`, `compute_determinant`, `compute_transpose`, `compute_inverse`, `display_inverses`). Determinants use partial-pivoting Gaussian elimination so $n = 10$ completes in milliseconds without exponential recursion.

```mermaid
flowchart TD
    A([Start]) --> B["matrices = read_matrices('matrix_data.txt')"]
    B --> C{Next matrix A?}
    C -- No --> G["display_inverses(inverses)"]
    G --> Z([Stop])
    C -- Yes --> D["det = compute_determinant(A)"]
    D --> E["For each cell (r, c):<br/>minor = get_minor(A, r, c)<br/>cofactor[r][c] = (-1)^(r+c) * compute_determinant(minor)"]
    E --> F["adjoint = compute_transpose(cofactors)<br/>inverse = adjoint / det"]
    F --> C
```

### Sample Output (`data/matrix_data.txt`)

```text
Inverse of Matrix 1:
  -5.00   2.00
   3.00  -1.00
Inverse of Matrix 2:
  -0.50   0.50   0.00
   0.50   0.00  -0.50
   0.50  -0.50   1.00
```

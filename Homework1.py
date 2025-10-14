# Ex 1

def load_system(path):
    A = []
    B = []

    with open(path, "r") as f:
        lines = []
        for line in f:
            s = line.strip()
            if s:
                lines.append(s)

    for line in lines:
        left, right = line.split("=")
        b = float(right.strip())

        tokens = left.strip().split()
        x = y = z = 0.0
        sign = 1.0

        for tok in tokens:
            if tok == "+":
                sign = 1.0
                continue
            if tok == "-":
                sign = -1.0
                continue

            def coef_of(term: str, var: str) -> float:
                s = term.replace(var, "")
                if s in ("", "+"): return 1.0
                if s == "-":       return -1.0
                return float(s)

            if "x" in tok:
                x += sign * coef_of(tok, "x")
                sign = 1.0
            elif "y" in tok:
                y += sign * coef_of(tok, "y")
                sign = 1.0
            elif "z" in tok:
                z += sign * coef_of(tok, "z")
                sign = 1.0

        A.append([x, y, z])
        B.append(b)

    return A, B

#Ex 2.1

def determinant(matrix: list[list[float]]) -> float:
    a11, a12, a13 = matrix[0]
    a21, a22, a23 = matrix[1]
    a31, a32, a33 = matrix[2]

    det = (
        a11 * (a22 * a33 - a23 * a32)
        - a12 * (a21 * a33 - a23 * a31)
        + a13 * (a21 * a32 - a22 * a31)
    )

    return det

#Ex 2.2

def trace(matrix: list[list[float]]) -> float:
    return matrix[0][0] + matrix[1][1] + matrix[2][2]

#Ex 2.3

def norm(vector: list[float]) -> float:
    total = 0.0
    for value in vector:
        total += value ** 2
    return total ** 0.5

#Ex 2.4

def transpose(matrix: list[list[float]]) -> list[list[float]]:
    rows = len(matrix)
    cols = len(matrix[0])
    transposed = [[0.0 for _ in range(rows)] for _ in range(cols)]

    for i in range(rows):
        for j in range(cols):
            transposed[j][i] = matrix[i][j]

    return transposed

#Ex 2.5

def multiply(matrix: list[list[float]], vector: list[float]) -> list[float]:
    result = []
    for row in matrix:
        total = 0.0
        for i in range(len(vector)):
            total += row[i] * vector[i]
        result.append(total)
    return result

#Ex 3

def solve_cramer(A: list[list[float]], B: list[float]) -> list[float]:
    detA = determinant(A)
    if detA == 0:
        raise ValueError("det(A) = 0 → sistemul nu are soluție unică.")

    Ax = [
        [B[0], A[0][1], A[0][2]],
        [B[1], A[1][1], A[1][2]],
        [B[2], A[2][1], A[2][2]],
    ]
    Ay = [
        [A[0][0], B[0], A[0][2]],
        [A[1][0], B[1], A[1][2]],
        [A[2][0], B[2], A[2][2]],
    ]
    Az = [
        [A[0][0], A[0][1], B[0]],
        [A[1][0], A[1][1], B[1]],
        [A[2][0], A[2][1], B[2]],
    ]

    x = determinant(Ax) / detA
    y = determinant(Ay) / detA
    z = determinant(Az) / detA
    return [x, y, z]

#Ex 4

def det2(M: list[list[float]]) -> float:
    return M[0][0]*M[1][1] - M[0][1]*M[1][0]

def minor(matrix: list[list[float]], i: int, j: int) -> list[list[float]]:
    return [
        [matrix[r][c] for c in range(3) if c != j]
        for r in range(3) if r != i
    ]

def cofactor(matrix: list[list[float]]) -> list[list[float]]:
    C = [[0.0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            C[i][j] = ((-1)**(i+j)) * det2(minor(matrix, i, j))
    return C

def adjoint(matrix: list[list[float]]) -> list[list[float]]:
    return transpose(cofactor(matrix))

def solve(matrix: list[list[float]], vector: list[float]) -> list[float]:
    detA = determinant(matrix)
    if detA == 0:
        raise ValueError("det(A) = 0")
    adj = adjoint(matrix)
    Ainv = [[adj[i][j] / detA for j in range(3)] for i in range(3)]
    return multiply(Ainv, vector)

#tests

A, B = load_system("system.txt")
print("A =", A)
print("B =", B)

print("det(A) =", determinant(A))
print("trace(A) =", trace(A))
print(f"norm(B) = {norm(B)}")
print(f"transpose(A) = {transpose(A)}")
print(f"multiply(A, B) = {multiply(A, B)}")
print(f"solve_cramer(A, B) = {solve_cramer(A, B)}")
print("Solution (Other method):", solve(A, B))


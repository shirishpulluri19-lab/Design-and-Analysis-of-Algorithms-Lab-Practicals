def matrix_m(arr):
    n = len(arr)
    m = [[0]*n for _ in range(n)]

    for T in range(2,n):
        for i in range(n-T):
            j = i + T
            m[i][j] = float('inf')
            for k in range(i+1, j):
                cost=m[i][k] + m[k][j] + p(i)*p(k)*p(j)
                min( m[i][j], cost)
                return m[0][n-1]


   n = int(input("Enter number of matrices: "))

p = []
print("Enter dimensions:")

for i in range(n + 1):
    p.append(int(input(f"Dimension {i + 1}: ")))

result = matrixchain(p)

print("Minimum number of scalar multiplications =", result)             
def diagonal_sum(mat: list[list[int]]) -> int:
    if not mat or not mat[0]:
     return 0
 
    n = len(mat)
    total = 0

    for i in range(n):
        # Primary diagonal + secondary diagonal
        total += mat[i][i] + mat[i][n - 1 - i]

    # Odd size matrix mein center element do baar add ho gaya — ek baar minus karein
    if n % 2 == 1:
        mid = n // 2
        total -= mat[mid][mid]

    return total
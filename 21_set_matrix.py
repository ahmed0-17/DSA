def set_zeroes_sets(matrix: list[list[int]]) -> None:
    if not matrix or not matrix[0]:
        return

    rows, cols = len(matrix), len(matrix[0])
    zero_rows = set()
    zero_cols = set()

    # Pass 1: Sirf asli zeroes ki rows aur cols mark karo
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 0:
                zero_rows.add(r)
                zero_cols.add(c)

    # Pass 2: Marked rows aur cols ko 0 karo
    for r in range(rows):
        for c in range(cols):
            if r in zero_rows or c in zero_cols:
                matrix[r][c] = 0

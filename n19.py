def transpose(matrix):
    if not matrix:
        return
    rows = len(matrix)
    cols = len(matrix[0])
    
    transposed = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
    
    matrix.clear()
    matrix.extend(transposed)
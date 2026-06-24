def determinante(matriz):
    if len(matriz) == 1:
        return matriz[0][0]
    if len(matriz) == 2:
        return matriz[0][0]*matriz[1][1] - matriz[0][1]*matriz[1][0]

    det = 0
    for c in range(len(matriz)):
        submat = [row[:c] + row[c+1:] for row in (matriz[1:])]
        sign = (-1) ** c
        det += sign * matriz[0][c] * determinante(submat)
    return det
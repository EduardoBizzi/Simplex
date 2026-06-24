def inversa(matriz):
    n = len(matriz)
    identidade = [[float(i == j) for i in range(n)] for j in range(n)]
    M = [linha[:] + identidade[i] for i, linha in enumerate(matriz)]

    for i in range(n):
        if M[i][i] == 0:
            for j in range(i+1, n):
                if M[j][i] != 0:
                    M[i], M[j] = M[j], M[i]
                    break
        div = M[i][i]
        M[i] = [m / div for m in M[i]]
        for j in range(n):
            if j != i:
                fator = M[j][i]
                M[j] = [M[j][k] - fator * M[i][k] for k in range(2*n)]

    return [linha[n:] for linha in M]

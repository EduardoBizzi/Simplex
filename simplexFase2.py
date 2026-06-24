from determinante import determinante
from inversa import inversa
from multiplicarMatriz import multiplicar_matrizes

TOLERANCIA = 1e-9

def format_vector(vector):
    return "[ " + " ".join(f"{value:8.2f}" for value in vector) + " ]"

def format_matrix(matrix):
    if not matrix:
        return "[]"
    return "\n".join("  " + format_vector(row) for row in matrix)

def simplex_fase2(c, A, b, base_inicial):
    m = len(A)
    n = len(A[0])
    iteracao = 1
    
    # Etapa 0: montar a particao inicial entre variaveis basicas e nao basicas
    base = base_inicial.copy()
    nao_base = [j for j in range(n) if j not in base]
    
    print("\n[FASE II]")
    print(f"\nMatriz A inicial ({m} x {n}):")
    print(format_matrix(A))
    print(f"Vetor B inicial: {format_vector(b)}")
    print(f"Vetor C:         {format_vector(c)}")
    
    while True:
        print(f"\nIteracao {iteracao}")
        print(f"  Base atual: {base}")
        print(f"  Nao-base atual: {nao_base}")
        
        # Passo 1: construir a matriz basica B e calcular a solucao basica atual
        B = [[A[i][j] for j in base] for i in range(m)]
        print("  Matriz basica B:")
        print(format_matrix(B))

        det_B = determinante(B)
        print(f"  det(B) = {det_B:.4g}")

        B_inv = inversa(B)
        print("  Matriz inversa B^-1:")
        print(format_matrix(B_inv))
        
        # Resolver B * x_B = b para obter os valores das variaveis basicas
        x_B = multiplicar_matrizes(B_inv, [[b[i]] for i in range(m)])
        x = [0] * n
        for i, j in enumerate(base):
            x[j] = x_B[i][0]
        
        print("  Passo 1: Solucao basica calculada")
        print(f"    x_B = {format_vector([x_B[i][0] for i in range(m)])}")
        print(f"    x completo = {format_vector(x)}")
        
        # Passo 2.1: calcular o vetor multiplicador simplex lambda = c_B * B^-1
        c_B = [c[j] for j in base]
        lambda_ = multiplicar_matrizes([c_B], B_inv)[0]
        
        print("  Passo 2.1: Vetor multiplicador simplex")
        print(f"    c_B = {format_vector(c_B)}")
        print(f"    lambda = {format_vector(lambda_)}")
        
        # Passo 2.2: calcular os custos relativos das variaveis fora da base
        custos_relativos = {}
        for j in nao_base:
            a_j = [A[i][j] for i in range(m)]
            c_j = c[j]
            custos_relativos[j] = c_j - sum(lambda_[i] * a_j[i] for i in range(m))
        
        print("  Passo 2.2: Custos relativos")
        for j, valor in custos_relativos.items():
            print(f"    x{j} -> {valor:.4}")
        
        # Passo 3: testar otimalidade; se todos os custos relativos forem nao negativos,
        # a solucao basica atual ja e otima para o problema
        if all(cr >= -1e-10 for cr in custos_relativos.values()):
            print("  Passo 3: Teste de otimalidade aprovado")
            print("  Todos os custos relativos sao nao-negativos.")
            # Calcular o valor da funcao objetivo no ponto otimo encontrado
            z = sum(c[j] * x[j] for j in range(n))
            return x, z, "otimo"
        
        # Passo 3.1: escolher a variavel que entra na base.
        # Aqui foi adotado o custo relativo mais negativo.
        j_entra = min(custos_relativos.items(), key=lambda item: item[1])[0]
        
        print(f"  Passo 2.3: Variavel x{j_entra} entrara na base")
        
        # Passo 4: calcular a direcao simplex y = B^-1 * a_j da coluna que entra
        a_j = [[A[i][j_entra]] for i in range(m)]
        print(f"    Coluna a_j = {format_vector([linha[0] for linha in a_j])}")
        y = multiplicar_matrizes(B_inv, a_j)  # y = B^-1 * a_j
        
        print("  Passo 4: Direcao simplex calculada")
        print(f"    y = {format_vector([y[i][0] for i in range(m)])}")

        # Passo 5: aplicar o teste da razao minima para decidir quem sai da base
        razoes = {}
        for i in range(m):
            if y[i][0] > TOLERANCIA:
                razoes[i] = x_B[i][0] / y[i][0]

        if not razoes:
            print("  Passo 5: Nao ha razoes validas - problema ilimitado")
            return x, 0, "ilimitado"   # na fase 2

        print("  Passo 5: Teste da razao minima")
        for i in range(m):
            if i in razoes:
                print(
                    f"    linha {i}: {x_B[i][0]:.4g} / {y[i][0]:.4g} = {razoes[i]:.4g}"
                )
            else:
                print(f"    linha {i}: y <= 0, razao desconsiderada")

        # A menor razao positiva indica a variavel basica que sai sem violar viabilidade
        i_sai = min(razoes.items(), key=lambda item: item[1])[0]
        j_sai = base[i_sai]
        
        print(f"  Passo 5: Variavel x{j_sai} saira da base com razao = {razoes[i_sai]:.4g}")
        
        # Passo 6: atualizar a base para iniciar a proxima iteracao
        base[i_sai] = j_entra
        nao_base = [j for j in range(n) if j not in base]
        
        print("  Passo 6: Particao basica atualizada")
        print(f"    Nova base: {base}")
        
        iteracao += 1

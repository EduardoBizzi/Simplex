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

def simplex_fase1(c_fase1, A, b, base_inicial, num_vars_originais):
    m = len(A)
    n = len(A[0])
    iteracao = 1
    
    # Inicialização da base e não-base
    base = base_inicial.copy()
    nao_base = [j for j in range(n) if j not in base]
    
    print("\n[FASE I]")
    print(f"Matriz A com variáveis artificiais ({m} x {n}):")
    print(format_matrix(A))
    print(f"Base inicial: {base}")
    
    while True:
        print(f"\nIteração {iteracao} - Fase I")
        print(f"Base atual: {base}")
        
        # Passo 1: Cálculo da solução básica
        B = [[A[i][j] for j in base] for i in range(m)]
        
        det_B = determinante(B)
        print(f"  det(B) = {det_B:.4g}")
        
        if abs(det_B) < TOLERANCIA:
            print("  Erro: Matriz básica singular")
            return None, base, "erro"
        
        B_inv = inversa(B)
        
        x_B = multiplicar_matrizes(B_inv, [[b[i]] for i in range(m)])
        x = [0] * n
        for i, j in enumerate(base):
            x[j] = x_B[i][0]
        
        print(f"  Solução básica: x = {format_vector(x)}")
        
        # Passo 2: Cálculo dos custos relativos
        c_B = [c_fase1[j] for j in base]
        lambda_ = multiplicar_matrizes([c_B], B_inv)[0]
        
        print(f"  Multiplicador simplex λ = {format_vector(lambda_)}")
        
        custos_relativos = {}
        for j in nao_base:
            a_j = [A[i][j] for i in range(m)]
            c_j = c_fase1[j]
            custos_relativos[j] = c_j - sum(lambda_[i] * a_j[i] for i in range(m))
        
        print(f"  Custos relativos: {custos_relativos}")
        
        # Passo 3: Teste de otimalidade
        if all(cr >= -1e-10 for cr in custos_relativos.values()):
            print("  Todos os custos relativos são não-negativos - Fase I ótima")
            
            # Calcular o valor da função objetivo da Fase 1
            z_fase1 = sum(c_fase1[j] * x[j] for j in range(n))
            print(f"  Valor da função objetivo da Fase 1: {z_fase1:.4g}")
            
            if abs(z_fase1) > 1e-6:
                print("  Problema infactível (variáveis artificiais > 0)")
                return x, base, "infactivel"
            else:
                print("  Problema factível - Variáveis artificiais removidas com sucesso")
                return x, base, "factivel"
        
        # Passo 4: Seleção da variável que entra
        j_entra = min(custos_relativos.items(), key=lambda item: item[1])[0]
        print(f"  Variável x{j_entra} entrará na base")
        
        # Passo 5: Cálculo da direção simplex
        a_j = [[A[i][j_entra]] for i in range(m)]
        y = multiplicar_matrizes(B_inv, a_j)
        
        print(f"  Direção simplex y = {format_vector([y[i][0] for i in range(m)])}")
        
        # Passo 6: Teste da razão mínima
        razoes = {}
        for i in range(m):
            if y[i][0] > TOLERANCIA:
                razoes[i] = x_B[i][0] / y[i][0]
        
        if not razoes:
            print("  Nenhuma razão válida - Problema ilimitado")
            return x, base, "ilimitado"
        
        i_sai = min(razoes.items(), key=lambda item: item[1])[0]
        j_sai = base[i_sai]
        
        print(f"  Variável x{j_sai} sairá da base")
        
        # Passo 7: Atualização da base
        base[i_sai] = j_entra
        nao_base = [j for j in range(n) if j not in base]
        
        print(f"  Nova base: {base}")
        
        iteracao += 1

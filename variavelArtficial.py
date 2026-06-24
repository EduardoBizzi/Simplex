import copy
def adicionar_variaveis_artificiais(A, b, c):

    m = len(A)  
    n = len(A[0])  
    
    A_art = copy.deepcopy(A)
    
    c_art = [0] * n
    
    for i in range(m):
        nova_coluna = [1 if j == i else 0 for j in range(m)]
        
        
        for j in range(m):
            A_art[j].append(nova_coluna[j])
        
        c_art.append(1)
    
    
    base_inicial = list(range(n, n + m))
    
    return A_art, b[:], c_art, base_inicial

def verificar_variaveis_artificiais_na_base(base, n_original, n_artificiais):
    return any(j >= n_original for j in base)
from simplexFase1 import simplex_fase1
from simplexFase2 import simplex_fase2
from variavelArtficial import adicionar_variaveis_artificiais
import copy

TOLERANCIA = 1e-6

def format_vector(vector):
    return "[ " + " ".join(f"{value:8.2f}" for value in vector) + " ]"

def format_matrix(matrix):
    if not matrix:
        return "[]"
    return "\n".join("  " + format_vector(row) for row in matrix)

def verificar_solucao_inteira(x, num_vars_originais, tolerancia=1e-6):
    variaveis_nao_inteiras = []
    for i in range(num_vars_originais):
        if abs(x[i] - round(x[i])) > tolerancia:
            variaveis_nao_inteiras.append((i, x[i]))
    return len(variaveis_nao_inteiras) == 0, variaveis_nao_inteiras

def resolver_subproblema_com_bounds(c_original, A_original, b_original, num_vars_originais, bounds=None):
    
    m = len(A_original)
    n = len(c_original)
    num_variaveis_folga = len(A_original[0]) - len(c_original)
    
    A_local = [row[:] for row in A_original]
    b_local = b_original[:]
    
    if bounds:
        for var_idx, (lower, upper) in bounds.items():
            if upper is not None:
                nova_restricao = [0.0] * len(A_original[0])
                nova_restricao[var_idx] = 1.0
                A_local.append(nova_restricao)
                b_local.append(upper)
            
            if lower is not None:
                nova_restricao = [0.0] * len(A_original[0])
                nova_restricao[var_idx] = -1.0
                A_local.append(nova_restricao)
                b_local.append(-lower)
    
    # Verificar se há restrições de igualdade ou desigualdade reversa
    tem_restricao_negativa = any(any(val < -TOLERANCIA for val in row[num_variaveis_folga:]) for row in A_local)
    
    if tem_restricao_negativa:
        # Usar Fase 1
        A_art, _, c_fase1, base_inicial_art = adicionar_variaveis_artificiais(A_local, b_local, c_original)
        x_f1, base_f1, status_f1 = simplex_fase1(c_fase1, A_art, b_local, base_inicial_art, num_vars_originais)
        
        if status_f1 != "factivel":
            return None, float('inf'), "infactivel"
        
        base_f2 = [j for j in base_f1 if j < len(A_local[0])]
        if not base_f2 or len(base_f2) != len(A_local):
            return None, float('inf'), "infactivel"
        
        x_final, z_final, status_f2 = simplex_fase2(c_original, A_local, b_local, base_f2)
    else:
        # Base inicial de folga
        n_base = len(A_local[0])
        base_para_fase2 = list(range(num_vars_originais, n_base))
        
        if len(base_para_fase2) != len(A_local):
            return None, float('inf'), "erro"
        
        x_final, z_final, status_f2 = simplex_fase2(c_original, A_local, b_local, base_para_fase2)
    
    if status_f2 == "ilimitado":
        return None, float('-inf'), "ilimitado"
    
    return x_final, z_final, status_f2

def branch_and_bound(c, A, b, num_vars_originais, is_max=False):
    
    print("\n[BRANCH AND BOUND]")
    print("Iniciando busca por solução inteira...")
    
    # Resolver problema LP contínuo
    print("\n[*] Resolvendo relaxação LP (subproblema raiz)")
    x_raiz, z_raiz, status_raiz = resolver_subproblema_com_bounds(c, A, b, num_vars_originais)
    
    if status_raiz != "otimo":
        print(f"  Status: {status_raiz}")
        return None, None, status_raiz, 0
    
    print(f"  Solução LP: x = {format_vector(x_raiz[:num_vars_originais])}")
    print(f"  Valor objetivo LP: z = {z_raiz:.4g}")
    
    # Verificar se já é inteira
    eh_inteira, variaveis_fracionarias = verificar_solucao_inteira(x_raiz, num_vars_originais)
    
    if eh_inteira:
        print("  Solução já é inteira! Branch and Bound finalizado.")
        return x_raiz, z_raiz, "otimo_inteiro", 1
    
    print(f"  Variáveis fracionárias: {[(i, val) for i, val in variaveis_fracionarias]}")
    
    # Inicializar o branch and bound
    if is_max:
        melhor_z = float('-inf')
    else:
        melhor_z = float('inf')
    
    melhor_x = None
    fila = [({}, z_raiz, 0)]
    num_explorados = 0
    
    print("\n[*] Explorando árvore de branch...")
    
    while fila:
        bounds_dict, cota, profundidade = fila.pop(0)
        num_explorados += 1
        
        indent = "  " * (profundidade + 1)
        print(f"\n{indent}Nó {num_explorados} (profundidade {profundidade}):")
        
        # Poda por cota
        if is_max:
            if cota <= melhor_z + TOLERANCIA:
                print(f"{indent}  Podado: cota {cota:.4g} <= melhor {melhor_z:.4g}")
                continue
        else:
            if cota >= melhor_z - TOLERANCIA:
                print(f"{indent}  Podado: cota {cota:.4g} >= melhor {melhor_z:.4g}")
                continue
        
        # Resolver subproblema
        x_sub, z_sub, status_sub = resolver_subproblema_com_bounds(c, A, b, num_vars_originais, bounds_dict)
        
        if status_sub != "otimo":
            print(f"{indent}  Status: {status_sub}")
            continue
        
        print(f"{indent}  Solução: x = {format_vector(x_sub[:num_vars_originais])}")
        print(f"{indent}  Valor: z = {z_sub:.4g}")
        
        # Verificar inteireza
        eh_inteira, variaveis_fracionarias = verificar_solucao_inteira(x_sub, num_vars_originais)
        
        if eh_inteira:
            # Atualizar melhor solução
            if is_max:
                if z_sub > melhor_z:
                    melhor_z = z_sub
                    melhor_x = x_sub[:]
                    print(f"{indent}  ✓ Nova melhor solução inteira: z = {z_sub:.4g}")
            else:
                if z_sub < melhor_z:
                    melhor_z = z_sub
                    melhor_x = x_sub[:]
                    print(f"{indent}  ✓ Nova melhor solução inteira: z = {z_sub:.4g}")
        else:
            # Fazer branch na primeira variável fracionária
            var_idx, var_val = variaveis_fracionarias[0]
            piso = int(var_val)
            teto = piso + 1
            
            print(f"{indent}  Ramificando em x{var_idx} = {var_val:.4g}")
            
            # Branch esquerdo: x_i <= floor(x_i)
            bounds_esq = bounds_dict.copy()
            if var_idx not in bounds_esq:
                bounds_esq[var_idx] = (None, None)
            lower, upper = bounds_esq[var_idx]
            bounds_esq[var_idx] = (lower, piso)
            fila.append((bounds_esq, z_sub, profundidade + 1))
            
            # Branch direito: x_i >= ceil(x_i)
            bounds_dir = bounds_dict.copy()
            if var_idx not in bounds_dir:
                bounds_dir[var_idx] = (None, None)
            lower, upper = bounds_dir[var_idx]
            bounds_dir[var_idx] = (teto, upper)
            fila.append((bounds_dir, z_sub, profundidade + 1))
    
    print(f"\n[*] Branch and Bound finalizado")
    print(f"  Nós explorados: {num_explorados}")
    
    if melhor_x is None:
        return None, None, "infactivel", num_explorados
    
    return melhor_x, melhor_z, "otimo_inteiro", num_explorados
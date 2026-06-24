import sys

from parser import parse_input, convert_to_standard_form
from simplexFase1 import simplex_fase1
from simplexFase2 import simplex_fase2
from variavelArtficial import adicionar_variaveis_artificiais
from branchAndBound import branch_and_bound

def format_vector(vector):
    return "[ " + " ".join(f"{value:8.2f}" for value in vector) + " ]"

def format_matrix(matrix):
    if not matrix:
        return "[]"
    return "\n".join("  " + format_vector(row) for row in matrix)

def main():
    nome_arquivo = sys.argv[1] if len(sys.argv) > 1 else 'entrada.txt'
    is_max, c, constraints = parse_input(nome_arquivo)
    print(f"\n[OK] Problema identificado como {'Maximizacao' if is_max else 'Minimizacao'}")

    print("\n[*] Pre-processamento do vetor B")
    for i, (a_row, op, b_val) in enumerate(constraints):
        if b_val < 0:
            print(f"  Aviso: restricao {i+1} com b < 0; multiplicando por -1 e invertendo o sinal.")
            a_row = [-x for x in a_row]
            b_val = -b_val
            if op == '<=':
                op = '>='
            elif op == '>=':
                op = '<='
            constraints[i] = (a_row, op, b_val)

    # Verificar se é necessária a Fase 1
    precisa_fase1 = any(op in ['>=', '='] for _, op, _ in constraints)

    c_padrao, A, b = convert_to_standard_form(c, constraints)

    print(f"\nVariaveis Originais: {len(c)}")
    print(f"Restricoes: {len(constraints)}")
    print(f"Variaveis de Folga: {len(c_padrao) - len(c)}")
    print(f"Total de Colunas em A: {len(A[0])}")
    print(f"Total de Linhas em A: {len(A)}")
    print(f"\nVetor C original: {format_vector(c)}")
    print(f"Vetor C padrao:   {format_vector(c_padrao)}")
    print("\nMatriz A:")
    print(format_matrix(A))
    print("Vetor B:")
    print(f"  {format_vector(b)}")

    if is_max:
        c_padrao = [-ci for ci in c_padrao]
        print("\n[*] Conversao MAX -> MIN para execucao do Simplex")
        print(f"  Vetor de custos usado: {format_vector(c_padrao)}")

    num_vars_originais = len(c)
    
    # Executar Fase 1 se necessário
    if precisa_fase1:
        print("\n[*] Problema requer Fase 1 - adicionando variaveis artificiais")
        A_art, b_art, c_fase1, base_inicial_art = adicionar_variaveis_artificiais(A, b, c_padrao)
        
        print(f"  Variaveis artificiais adicionadas: {len(A_art[0]) - len(A[0])}")
        print(f"  Base inicial: {base_inicial_art}")
        print("\n[*] Executando Fase 1")
        
        x_fase1, base_fase1, status_f1 = simplex_fase1(c_fase1, A_art, b, base_inicial_art, num_vars_originais)
        
        if status_f1 == "infactivel":
            print("\n[ERRO] Problema infactivel. Nao existe solucao viavel.")
            return
        elif status_f1 == "erro":
            print("\n[ERRO] Erro durante execucao da Fase 1.")
            return
        
        # Remover variáveis artificiais da base para executar Fase 2
        # A base da Fase 2 será aquela obtida da Fase 1
        base_para_fase2 = [j for j in base_fase1 if j < len(A[0])]
        
        print(f"\n[*] Base para Fase 2: {base_para_fase2}")
        print("[*] Executando Fase 2")
        
        x_final, z_final, status_f2 = simplex_fase2(c_padrao, A, b, base_para_fase2)
    else:
        # Usar base inicial de folga
        n_sem_artificiais = len(A[0])
        base_para_fase2 = list(range(num_vars_originais, n_sem_artificiais))

        print("\n[*] Base inicial de folga identificada")
        print(f"  Base inicial: {base_para_fase2}")

        print("\n[*] Executando Fase 2")
        x_final, z_final, status_f2 = simplex_fase2(c_padrao, A, b, base_para_fase2)

    if status_f2 == "ilimitado":
        print("Status: PROBLEMA ILIMITADO")
        print("A funcao objetivo pode crescer indefinidamente.")
        return

    if is_max:
        z_final = -z_final

    # Executar Branch and Bound
    x_bnb, z_bnb, status_bnb, num_nos = branch_and_bound(
        c_padrao, A, b, num_vars_originais, is_max=is_max
    )
    
    if is_max:
        z_simplex_final = z_final
    else:
        z_simplex_final = z_final
    
    if x_bnb is not None:
        if is_max:
            z_bnb_final = -z_bnb
        else:
            z_bnb_final = z_bnb
    else:
        z_bnb_final = None

    print("="*70)
    print("RESULTADO FINAL")
    print("="*70)
    print("\nSimplex (Relaxação linear):")
    print(f"  x = {format_vector(x_final[:len(c)])}")
    print(f"  Z = {z_simplex_final:.2f}")
    print(f"  Status: {status_f2}")
    
    if x_bnb is None:
        print("\nBranch and Bound (Inteiro):")
        print(f"  Status: {status_bnb}")
    else:
        print("\nBranch and Bound (Inteiro):")
        print(f"  x = {format_vector(x_bnb[:len(c)])}")
        print(f"  Z = {z_bnb_final:.2f}")
        print(f"  Status: {status_bnb}")
        print(f"  Nós explorados: {num_nos}")

if __name__ == '__main__':
    main()

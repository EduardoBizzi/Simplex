import re

def format_vector(vector):
    return "[ " + " ".join(f"{value:8.2f}" for value in vector) + " ]"

def format_matrix(matrix):
    if not matrix:
        return "[]"
    return "\n".join("  " + format_vector(row) for row in matrix)

def print_section(title):
    print(f"\n[{title}]")

def print_key_value(label, value, indent="  "):
    print(f"{indent}{label}: {value}")

def parse_input(file_path):
    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    print_section("* Leitura do arquivo")
    print_key_value("Arquivo", file_path)
    for i, line in enumerate(lines, start=1):
        print_key_value(f"Linha {i}", line)

    primeira_linha = lines[0].lstrip('\ufeff')
    obj_match = re.match(r'(max|min)\s+[^=]+\s*=\s*(.*)', primeira_linha.lower())
    if not obj_match:
        raise ValueError(
            "A primeira linha deve estar no formato 'max ... = ...' ou 'min ... = ...'."
        )
    is_max = obj_match.group(1) == 'max'
    obj_expr = obj_match.group(2)
    var_pattern = re.compile(r'([+-]?\s*\d*\.?\d*)x(\d+)')
    vars_indices = set()

    def parse_expr(expr):

        parsed = {}

        for coef, var in var_pattern.findall(expr.replace('-', '+-')):
            coef = coef.replace(' ', '')

            coef = coef if coef and coef != '+' and coef != '-' else coef + '1'
            parsed[int(var)] = float(coef)
            vars_indices.add(int(var))

        return parsed

    obj_parsed = parse_expr(obj_expr)
    num_vars = max(vars_indices)

    c = [obj_parsed.get(i+1, 0.0) for i in range(num_vars)]

    print_section("DEBUG INFO")
    print(f"\nFunção Objetivo: {'MAX' if is_max else 'MIN'}")
    print_key_value("Expressão", obj_expr)
    print_key_value("Coeficientes C", format_vector(c))

    constraints = []
    for idx, line in enumerate(lines[1:], start=1):

        if '<=' in line:
            lhs, rhs = line.split('<=')
            op = '<='
        elif '>=' in line or '=>' in line:
            lhs, rhs = re.split(r'>=|=>', line)
            op = '>='
        else:
            lhs, rhs = line.split('=')
            op = '='

        lhs_parsed = parse_expr(lhs)

        a_row = [lhs_parsed.get(i+1, 0.0) for i in range(num_vars)]

        b_val = float(rhs.strip())

        constraints.append((a_row, op, b_val))

        print(f"\nRestrição [{idx}]")
        print_key_value("Expressão", line)
        print_key_value("Coeficientes", format_vector(a_row))
        print_key_value("Operador", op)
        print_key_value("Lado direito", f"{b_val:.2f}")

    return is_max, c, constraints

def convert_to_standard_form(c, constraints):
    A = []
    b = []

    new_c = c[:]
    slack_vars = 0
    total_slacks = len(constraints)

    print_section("* Conversão para forma padrão")
    print_key_value("Variáveis originais", len(c))
    print_key_value("Quantidade de restrições", len(constraints))

    for idx, (a_row, op, b_val) in enumerate(constraints, start=1):
        row = a_row[:]
        slack = [0] * total_slacks
        if op == '<=':
            slack[slack_vars] = 1
            new_c.append(0)
        elif op == '>=':
            slack[slack_vars] = -1
            new_c.append(0)
        else:  # '='
            new_c.append(0)
        row.extend(slack)
        A.append(row)
        b.append(b_val)

        print(f"\nRestrição [{idx}] na forma padrão")
        print_key_value("Linha original", f"{format_vector(a_row)} {op} {b_val:.2f}")
        print_key_value("Folga/Excesso", format_vector(slack))
        print_key_value("Linha de A", format_vector(row))
        slack_vars += 1

    print("\nResultado da forma padrão:")
    print_key_value("Vetor C", format_vector(new_c))
    print("  Matriz A:")
    print(format_matrix(A))
    print_key_value("Vetor B", format_vector(b))

    return new_c, A, b

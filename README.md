# Simplex em Duas Fases e Branch and Bound

Implementação em **Python** do algoritmo **Simplex em Duas Fases** para resolução de problemas de Programação Linear e do algoritmo **Branch and Bound** para problemas de Programação Linear Inteira.

Projeto desenvolvido para a disciplina de **Pesquisa Operacional**.

---

## Funcionalidades

- Leitura automática do problema por arquivo (`entrada.txt`);
- Parser para interpretação da função objetivo e restrições;
- Construção da tabela inicial do Simplex;
- Tratamento de variáveis artificiais;
- Execução da **Fase 1**;
- Execução da **Fase 2**;
- Resolução de problemas de maximização;
- Resolução de problemas inteiros utilizando **Branch and Bound**;
- Exibição da solução ótima.

---

## Estrutura do projeto

```text
.
├── main.py                  # Arquivo principal
├── parser.py                # Leitura e interpretação da entrada
├── entrada.txt              # Arquivo contendo o problema
├── simplexFase1.py          # Implementação da Fase 1
├── simplexFase2.py          # Implementação da Fase 2
├── variavelArtificial.py    # Manipulação das variáveis artificiais
├── branchAndBound.py        # Algoritmo Branch and Bound
├── determinante.py          # Cálculo de determinantes
├── inversa.py               # Cálculo da matriz inversa
├── multiplicarMatriz.py     # Operações com matrizes
├── GUIA_ENTRADA.md          # Guia para criação do arquivo de entrada
└── README.md
```

---

## Requisitos

- Python 3.10 ou superior

Verifique a versão instalada:

```bash
python --version
```

---

## Como executar

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
```

Entre na pasta:

```bash
cd NOME-DO-REPOSITORIO
```

Execute o programa:

```bash
python main.py
```

---

## Entrada

O problema deve ser descrito no arquivo `entrada.txt`.

O formato da entrada está documentado em:

```
GUIA_ENTRADA.md
```

---

## Algoritmos implementados

### Simplex em Duas Fases

O algoritmo é dividido em duas etapas:

**Fase 1**

- Adiciona variáveis artificiais quando necessário;
- Encontra uma solução básica viável inicial;
- Remove as variáveis artificiais da base.

**Fase 2**

- Resolve o problema original;
- Realiza os pivotamentos até encontrar a solução ótima.

---

### Branch and Bound

Após obter a solução contínua pelo Simplex, o algoritmo:

- verifica se existem variáveis fracionárias;
- cria novos ramos adicionando restrições;
- resolve cada subproblema utilizando o Simplex;
- encontra a melhor solução inteira viável.

---

## Exemplo de execução

Entrada:

```text
Max Z = 3x1 + 5x2

2x1 + x2 <= 8
x1 + 2x2 <= 8

x1, x2 >= 0
```

Saída:

```text
Solução ótima encontrada

x1 = 2.67
x2 = 2.67

Z = 21.33
```

---

## Tecnologias utilizadas

- Python
- Programação Linear
- Método Simplex
- Simplex em Duas Fases
- Branch and Bound

---

## Objetivo

Este projeto foi desenvolvido com fins acadêmicos para aplicar os conceitos estudados na disciplina de Pesquisa Operacional, implementando do zero os algoritmos de otimização, sem utilizar bibliotecas específicas como SciPy ou PuLP.

---

## Autor

**Eduardo Bizzi**

Disciplina: Pesquisa Operacional

# Guia de entrada do arquivo

Este projeto le o problema de Programacao Linear a partir de um arquivo `.txt`.

O programa procura, por padrao, o arquivo `entrada.txt`. Se quiser usar outro arquivo, execute:

```powershell
python main.py nome_do_arquivo.txt
```

Se nenhum nome for informado, ele executa:

```powershell
python main.py
```

## Formato correto

O arquivo deve ter:

1. A funcao objetivo na primeira linha.
2. Uma restricao por linha nas linhas seguintes.
3. Variaveis escritas como `x1`, `x2`, `x3`, ...

Modelo:

```txt
max z = 3x1 + 5x2
x1 <= 4
2x1 + 3x2 <= 18
x1 + x2 <= 8
```

## Regras importantes

- A primeira linha deve comecar com `max` ou `min`.
- Escreva a funcao objetivo no formato `max z = ...` ou `min z = ...`.
- Use variaveis numeradas: `x1`, `x2`, `x3`...
- Os coeficientes podem ser inteiros ou decimais.
- Se o coeficiente for `1`, pode escrever apenas `x1` em vez de `1x1`.
- Se o coeficiente for `-1`, pode escrever `-x1`.
- Separe os termos com `+` ou `-`.
- Nao use `*` entre numero e variavel. Use `3x1`, e nao `3*x1`.
- Cada restricao deve terminar com um numero no lado direito.

## Limitacoes da versao atual

A implementacao atual do `main.py` executa apenas a Fase 2 do Simplex. Por isso, para funcionar corretamente, use:

- Somente restricoes do tipo `<=`
- Valores do lado direito maiores ou iguais a zero

Ou seja, evite neste momento:

- Restricoes com `>=`
- Restricoes com `=`
- Restricoes com termo independente negativo

## Exemplo valido

```txt
max z = 3x1 + 5x2
x1 <= 4
2x1 + 3x2 <= 18
x1 + x2 <= 8
```

## Exemplo invalido para a implementacao atual

```txt
min z = x1 + 2x2
x1 + x2 >= 1
2x1 + 3x2 = 10
```

Esse formato ate pode ser lido pelo parser, mas o programa principal vai parar porque esses casos exigem a Fase 1.

## Dicas para evitar erro

- Use sempre a primeira linha com `max z = ...` ou `min z = ...`
- Nao deixe linhas com texto explicativo dentro do arquivo
- Nao use virgula como decimal; prefira ponto, como `2.5`
- Mantenha a numeracao das variaveis correta, sem pular a primeira variavel

## Exemplo pronto para copiar

```txt
max z = 4x1 + 6x2
x1 <= 5
x2 <= 4
2x1 + x2 <= 9
```

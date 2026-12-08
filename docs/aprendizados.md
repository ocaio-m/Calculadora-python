# Aprendizados — Calculadora Python

Este documento registra os conceitos estudados durante o desenvolvimento do projeto, incluindo exemplos, particularidades da linguagem e aprendizados obtidos através de erros e correções.

## 01 — Entrada e saída de dados

### Conceitos estudados

- `print()`: exibição de informações.
- `input()`: entrada de informações.
- Variáveis: armazenamento de valores.

### Exemplo

```python
nome = input("Digite seu nome:")
print("Olá,", nome)
```

### Aprendizado

A função `input()` retorna valores do tipo `str`, independentemente de o usuário digitar números ou letras.

## 02 — Conversão de tipos e operadores aritméticos

### Conceitos estudados

- `int()`: conversão para números inteiros.
- `float()`: conversão para números decimais.
- Operadores aritméticos: `+`, `-`, `*` e `/`.

### Exemplo

```python
numero1 = input("Digite o primeiro número:")
numero2 = input("Digite o segundo número:")

resultado = int(numero1) + int(numero2)

print("Resultado:", resultado)
```

### Aprendizado

É necessário converter as entradas para tipos numéricos antes de realizar operações aritméticas.

## 03 — Estruturas condicionais

### Conceitos estudados

- `if`
- `elif`
- `else`
- Operadores de comparação.
- Indentação.

### Exemplo

```python
idade = int(input("Digite sua idade:"))

if idade <= 12:
    print("Você é criança")
elif idade <= 17:
    print("Você é adolescente")
else:
    print("Você é adulto")
```

### Aprendizado

Python utiliza indentação para delimitar blocos de código, diferentemente de linguagens que utilizam chaves.

## 04 — Laços de repetição

### Conceitos estudados

- `while`
- `while True`
- `for`
- `range()`
- `break`
- `continue`

### Exemplo

```python
while True:
    opcao = input("Deseja sair? s/n: ")

    if opcao == "s":
        break
```

### Aprendizado

O `while True` permite manter um programa em execução contínua, enquanto o `break` permite interromper o laço quando determinada condição é atendida.

Na calculadora, essa estrutura permite realizar várias operações sem reiniciar o programa.

## 05 -  Conversão de tipos e números decimais

### Conceitos estudados
- `float(input[...])`

### Exemplo
```python
     
     numero1 = float(input("Digite o primeiro número:"))
```

### Aprendizado

O `int` tranforma o o texto do `input` para número, porém, para número inteiro, já o float transforma qualquer tipo de número, inclusive decimal, e pra simplificar, não precisamos colocar o float em cada resultado, para traduzir, podemos adicionar ele pra traduzir direamente do input.

## Etapa 06 - Divisão por 0 

### Problema

Ao tentar fazer uma divisão por 0, o sistema retorna erro, pois não é possivel fazer divisão por 0.
    PS C:\Users\caio.pmartins_no3\Desktop\Calculadora python> python main.py
        Calculadora Python
        1 - Adição
        2 - Subtração
        3 - Multiplicação
        4 - Divisão
        0 - Sair
        Escolha a operação desejada: 4
        Digite o primeiro número: 10
        Digite o segundo número: 0
        Traceback (most recent call last):
        File "C:\Users\caio.pmartins_no3\Desktop\Calculadora python\main.py", line 132, in <module>
            resultado = numero1 / numero2
                        ~~~~~~~~^~~~~~~~~
        <span style="color: red;">ZeroDivisionError: division by zero</span>
    PS C:\Users\caio.pmartins_no3\Desktop\Calculadora python> 

### Conceitos Estudados
- `if`
- `elif`
- `continue`
### Exemplo
```python

    elif operacao == "4":
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
        if numero2 == 0:
            print("Erro: Divisão por zero não é permitida.")
            continue
``` 
### Aprendizado
Não é possivel fazer divisão por 0, então para o sistema não retornar erro, adicionei um `if` dentro, nesse caso no `elif`, mas poderia colocar dentro de outro `if` também, onde adicionei uma condição que se o `numero2` fosse 0, retornaria um erro que a divisão não é permitida, e após isso, adicionei um `continue`, invés de um `else`, pois ele faz com que a operação "reinicie", e volte para o `while`.
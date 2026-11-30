# Calculadora Simples em Python

Calculadora de linha de comando que realiza as quatro operações básicas:
adição, subtração, multiplicação e divisão.

## Funcionalidades

- Solicita dois números e uma operação (`+`, `-`, `*`, `/`)
- Valida a entrada (números inválidos e operações desconhecidas são rejeitados)
- Trata divisão por zero sem quebrar o programa
- Aceita vírgula ou ponto como separador decimal
- Pergunta ao final se o usuário deseja realizar outra operação

## Requisitos

- Python 3.8 ou superior

## Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/MarcosMay16/calculadora-python.git
   cd calculadora-python
   ```

2. Execute o programa:

   ```bash
   python calculadora.py
   ```

   (Em alguns sistemas, use `python3 calculadora.py`.)

## Exemplo de uso

```
=== Calculadora Simples ===
Digite o primeiro número: 10
Digite o segundo número: 4
Digite a operação (+, -, *, /): /
Resultado: 10.0 / 4.0 = 2.5

Deseja realizar outra operação? (s/n): n
Encerrando a calculadora. Até logo!
```

## Estrutura do código

- `somar`, `subtrair`, `multiplicar`, `dividir`: uma função para cada operação
- `ler_numero` e `ler_operacao`: leitura e validação da entrada
- `calcular`: escolhe a operação a executar
- `main`: controla o fluxo do programa

## Autor

Marcos Vinicius Dos Santos May
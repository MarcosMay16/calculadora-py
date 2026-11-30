def somar(a, b):
    """Retorna a soma de a e b."""
    return a + b


def subtrair(a, b):
    """Retorna a subtração de a por b."""
    return a - b


def multiplicar(a, b):
    """Retorna a multiplicação de a por b."""
    return a * b


def dividir(a, b):
    """Retorna a divisão de a por b, tratando divisão por zero."""
    if b == 0:
        return None  # Sinaliza que a divisão não é possível
    return a / b


def ler_numero(mensagem):
    """Pede um número ao usuário até que ele digite um valor válido."""
    while True:
        try:
            # Aceita vírgula como separador decimal (ex.: 2,5)
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def ler_operacao():
    """Pede a operação ao usuário até que ele escolha uma opção válida."""
    operacoes_validas = ["+", "-", "*", "/"]
    while True:
        operacao = input("Digite a operação (+, -, *, /): ").strip()
        if operacao in operacoes_validas:
            return operacao
        print("Operação inválida. Escolha entre +, -, * ou /.")


def calcular(num1, num2, operacao):
    """Executa a operação escolhida e retorna o resultado."""
    if operacao == "+":
        return somar(num1, num2)
    elif operacao == "-":
        return subtrair(num1, num2)
    elif operacao == "*":
        return multiplicar(num1, num2)
    elif operacao == "/":
        return dividir(num1, num2)


def main():
    """Função principal: controla o fluxo do programa."""
    print("=== Calculadora Simples ===")

    while True:
        # 1. Coleta os dados do usuário
        num1 = ler_numero("Digite o primeiro número: ")
        num2 = ler_numero("Digite o segundo número: ")
        operacao = ler_operacao()

        # 2. Realiza o cálculo
        resultado = calcular(num1, num2, operacao)

        # 3. Exibe o resultado (ou erro, se divisão por zero)
        if resultado is None:
            print("Erro: não é possível dividir por zero.")
        else:
            print(f"Resultado: {num1} {operacao} {num2} = {resultado}")

        # 4. Pergunta se o usuário quer continuar
        while True:
            continuar = input("\nDeseja realizar outra operação? (s/n): ").strip().lower()
            if continuar in ["s", "n"]:
                break
            print("Resposta inválida. Digite 's' para sim ou 'n' para não.")

        if continuar == "n":
            print("Encerrando a calculadora. Até logo!")
            break
        # Garante que main() só rode quando o arquivo for executado diretamente
if __name__ == "__main__":
    main()
# Calculadora Simples em Python
# Este programa permite ao usuário realizar operações básicas de matemática.

print("Você será direcionado para a calculadora")

# Função para obter um número válido do usuário
def obter_numero(mensagem):
    while True:
        try:
            return float(input(mensagem))  # Usar float para permitir decimais
        except ValueError:
            print("Erro: Digite um número válido.")

# Obter os números
a = obter_numero("Digite o primeiro número: ")
b = obter_numero("Digite o segundo número: ")

# Mostrar opções de operação
print("Escolha a operação que deseja realizar:")
print("+ para adição")
print("- para subtração")
print("* para multiplicação")
print("/ para divisão")

# Obter operação
operacao = input("Digite a operação: ").strip()  # Remover espaços

# Realizar cálculo com base na operação
if operacao == "+":
    resultado = a + b
    print(f"O resultado é: {resultado}")
elif operacao == "-":
    resultado = a - b
    print(f"O resultado é: {resultado}")
elif operacao == "*":
    resultado = a * b
    print(f"O resultado é: {resultado}")
elif operacao == "/":
    if b == 0:
        print("Erro: Não é possível dividir por zero.")
    else:
        resultado = a / b
        print(f"O resultado é: {resultado}")
else:
    print("Operação inválida. Tente novamente com +, -, * ou /.")

# AULA - UC Programação de Aplicativos

#Mansagem de boas-vindas
print("=== Meu Primeiro Programa ===")

# Variável com uma mensagem
mensagem = "Olá, mundo!"
numero = 10
print(mensagem,numero)

#Solicitando o nome do usuário
nome = input("Digite o seu nome:")

#Exibindo saudação personalizada
print("Bem-Vindo(a),",nome, "! \n")
print("Você acabou de escrever seu primeiro programa Python!")

#Calculadora simples 

# --- Desafio: Cálculo Simples ---
print("\n--- Calculadora Básica ---")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

print(f"Soma: {num1} + {num2} = {soma}")
print(f"Subtração: {num1} - {num2} = {subtracao}")
print(f"Multiplicação: {num1} * {num2} = {multiplicacao}")
print(f"Divisão: {num1} / {num2} = {divisao}")

#f-string

idade = input("Digite a sua idade: ")
cidade = input("Qual e a sua cidade :")
curso = input("Qual e o seu curso de interesse:")

print(f"Sua idade é {idade}, sua cidade onde mora é {cidade} e o seu curso de interesse e {curso}!")

#Loop finito 1 até 5

contador = 1
while contador <=5:
    print(f"Contagem: {contador}")
    contador += 1
    print("Fim do loop!")

#Loop Infinito e break

while True:
    senha = input("Digite a senha: ")
    if senha == "python123":
        print("Acesso liberado!")
        break #break finaliza o loop
    else:
        print("Senha incorreta. Tente novamente.")




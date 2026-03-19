print("Primeiros passos em Python")

# 1. Variaveis
nome = "Danie"
idade = 20
altura = 1.75
estuda_python = True

print("Nome:", nome)
print("Idade:", idade)
print("Altura:", altura)
print("Estuda Python?", estuda_python)

# 2. Tipos basicos
print(type(nome))
print(type(idade))
print(type(altura))
print(type(estuda_python))

# 3. Operacoes com numeros
numero1 = 10
numero2 = 5

print("Soma:", numero1 + numero2)
print("Subtracao:", numero1 - numero2)
print("Multiplicacao:", numero1 * numero2)
print("Divisao:", numero1 / numero2)

# 4. Entrada de dados
cidade = input("Digite sua cidade: ")
print("Voce mora em", cidade)

# 5. Condicional
if idade >= 18:
    print("Voce e maior de idade.")
else:
    print("Voce e menor de idade.")

# 6. Repeticao com for
for numero in range(1, 6):
    print("Contagem:", numero)

# 7. Funcao
def saudacao(nome_usuario):
    print("Ola,", nome_usuario)


saudacao(nome)

# 8. Desafio para praticar:
# - Troque os valores das variaveis
# - Peca o nome do usuario com input()
# - Crie um if para verificar se a idade e maior que 60
# - Faca um laco que mostre numeros de 1 a 10

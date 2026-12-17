# # STRING #

# nome_usuario = "Gustavo"
# nome_usuario = o nome da variável
# "Gustavo" = o valor da variável
# nome_02 = str("Gustavo")
# email = "gustavokochella@gmail.com"

# # INT #

# idade = 20
# idade_02 = int(20)

# # FLOAT #

# preco = 5.99
# preco = float(10.99)

# # BOOLEAN #

# maior_idade = False
# menor_idade = True

# # ARRAY #

# compras = ["Banana", "Melancia", "Abacaxi", "Arroz", "Aborba"]
# valores = [10, 4.5, 7.98, 12, -55, -4.8]

# # TUPLA #

# valores_fixos = ("Heron", 23)
# idades_fixas = (17, 23, 18, 42, 59)

# # DICIONÁRIOS #

# ficha_usuario = {"nome": "Gustavo", "idade": 20, "ativo": True}
# print(ficha_usuario["nome"])

# # FUNÇÕES #

# def helloworld(nome):
#     print("Olá", nome, "seja bem-vindo(a)!")
# helloworld("Gustavo")

# def helloworld_2():
#     print("Olá seja bem-vindo(a)!")
# helloworld_2()

# # CLASSES #

# class Usuario():
#     def __init__(self, nome, idade, email):
#         self.nome = nome
#         self.idade = idade
#         self.email = email
#     def __str__(self):
#         return f"Olá, meu nome é {self.nome}, tenho {self.idade} anos de idade e meu e-mail é {self.email}"

# usuario_01 = Usuario("Gustavo", 20, "gustavokochella@gmail.com")
# print(usuario_01)

# OPERADORES ARITMÉTICOS

# # Soma: +
# soma = 1 + 1
# print(soma)
# # Subtração: -
# subtracao = soma - 1
# print(subtracao)
# # Multiplicação: *
# multiplicacao = soma * soma
# print(multiplicacao)
# # Divisão: /
# divisao = multiplicacao / soma
# print(divisao)
# # Potência: **
# potencia = soma ** divisao
# print(potencia)
# # Divisão inteira: //
# divisao_inteira = potencia // soma
# print(divisao_inteira)
# # Resto de divisão: %
# resto_de_divisao = potencia % soma
# print(resto_de_divisao)

# # Extra:

# Limitar casas decimais com string
# divisao_limitada = f"{(1/3):.3f}" # O número antes do f indica quantas casas decimais do float.
# print(divisao_limitada)

# Mínimo de dígitos de um int (:02)
# num = 5
# str = f"{num:02}"" # O número depois do 0 indica o mínimo de digitos.

# # Igual (valor): ==
# igual_valor = 10 == 10
# # Igual (tipo): is
# igual_tipo = 10 is int
# # Diferente = !=
# diferente = 10 != 20
# # Maior que: >
# maior_que = 20 > 10
# # Menor que: <
# menor_que = 20 < 10
# # Maior ou igual: >=
# maior_ou_igual = 20 >= 10
# # Menor ou igual: <=
# menor_ou_igual = 20 <= 10

# OPERADORES LÓGICOS #

# # E (uma coisa E outra): and
# isso_e_aquilo = True and False
# # OU (uma coisa OU outra): or
# isso_ou_aquilo = True or False
# # NÃO (NÃO alguma coisa): not
# nao_isso = not True # O not inverte os booleanos

# IF #

# if (condicao):
#   [codigo]
# elif (outra_condicao):
#   [codigo]
# else:
#   [codigo]
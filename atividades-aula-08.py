# ATIVIDADE 0 (fora da aula) #

# def fibonacci(n):
#     primeiro_numero = 1
#     segundo_numero = 0
#     for _ in range(n):
#         segundo_numero += primeiro_numero
#         primeiro_numero = segundo_numero - primeiro_numero
#     return segundo_numero
# print(f"Razão áurea aproximada: {fibonacci(100)/fibonacci(99)}")

# ATIVIDADE 1 #

# class Usuario():
#     def __init__(self, nome, idade):
#         self.nome = nome
#         self.idade = idade

#     def __str__(self):
#         return f"Meu nome de usuário é {self.nome} e eu tenho {self.idade} anos de idade!"

# usuario_01 = Usuario(input("Digite seu nome de usuário: "), int(input("Digite a sua idade: ")))
# print(usuario_01)

# ATIVIDADE 2 #

# class Usuario():
#     def __init__(self, nome, cidade, profissao):
#         self.nome = nome
#         self.cidade = cidade
#         self.profissao = profissao

#     def __str__(self):
#         return f"Meu nome de usuário é {self.nome}, moro em {self.cidade} e trabalho como {self.profissao}!"

# nome_usuario = input("Digite seu nome de usuário: ")
# cidade_usuario = input("Digite a sua cidade: ")
# profissao_usuario = input("Digite a sua profissao: ")
# usuario_01 = Usuario(nome_usuario, cidade_usuario, profissao_usuario)
# print(usuario_01)

# ATIVIDADE 3 #

# class Produto():
#     def __init__(self, nome, preco, quantidade):
#         self.nome = nome
#         self.preco = preco
#         self.quantidade = quantidade


#     @property
#     def preco_total(self):
#         return self.preco * self.quantidade
#     def __str__(self):
#         return f"Nome do produto: {self.nome}\nPreço total: {self.preco_total:.2f} reais."

# produto_01 = Produto("Mouse", 50, 8)
# print(produto_01)

# ATIVIDADE 4 #

# class Produto():
#     def __init__(self, preco: float, desconto: float = 0):
#         self.preco = preco
#         self.desconto = desconto

#     @property
#     def preco_final(self):
#         return self.preco * (1-self.desconto)

# produto_01 = Produto(100)
# produto_01.desconto = 20/100
# print(f"O preço final do produto é R${produto_01.preco_final}")

# ATIVIDADE 5 #

# def calcular_imc():
#     peso = float(input("Digite o seu peso (Kg): "))
#     altura = float(input("Digite a sua altura (Metros): "))
#     return peso/(altura**2)
# print(f"IMC: {calcular_imc()}")

# ATIVIDADE 6 #

# class Usuario():
#     def __init__(self, nome, idade, email):
#         self.nome = nome
#         self.idade = idade
#         self.email = email

#     def __str__(self):
#         return f"Nome de usuário: {self.nome}\nIdade: {self.idade} anos\nE-mail: {self.email}"

#     def iniciar_cadastro():
#         print("Iniciando cadastro...")
#         nome_usuario = input("Digite o seu nome de usuário: ")
#         idade_usuario = input("Digite a sua idade: ")
#         email_usuario = input("Digite o seu e-mail: ")
#         print("Cadastro concluído com sucesso!")
#         return Usuario(nome_usuario, idade_usuario, email_usuario)

# novo_usuario = Usuario.iniciar_cadastro()
# print(novo_usuario)

# ATIVIDADE 7 #

# def calcular_area_triangulo_retangulo(base: float, altura: float):
#     return (base*altura)/2

# base = float(input("Digite a base do triângulo: "))
# altura = float(input("Digite a altura do triângulo: "))
# print(f"Área do triângulo retângulo: {calcular_area_triangulo_retangulo(base, altura)}")

# ATIVIDADE 8 #

# def divisao_inteira_e_resto(x: float, y: float):
#     return (x // y, x % y)
# print(divisao_inteira_e_resto(10, 3))

# ATIVIDADE 9 #

# def metros_para_cm(metros: float):
#     return metros*100

# def metros_para_mm(metros: float):
#     return metros*1000

# metros = float(input("Digite uma medida em metros: "))
# print(f"Centímetros: {metros_para_cm(metros)}")
# print(f"Milímetros: {metros_para_mm(metros)}")

# ATIVIDADE 10 #

# pi_aproximado = 3.14159
# def calcular_area_circulo(raio: float):
#     return pi_aproximado*(raio**2)
# raio = float(input("Digite o raio do círculo: "))
# print(calcular_area_circulo(raio))

# ATIVIDADE 11 #

# class ConversorDeMoedas():
#     def __init__(self, moeda1: str, moeda2: str, cotacao: float):
#         self.moeda1 = moeda1
#         self.moeda2 = moeda2
#         self.cotacao = cotacao # moeda1 = moeda2 * cotacao

#     def converter(self, valor: float):
#         return valor * self.cotacao

#     def reverter(self, valor: float):
#         return valor / self.cotacao

# moeda1 = "Dólar"
# moeda2 = "Real"
# cotacao = 5.5
# conversor_dolar_em_reais = ConversorDeMoedas(moeda1, moeda2, cotacao)
# dolares = 10
# reais = 55
# print(f"{dolares} dólares em reais: {conversor_dolar_em_reais.converter(dolares)}")
# print(f"{reais} reais em dólares: {conversor_dolar_em_reais.reverter(reais)}")

# ATIVIDADE 12 #

# def verificar_se_par(x: int):
#     return x % 2 == 0
# numero = int(input("Digite um número inteiro: "))
# print(verificar_se_par(numero))

# ATIVIDADE 13 #

# class NotaPonderada():
#     def __init__(self, valor, peso):
#         self.valor = valor
#         self.peso = peso

#     @classmethod
#     def calcular_media_ponderada(self, notas_ponderadas):
#         valor_media = 0
#         pesos = 0
#         for i in range(len(notas_ponderadas)):
#             nota = notas_ponderadas[i]
#             valor_media += nota.valor * nota.peso
#             pesos += nota.peso
#         return valor_media/pesos

# notas_ponderadas = [NotaPonderada(7, 1), NotaPonderada(9, 3), NotaPonderada(5, 1)]
# print(NotaPonderada.calcular_media_ponderada(notas_ponderadas))

# ATIVIDADE 14 #

# class ConversorDeTempo():
#     minutos_em_segundos = 60
#     horas_em_segundos = minutos_em_segundos * 60

#     def __init__(self, segundos):
#         self.segundos = segundos
#     def __str__(self):
#         s = self.segundos
#         # Redução das horas
#         horas = s // self.horas_em_segundos
#         s -= horas * self.horas_em_segundos
#         # Redução dos minutos
#         minutos = s // self.minutos_em_segundos
#         s -= minutos * self.minutos_em_segundos
#         return f"{horas:02}:{minutos:02}:{s:02}"

#     @property
#     def minutos(self):
#         return self.segundos // 60
#     @property
#     def horas(self):
#         return self.segundos // (60*60)

# conversor_de_tempo = ConversorDeTempo(3630)
# print(conversor_de_tempo)

# ATIVIDADE 15 #

# class Investimento():
#     def __init__(self, valor):
#         self.valor = valor

#     def juros_simples(self, taxa_juros, tempo):
#         return self.valor + (self.valor*taxa_juros*tempo)
#     def juros_compostos(self, taxa_juros, tempo):
#         return self.valor * ((1+taxa_juros)**tempo)

# investimento_01 = Investimento(100)
# taxa_juros = 5/100
# tempo = 24
# print(f"Juros simples: {investimento_01.juros_simples(taxa_juros, tempo)}")
# print(f"Juros compostos: {investimento_01.juros_compostos(taxa_juros, tempo)}")
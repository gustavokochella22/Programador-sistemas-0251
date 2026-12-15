# ATIVIDADE 2 #

# x = int(input("Primeiro Número: "))
# y = int(input("Segundo Número: "))

# print(x + y)
# print(x - y)
# print(x * y)
# print(x / y)

# ATIVIDADE 3 #

# notas_provas = [7.3, 4.9, 6.8]
# media = sum(notas_provas)/len(notas_provas)
# print(f"Média do aluno: {media:.1f}")

# class Aluno():
#     alunos = []
#     media_para_aprovar = 6

#     def __init__(self, nome, notas):
#         self.nome = nome
#         self.notas = []
#         for i in range(len(notas)):
#             self.notas.append(notas[i])
#         Aluno.alunos.append(self)

#     def calcular_media(self):
#         return sum(self.notas)/len(self.notas)
#     def calcular_quanto_falta_para_passar(self):
#         media = self.calcular_media()
#         nota_para_aprovar = Aluno.media_para_aprovar - media
#         if nota_para_aprovar < 0:
#             nota_para_aprovar = 0
#         return nota_para_aprovar

#     @classmethod
#     def listar_alunos_e_media(classe):
#         dicionario = {}
#         for i in range(len(Aluno.alunos)):
#             aluno = Aluno.alunos[i]
#             dicionario[aluno.nome] = aluno.calcular_media()
#         return dicionario

# aluno_01 = Aluno("João", [7, 8, 5])
# aluno_02 = Aluno("Pedro", [2, 7, 3])
# print(Aluno.listar_alunos_e_media())

# ATIVIDADE 4 #

# notas_aluno = [7.3, 4.9, 6.8, 3.7]
# media_aluno = sum(notas_aluno)/len(notas_aluno)

# def foi_aprovado(media_notas):
#     return "aluno aprovado" if media_aluno >= 7.0 else "aluno reprovado"
# print(foi_aprovado(media_aluno))

# ATIVIDADE 5 #

# salario_anterior = 2500
# aumento = 350
# novo_salario = salario_anterior + aumento
# print(f"Salário anterior: {salario_anterior}")
# print(f"Aumento de salário: {aumento}")
# print(f"Novo salário: {novo_salario}")

# ATIVIDADE 6 #

# # [quantidade, preco]
# compras_maria = [[3, 25], [2, 6.5], [4, 4]]
# gasto_total = 0
# for i in range(len(compras_maria)):
#     compra = compras_maria[i]
#     quantidade = compra[0]
#     preco = compra[1]
#     gasto_total += quantidade*preco
# print(f"Gasto total: {gasto_total} reais.")

# ATIVIDADE 7 #

# distancia = 450
# consumo_veiculo = 12
# preco_gasolina = 6.2
# litros_viagem = distancia/consumo_veiculo
# gasto_viagem = litros_viagem*preco_gasolina
# print(f"Litros de gasolina necessários para a viagem: {litros_viagem}")
# print(f"Gasto total com gasolina: {gasto_viagem} reais.")

# ATIVIDADE 8 #

# quantidade_amigos = 5
# valor_conta = 187.5
# divisao_conta = valor_conta/quantidade_amigos
# print(f"Cada amigo deverá pagar {divisao_conta} reais.")

# ATIVIDADE 9 #

# nascimento_carlos = 1998
# ano_atual = 2026
# idade_carlos = ano_atual-nascimento_carlos
# print(f"Carlos tem {idade_carlos} anos de idade.")

# ATIVIDADE 10 #

# desconto_loja = 0.15
# preco_tenis = 320
# desconto_preco = preco_tenis * desconto_loja
# preco_tenis_final = preco_tenis - desconto_preco
# print(f"Valor do desconto: {desconto_preco} reais.")
# print(f"Preço final do tênis: {preco_tenis_final} reais.")
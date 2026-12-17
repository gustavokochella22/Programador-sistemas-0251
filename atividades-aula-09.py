# ATIVIDADE 1 #

# idade = int(input("Digite a sua idade: "))
# if idade >= 18:
#     print("Você é maior de idade.")

# ATIVIDADE 2 #

# nota_aluno = int(input("Digite a nota do aluno: "))
# if nota_aluno >= 6:
#     print("Aluno aprovado.")

# ATIVIDADE 3 #

# desconto_especial = 10/100
# margem_para_desconto = 200
# valor_compra = int(input("Digite o valor da compra: "))
# valor_final = valor_compra
# if valor_compra >= margem_para_desconto:
#     valor_final *= (1-desconto_especial)
#     print("Cliente recebeu desconto.")
# print(f"Valor da compra inteira: {valor_compra}")
# print(f"Valor da compra com desconto: {valor_final}")

# ATIVIDADE 4 #

# saldo = 1000
# valor_saque = float(input("Digite o valor que deseja sacar: "))
# if valor_saque <= saldo:
#     print("Saque autorizado.")
# else:
#     print("Saque não autorizado.")

# ATIVIDADE 5 #

# velocidade_veiculo = 100
# if velocidade_veiculo > 80:
#     print("Velocidade acima do permitido.")

# ATIVIDADE 6 #

# idade = int(input("Digite a idade da pessoa: "))
# possui_ingresso = True
# if idade >= 12 and possui_ingresso:
#     print("Idade liberada.")
# else:
#     print("Entrada não liberada.")

# ATIVIDADE 7 #

# salario = 2000
# if salario >= 3000:
#     print("Empréstimo pré-aprovado.")

# ATIVIDADE 8 #

# idade = int(input("Digite a sua idade: "))
# possui_permissao = True
# if idade >= 16 or possui_permissao:
#     print("Acesso permitido.")
# else:
#     print("Acesso negado.")

# ATIVIDADE 9 #

# print("Iniciando cadastro...")
# nome = input("Digite o seu nome: ")
# idade = int(input("Digite a sua idade: "))
# if idade >= 18:
#     print("Pode participar do processo seletivo.")

# ATIVIDADE 10 #

# class Candidato():
#     def __init__(self, nome, idade, escolaridade):
#         self.nome = nome
#         self.idade = idade
#         self.escolaridade = escolaridade
#     def __str__(self):
#         return f"Candidato: {self.nome}\nSituação: {self.situacao}"

#     @property
#     def situacao(self):
#         return "Pode participar" if self.pode_participar() else "Não pode participar"

#     def pode_participar(self):
#         if self.idade >= 18:
#             return True
#         return False

#     def iniciar_cadastro():
#         print("Iniciando cadastro...")
#         candidato = Candidato(input("Digite o seu nome: "), int(input("Digite a sua idade: ")), input("Digite a sua escolaridade: "))
#         return candidato

# candidato_01 = Candidato.iniciar_cadastro()
# print(candidato_01)

# ATIVIDADE 11 #

# class Aluno():
#     alunos = []
#     def __init__(self, nome, notas):
#         self.nome = nome
#         self.notas = notas
#         Aluno.alunos.append(self)
#     def __str__(self):
#         return f"Nome do aluno: {self.nome}\nMédia das notas: {self.media}\nClassificação: {self.classificacao}"

#     @property
#     def media(self):
#         return sum(self.notas)/len(self.notas)
#     @property
#     def media_formatada(self):
#         return f"{self.media:.1f}"
#     @property
#     def classificacao(self):
#         media = self.media
#         if media >= 9:
#             return "Excelente"
#         elif media >= 7:
#             return "Aprovado"
#         elif media >= 5:
#             return "Recuperação"
#         else:
#             return "Reprovado"

#     def cadastrar_aluno(quantidade_de_notas = 3):
#         print("Iniciando cadastro de aluno...")
#         nome = input("Digite o nome do aluno: ")
#         notas = []
#         for i in range(quantidade_de_notas):
#             notas.append(int(input(f"Digite a nota {i+1}: ")))
#         print("Cadastro de aluno finalizado...")
#         return Aluno(nome, notas)
#     def cadastro_coletivo(quantidade_de_alunos, quantidade_de_notas = 3):
#         alunos = []
#         print("Iniciando cadastro coletivo...")
#         for i in range(quantidade_de_alunos):
#             alunos.append(Aluno.cadastrar_aluno(quantidade_de_notas))
#         print("Cadastro coletivo finalizado...")
#     def classificar_alunos():
#         Aluno.alunos.sort(key= lambda aluno : aluno.media)
#         for i in range(len(Aluno.alunos)):
#             aluno = Aluno.alunos[i]
#             print(f"{i+1} - {aluno.nome} = {aluno.media_formatada} ({aluno.classificacao})")

# Aluno.cadastro_coletivo(3)
# Aluno.classificar_alunos()

# ATIVIDADE 12 #

# class Conta():
#     def __init__(self, nome, saldo):
#         self.nome = nome
#         self.saldo = saldo

#     def sacar(self, valor):
#         if valor > self.saldo:
#             print("Saque inválido: valor maior que o saldo.")
#             return
#         self.saldo -= valor
#         print(f"Saque aprovado. Novo saldo: {self.saldo}")
#     def iniciar_saque(self):
#         print("Iniciando saque...")
#         valor = float(input("Digite o valor que deseja sacar: "))
#         return self.sacar(valor)

#     def iniciar_operacao(self):
#         print("Digite o número da operação que deseja realizar:\n1 - Ver saldo\n2 - Realizar saque\n3 - Sair")
#         operacao = int(input())
#         if operacao == 1:
#             print(f"Saldo: {self.saldo} reais.")
#         elif operacao == 2:
#             self.iniciar_saque()
#         elif operacao == 3:
#             return False
#         else:
#             print("Operação inválida. Tente novamente.")
#         self.prosseguir()
#         return True

#     def prosseguir(self):
#         print("Digite algo para prosseguir:")
#         input()

#     def criar_conta():
#         print("Iniciando a criação de conta...")
#         nome = input("Digite o seu nome: ")
#         saldo = float(input("Informe o saldo disponível na sua conta: "))
#         print("Conta criada com sucesso.")
#         return Conta(nome, saldo)

# conta_01 = Conta.criar_conta()
# while (conta_01.saldo > 0):
#     continuar = conta_01.iniciar_operacao()
#     if not continuar:
#         break

# ATIVIDADE 13 #

# class Produto():
#     def __init__(self, nome, preco, quantidade):
#         self.nome = nome
#         self.preco = preco
#         self.quantidade = quantidade

# class Cupom():
#     cupons = []
#     def __init__(self, nome, porcentagem):
#         self.nome = nome
#         self.porcentagem = porcentagem
#         self.valido = True
#         Cupom.cupons.append(self)

#     def procurar_cupom(nome):
#         cupom_encontrado = None
#         for i in range(len(Cupom.cupons)):
#             cupom = Cupom.cupons[i]
#             if cupom.nome == nome and cupom.valido:
#                 cupom_encontrado = cupom
#                 break
#         return cupom_encontrado

# class Compra():
#     def __init__(self, cliente, produtos = []):
#         self.cliente = cliente
#         self.produtos = produtos
#         self.cupons_aplicados = []


#     @property
#     def valor_total(self):
#         valor = 0
#         for i in range(len(self.produtos)):
#             valor += self.produtos[i].preco
#         return valor
#     @property
#     def valor_final(self):
#         return self.valor_total * (1-self.obter_desconto())

#     def adicionar_produto(self):
#         nome_produto = input("Digite o nome do produto:\n")
#         preco_produto = float(input("Digite o preço do produto:\n"))
#         quantidade_produto = int(input("Digite a quantidade do produto:\n"))
#         produto = Produto(nome_produto, preco_produto, quantidade_produto)
#         self.produtos.append(produto)
#         return produto

#     def obter_desconto(self):
#         desconto = 0
#         if self.valor_total >= 200 and self.valor_total < 500:
#             desconto += 10/100
#         elif self.valor_total >= 500:
#             desconto += 15/100

#         for i in range(len(self.cupons_aplicados)):
#             cupom = self.cupons_aplicados[i]
#             desconto += cupom.porcentagem

#         if desconto > 1:
#             desconto = 1

#         return desconto

#     def obter_codigos_promocionais(self):
#         resposta = int(input("Deseja inserir códigos promocionais?\n1 - Sim\n2 - Não\n"))
#         if resposta == 1:
#             deseja_cancelar = False
#             while not deseja_cancelar:
#                 codigo = input("Digite o código promocional que deseja aplicar (digite \"0\" para cancelar):\n")
#                 if codigo == "0":
#                     deseja_cancelar = True
#                     break

#                 cupom = Cupom.procurar_cupom(codigo)
#                 if cupom and self.cupons_aplicados.count(cupom) == 0:
#                     self.cupons_aplicados.append(cupom)
#                     print(f"Código {cupom.nome} aplicado com sucesso ({(cupom.porcentagem*100):.2f}% OFF).")
#                 else:
#                     print("Código inválido ou já aplicado.")

#     def registrar_compra():
#         print("Iniciando registro de compra...")
#         nome_cliente = input("Digite o nome do cliente:\n")
#         compra = Compra(nome_cliente)
#         while True:
#             resposta = int(input("Deseja inserir um produto?\n1 - Sim\n2 - Não\n"))
#             if resposta == 1:
#                 produto = compra.adicionar_produto()
#                 print(f"Produto \"{produto.nome}\" adicionado com sucesso.")
#                 print(f"Valor da compra: {compra.valor_final} reais.")
#             else:
#                 if len(compra.produtos) == 0:
#                     print("Adicione pelo menos um produto para registrar compra.")
#                 else:
#                     break
#         return compra

# compra_01 = Compra.registrar_compra()

# Cupom("BEMVINDO", 5/100)
# Cupom("VIP", 10/100)

# compra_01.obter_codigos_promocionais()
# compra_01_desconto = compra_01.obter_desconto()

# print(f"Valor total: {compra_01.valor_total}")
# print(f"Valor do desconto: {compra_01_desconto*compra_01.valor_total} ({compra_01_desconto*100}%)")
# print(f"Valor final com desconto: {compra_01.valor_final}")

# ATIVIDADE 14

class Entrega():
    def __init__(self, nome_cliente, valor_pedido, distancia):
        self.nome_cliente = nome_cliente
        self.valor_pedido = valor_pedido
        self.distancia = distancia

    @property
    def taxa_entrega(self):
        if self.distancia <= 5:
            return

class Pedido():
    def __init__(self, valor):
        self.valor = valor

    def registrar_pedido():
        return Entrega(input("Digite o nome do cliente:\n"), float(input("Digite o valor do pedido:\n")), input("Digite a distância da entrega:\n"))

entrega_01 = Entrega.registrar_pedido()
# ATIVIDADE 1 #

# nome = input("Digite o seu nome: ")
# # Quando usamos o input, vemos a seguinte estrutura
# idade = int(input("Digite a sua idade: "))

# def printar_nome_e_idade(nome, idade):
#     print(nome, idade)
# printar_nome_e_idade(nome, idade)

# ATIVIDADE 2 #

# nome = "Gustavo"
# idade = 20
# cidade = "São José dos Pinhais"
# profissao = "Desenvolvedor de Software"
# print(f"O meu nome é {nome}, tenho {idade} anos de idade, moro em {cidade} e trabalho como {profissao}.")

# ATIVIDADE 3 #

# print("Realize o seu cadastro:")
# nome = input("Digite o seu nome: ")
# idade = int(input("Digite a sua idade: "))
# email = input("Digite o seu e-mail: ")

# ATIVIDADE 4 #

# class Produto():
#     def __init__(self, nome, preco, quantidade, disponivel):
#         self.nome = nome
#         self.preco = preco
#         self.quantidade = quantidade
#         self._disponivel = disponivel
#     def __str__(self):
#         return f"O produto {self.nome} custa {self.preco} reais e está {self.disponivel} com {self.quantidade} em estoque"

#     @property
#     def disponivel(self):
#         return "disponivel" if self._disponivel else "indisponível"
#     @disponivel.setter
#     def disponivel(self, valor):
#         if type(valor) is bool:
#             self._disponivel = valor


# produto_01 = Produto("Teclado", 100, 5, True)
# produto_01.disponivel = False
# print(produto_01)

# ATIVIDADE 5 #

# quantidade_de_alunos = int(input("Digite a quantidade de alunos que fizeram a prova: "))
# notas = []
# if (quantidade_de_alunos > 0):
#     for i in range(quantidade_de_alunos):
#         nome = input("Digite o nome do aluno: ")
#         nota = float(input("Digite a nota do aluno: "))
#         notas.append(nota)
#         print("Nota adicionada a média.")
# else:
#     print("Necessário ter alunos.")
# print(f"Média das notas: {sum(notas)/quantidade_de_alunos}")

# ATIVIDADE 6 #

# class Filme():
#     def __init__(self, titulo, ano, nota, duracao_filme):
#         self.titulo = titulo
#         self.ano = ano
#         self.nota = nota
#         self.duracao_filme = duracao_filme
#     def __str__(self):
#         return f"O filme {self.titulo} do ano {self.ano} tem nota {self.nota} e duração de {self.duracao_filme} minutos"

# filme_01 = Filme("Titanic", 1997, 7.9, 194)
# print(filme_01)

# ATIVIDADE 7 #

# situacao = {"estudando": True, "trabalhando": False}
# print(situacao["estudando"], situacao["trabalhando"])
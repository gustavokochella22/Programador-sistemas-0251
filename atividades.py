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
# idade = input("Digite a sua idade: ")
# email = input("Digite o seu e-mail: ")

# ATIVIDADE 4 #

# class Produto():
#     def __init__(self, nome, preco, quantidade, disponivel):
#         self.nome = nome
#         self.preco = preco
#         self.quantidade = quantidade
#         self.disponivel = disponivel
#     def __str__(self):
#         return f"O produto {self.nome} custa {self.preco} reais e está {self.disponivel} com {self.quantidade} em estoque"

# produto_01 = Produto("Teclado", 100, 5, "disponível")
# print(produto_01)

# ATIVIDADE 5 #

# notas_alunos = {"João": 10}

# def pegar_nota_aluno(aluno):
#     return f"A nota do aluno {aluno} é {notas_alunos[aluno]}."
# print(pegar_nota_aluno("João"))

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

situacao = {"estudando": True, "trabalhando": False}
print(situacao["estudando"], situacao["trabalhando"])
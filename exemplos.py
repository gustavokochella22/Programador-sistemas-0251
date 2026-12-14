# STRING #

nome_usuario = "Gustavo"
# nome_usuario = o nome da variável
# "Gustavo" = o valor da variável
nome_02 = str("Gustavo")
email = "gustavokochella@gmail.com"

# INT #

idade = 20
idade_02 = int(20)

# FLOAT #

preco = 5.99
preco = float(10.99)

# BOOLEAN #

maior_idade = False
menor_idade = True

# ARRAY #

compras = ["Banana", "Melancia", "Abacaxi", "Arroz", "Aborba"]
valores = [10, 4.5, 7.98, 12, -55, -4.8]

# TUPLA #

valores_fixos = ("Heron", 23)
idades_fixas = (17, 23, 18, 42, 59)

# DICIONÁRIOS #

ficha_usuario = {"nome": "Gustavo", "idade": 20, "ativo": True}
print(ficha_usuario["nome"])

# FUNÇÕES #

def helloworld(nome):
    print("Olá", nome, "seja bem-vindo(a)!")
helloworld("Gustavo")

def helloworld_2():
    print("Olá seja bem-vindo(a)!")
helloworld_2()

# CLASSES #

class Usuario():
    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email
    def __str__(self):
        return f"Olá, meu nome é {self.nome}, tenho {self.idade} anos de idade e meu e-mail é {self.email}"

usuario_01 = Usuario("Gustavo", 20, "gustavokochella@gmail.com")
print(usuario_01)
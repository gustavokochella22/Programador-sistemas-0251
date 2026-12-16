# Classe Aluno contendo informações sobre avaliações, média, estado de aprovação e entre outras.
class Aluno():
    alunos = []
    media_para_aprovar = 6

    def __init__(self, nome, avaliacoes):
        self.nome = nome
        self.avaliacoes = avaliacoes
        Aluno.alunos.append(self)

    @property
    def media(self):
        return sum(self.avaliacoes.notas)/len(self.avaliacoes.notas)
    @property
    def quanto_falta_para_passar(self):
        media = self.media
        nota_para_aprovar = Aluno.media_para_aprovar - media
        if nota_para_aprovar < 0:
            nota_para_aprovar = 0
        return nota_para_aprovar
    @property
    def estado_aprovacao(self):
        return "aprovado" if self.quanto_falta_para_passar == 0 else "desaprovado"

    @classmethod
    def listar_alunos_e_media(classe):
        dicionario = {}
        for i in range(len(Aluno.alunos)):
            aluno = Aluno.alunos[i]
            dicionario[aluno.nome] = aluno.media
        return dicionario

# Classe Avaliações contendo uma lista de notas
class Avaliacoes():
    def __init__(self, notas):
        self.notas = notas

    def pegar_nota_avaliacao(self, indice_avaliacao):
        if indice_avaliacao > len(self.notas):
            return f"Avaliação de índice {indice_avaliacao} é inexistente"
        else:
            return self.notas[indice_avaliacao-1]

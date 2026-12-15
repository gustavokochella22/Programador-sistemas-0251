# DESAFIO EXERCÍCIO 3 #
from desafio_3 import *

aluno_01 = Aluno("João", Avaliacoes([7, 8, 5]))
aluno_02 = Aluno("Pedro", Avaliacoes([2, 7, 3]))
print(Aluno.listar_alunos_e_media())
print(aluno_01.estado_aprovacao)
print(aluno_01.media)
print(aluno_01.avaliacoes.pegar_nota_avaliacao(4))
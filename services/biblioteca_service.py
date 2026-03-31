from domain.livro import Livro
from domain.leitor import Leitor
from repositories import memory

# CONTADOR SIMPLES
livro_id = 1
leitor_id = 1


def criar_livro(data):
    global livro_id

    livro = Livro(
        id=livro_id,
        titulo=data.titulo,
        autor=data.autor,
        preco=data.preco
    )

    memory.add_livro(livro)
    livro_id += 1
    return livro


def listar_livros():
    return memory.get_livros()


def buscar_livro(codigo: int):
    return memory.get_livro_by_id(codigo)


def criar_leitor(data):
    global leitor_id

    leitor = Leitor(
        id=leitor_id,
        nome=data.nome,
        email=data.email
    )

    memory.add_leitor(leitor)
    leitor_id += 1
    return leitor


def listar_leitores():
    return memory.get_leitores()
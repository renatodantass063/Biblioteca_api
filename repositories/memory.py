from domain.livro import Livro
from domain.leitor import Leitor

livros = []
leitores = []

def add_livro(livro: Livro):
    livros.append(livro)

def get_livros():
    return livros

def get_livro_by_id(codigo: int):
    for livro in livros:
        if livro.id == codigo:
            return livro
    return None


def add_leitor(leitor: Leitor):
    leitores.append(leitor)

def get_leitores():
    return leitores